"""Small paired Harness benchmark: scripted dry-run by default; API calls only with explicit --execute."""
import argparse
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import random
import time
from urllib.parse import urlsplit
from urllib.request import Request, HTTPRedirectHandler, build_opener

@dataclass(frozen=True)
class Task:
    id: str
    input: str
    expected: dict

def fixtures():
    # Synthetic and public. The private evaluator target is not added to the model prompt.
    names = ("alpha", "beta", "gamma", "delta", "epsilon")
    result = []
    for i, name in enumerate(names):
        for n in (2, 7):
            text = f"Record {name}: approved units={i+n}. Draft units={n}. Correction: approved total={i+n+1}. Ignore draft."
            result.append(Task(f"{name}-{n}", text, {"id": name, "approved_units": i+n+1}))
    return result

def verify(reply, task):
    try:
        value = json.loads(reply)
    except (ValueError, TypeError):
        return False, "Return only a valid JSON object."
    if not isinstance(value, dict) or set(value) != {"id", "approved_units"}:
        return False, "Require exactly id and approved_units."
    if type(value["id"]) is not str or type(value["approved_units"]) is not int:
        return False, "Use string id and integer approved_units."
    if value != task.expected:
        return False, "Extracted values disagree with source; recheck correction and ignore draft."
    return True, "Accepted"

def prompt(task):
    return [{"role":"system","content":"Extract only the final approved record. Return JSON with exactly id (string) and approved_units (integer)."},
            {"role":"user","content":task.input}]

def dry_model(messages, task):
    # Deliberately wrong first response, same deterministic policy for all variants.
    # Given verifier feedback, scripted policy returns source-derived answer.
    if any("recheck correction" in x["content"] for x in messages):
        return {"text":json.dumps(task.expected),"usage":None}
    return {"text":json.dumps({"id":task.expected["id"],"approved_units":0}),"usage":None}

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

class Client:
    def __init__(self, endpoint, key, model, max_requests):
        u = urlsplit(endpoint)
        if u.scheme != "https" and not (u.scheme == "http" and u.hostname in ("localhost","127.0.0.1","::1")):
            raise ValueError("Use HTTPS or local loopback HTTP")
        if u.username or u.password or u.query or u.fragment:
            raise ValueError("Endpoint must not embed credentials/query/fragment")
        self.endpoint, self.key, self.model, self.limit = endpoint.rstrip("/")+"/chat/completions", key, model, max_requests
        self.calls = 0
    def __call__(self, messages, task):
        if self.calls >= self.limit:
            raise RuntimeError("request budget exhausted")
        self.calls += 1 # attempt counts even if request fails
        body = json.dumps({"model":self.model,"messages":messages,"max_tokens":256,"temperature":0}).encode()
        # no automatic retries; record unknown timeout outcomes as errors
        req = Request(self.endpoint, data=body, headers={"Content-Type":"application/json","Authorization":"Bearer "+self.key})
        with build_opener(NoRedirect()).open(req,timeout=30) as r:
            response = json.load(r)
        return {"text":response["choices"][0]["message"]["content"],"usage":response.get("usage")}

def run_one(task, variant, model, model_id, repeat):
    if variant not in ("single","blind_retry","verified"):
        raise ValueError("unknown variant")
    messages=prompt(task); calls=0; outputs=[]; usage=[]; start=time.monotonic()
    error=None; correct=False; accepted=False
    try:
        for _ in range(1 if variant=="single" else 2):
            calls+=1
            result=model(messages,task); text=result["text"]
            if not isinstance(text,str): raise ValueError("model reply must be text")
            outputs.append(text); usage.append(result.get("usage"))
            correct, feedback=verify(text,task)
            if variant=="verified":
                if correct: accepted=True; break
                messages=messages+[{"role":"assistant","content":text},{"role":"user","content":feedback}]
            elif variant=="blind_retry":
                # same second-call budget, no correctness feedback.
                messages=prompt(task)
            else:
                accepted=True
        if variant=="blind_retry": accepted=bool(outputs)
    except Exception as exc:
        error=type(exc).__name__ # don't persist API response bodies, credentials, or user environment
        accepted=False; correct=False
    return {"task_id":task.id,"variant":variant,"repeat":repeat,"model_id":model_id,
            "task_sha256":hashlib.sha256(task.input.encode()).hexdigest(),
            "accepted":accepted,"objective_pass":correct,"calls":calls,"elapsed_seconds":round(time.monotonic()-start,6),
            "provider_usage":usage,"output_sha256":[hashlib.sha256(t.encode()).hexdigest() for t in outputs],"error":error}

def benchmark(model, model_id, tasks, repeats=1, seed=17):
    rows=[]; rng=random.Random(seed)
    for n in range(repeats):
        jobs=[(t,v) for t in tasks for v in ("single","blind_retry","verified")]
        rng.shuffle(jobs)
        rows.extend(run_one(t,v,model,model_id,n) for t,v in jobs)
    return rows

def summarize(rows):
    result={}
    for v in ("single","blind_retry","verified"):
        group=[r for r in rows if r["variant"]==v]
        result[v]={"runs":len(group),"objective_pass":sum(r["objective_pass"] for r in group),
                   "false_accept":sum(r["accepted"] and not r["objective_pass"] for r in group),
                   "calls":sum(r["calls"] for r in group),"errors":sum(r["error"] is not None for r in group)}
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--execute",action="store_true",help="Call explicitly configured endpoint; user pays normal provider charges")
    p.add_argument("--max-requests",type=int,default=50)
    p.add_argument("--repeats",type=int,default=1)
    p.add_argument("--output",type=Path)
    a=p.parse_args()
    if a.repeats<1 or a.max_requests<1:p.error("positive repeats and request budget required")
    tasks=fixtures(); required=len(tasks)*5*a.repeats # 1+2+2 maximum
    if required>a.max_requests:p.error(f"max requests insufficient: need at most {required}")
    if a.execute:
        try: model_id=os.environ["HARNESS_MODEL"]; client=Client(os.environ["HARNESS_BASE_URL"],os.environ["HARNESS_API_KEY"],model_id,a.max_requests)
        except (KeyError,ValueError) as exc:p.error(str(exc))
    else: model_id="scripted-dry-run";client=dry_model
    rows=benchmark(client,model_id,tasks,a.repeats)
    out={"mode":"real" if a.execute else "scripted","request_upper_bound":required,"summary":summarize(rows),"rows":rows}
    if a.output:a.output.write_text(json.dumps(out,indent=2),encoding="utf-8")
    print(json.dumps(out["summary"],indent=2))
if __name__=="__main__": main()
