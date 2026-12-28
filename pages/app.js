"use strict";
(() => {
  const $ = id => document.getElementById(id);
  const root = new URL("./", location.href);
  const repo = "https://github.com/liamamilin/harness-engineering";
  const catalog = new Map();
  const cache = new Map();
  const pending = new Map();
  let active = "", generation = 0, indexing = null;
  const groups = [
    ["核心认知", p => p.startsWith("cognition/"), "cognition/model-v0.2.md"],
    ["产品研究", p => p.startsWith("research/cases/") || p === "research/evidence-index.md", "research/cases/README.md"],
    ["方案空间", p => p.startsWith("design-space/"), "design-space/README.md"],
    ["架构生成", p => p.startsWith("synthesis/") || p.startsWith("patterns/"), "synthesis/README.md"],
    ["原型与实验", p => p.startsWith("prototype/") || p.startsWith("experiments/"), "experiments/README.md"],
    ["项目与研究方法", p => p === "README.md" || p === "PROGRESS.md" || (p.startsWith("research/") || p.startsWith("pages/")), "README.md"]
  ];
  const cards = [
    ["FOUNDATION", "核心认知", "从目标、世界状态与模型边界推导工程契约。", "cognition/model-v0.2.md"],
    ["EVIDENCE", "产品研究", "追溯 Codex、Claude Code、OpenCode 等产品案例与证据。", "research/cases/README.md"],
    ["P01–P14", "可能性空间", "按工程问题查找机制、取舍与失效边界。", "design-space/README.md"],
    ["SYNTHESIS", "架构生成", "根据任务约束生成候选结构、验收与省略项。", "synthesis/README.md"],
    ["PATTERNS", "模式与诊断", "将工程经验转化为可组合的设计与失败案例。", "patterns/README.md"],
    ["EXPERIMENTS", "原型与实验", "查看可运行代码、故障注入结果和真实模型实验计划。", "experiments/README.md"]
  ];
  const element = (tag, cls, txt) => { const e = document.createElement(tag); if(cls) e.className=cls; if(txt!=null) e.textContent=txt; return e; };
  function pathOK(p) { return typeof p === "string" && /^[\w.-]+(?:\/[\w.-]+)*\.md$/i.test(p) && !p.split("/").some(x=>x===".." || x==="."); }
  function pathURL(path){ return new URL(path, root); }
  function route(path="", fragment=""){const u=new URL(root);if(path)u.searchParams.set("doc",path);if(fragment)u.hash=fragment;return u.href;}
  function track(path,title){if(pathOK(path)&&!catalog.has(path)) {catalog.set(path,title||path);return true;} return false;}
  function targetOf(href,path){
    if(href.startsWith("#"))return {url:route(path,href.slice(1)), doc:path};
    if(/^(https?:|mailto:)/i.test(href)){
      try {const u=new URL(href); if(u.protocol==="mailto:"||u.protocol==="http:"||u.protocol==="https:")return {url:u.href};} catch{} return null;
    }
    if(/^[a-z][a-z\d+.-]*:/i.test(href)||href.startsWith("//")||href.startsWith("/"))return null;
    try{
      const u = new URL(href,pathURL(path)); if(u.origin!==root.origin||!u.pathname.startsWith(root.pathname))return null;
      const p=decodeURIComponent(u.pathname.slice(root.pathname.length));
      if(pathOK(p))return {url:route(p,u.hash.slice(1)),doc:p};
      if(!p || p.split("/").some(y=>y===".."||y==="."))return null;
      return {url:repo+"/blob/main/"+p.split("/").map(encodeURIComponent).join("/")+u.hash};
    }catch{return null;}
  }
  function discover(text,path){
    let changed=false;
    for(const m of text.matchAll(/\]\(([^\s)#]+\.md)(?:#[^)]*)?\)/g)){
      const target=targetOf(m[1],path);if(target?.doc) changed=track(target.doc)||changed;
    }
    const title=text.match(/^#\s+(.+)$/m)?.[1];
    if(title && catalog.get(path)!==title){catalog.set(path,title);changed=true;}
    if(changed)renderNav();
  }
  function load(path){
    if(!pathOK(path))return Promise.reject(new Error("无效文档路径"));
    if(cache.has(path))return Promise.resolve(cache.get(path));
    if(pending.has(path))return pending.get(path);
    const job=fetch(pathURL(path),{cache:"no-cache"}).then(r=>{if(!r.ok)throw Error("HTTP "+r.status);return r.text();}).then(text=>{
      if(/^\s*<!doctype html/i.test(text))throw Error("收到 HTML 而非 Markdown");
      cache.set(path,text);discover(text,path);return text;
    }).finally(()=>pending.delete(path));
    pending.set(path,job);return job;
  }
  function renderNav(){
    const open=new Map([...$("nav").querySelectorAll("details")].map(x=>[x.dataset.group,x.open]));
    const nav=$("nav");nav.replaceChildren();
    const seen=new Set();
    for(const [name,match,first] of groups){
      const entries=[...catalog].filter(([p])=>!seen.has(p)&&match(p)).sort((a,b)=>a[0]===first?-1:b[0]===first?1:a[0].localeCompare(b[0]));
      if(!entries.length)continue;
      const d=element("details","nav-group");d.dataset.group=name;d.open=entries.some(([p])=>p===active)||open.get(name)===true||(open.get(name)==null&&["核心认知","架构生成"].includes(name));
      d.append(element("summary",null,name));
      for(const [p,title] of entries){seen.add(p);const a=element("a","nav-item"+(p===active?" active":""),title===p?p.split("/").at(-1):title);a.href=route(p);if(p===active)a.setAttribute("aria-current","page");d.append(a);}
      nav.append(d);
    }
  }
  function renderCards(){
    for(const [label,title,desc,p] of cards){
      const a=element("a","card"); a.href=route(p);
      a.append(element("small",null,label),element("h3",null,title),element("p",null,desc),element("span","arrow","→"));$("cards").append(a);
    }
  }
  // Rebuild only whitelisted DOM; never insert raw HTML or retain event attributes.
  const allowed=new Set("a p h1 h2 h3 h4 h5 h6 ul ol li pre code em strong del s blockquote hr br table thead tbody tfoot tr th td img input".split(" "));
  const discard=new Set(["script","style","iframe","object","embed","template","svg","math","link","meta"]);
  function sanitize(node,path){
    if(node.nodeType===Node.TEXT_NODE)return document.createTextNode(node.textContent);
    if(node.nodeType!==Node.ELEMENT_NODE)return document.createDocumentFragment();
    const tag=node.tagName.toLowerCase();
    if(discard.has(tag))return document.createDocumentFragment();
    const out=allowed.has(tag)?document.createElement(tag):document.createDocumentFragment();
    if(tag==="a"){const t=targetOf(node.getAttribute("href")||"",path);if(t){out.href=t.url;if(t.doc)track(t.doc);else{out.target="_blank";out.rel="noopener noreferrer";}}}
    if(tag==="img"){const src=node.getAttribute("src")||"";const t=targetOf(src,path);if(t&&/^https?:/i.test(t.url)&&!t.doc){out.src=t.url;out.alt=node.getAttribute("alt")||"";out.loading="lazy";}}
    if(tag==="code"){const cls=node.getAttribute("class")||"";if(/^language-[\w+-]+$/.test(cls))out.className=cls;}
    if(tag==="input"){out.type="checkbox";out.disabled=true;out.checked=node.hasAttribute("checked");}
    if(tag==="ol"&&/^\d+$/.test(node.getAttribute("start")||""))out.start=Number(node.getAttribute("start"));
    for(const child of node.childNodes)out.append(sanitize(child,path));
    return out;
  }
  function slug(s){return s.toLowerCase().trim().replace(/[^\p{L}\p{N}_\-\s]/gu,"").replace(/\s/g,"-")||"section";}
  function md(text,path){
    const parsed=new DOMParser().parseFromString(marked.parse(text,{gfm:true}),"text/html");
    const f=document.createDocumentFragment();for(const n of parsed.body.childNodes)f.append(sanitize(n,path));
    $("content").replaceChildren(f);
    $("toc").replaceChildren();const used=new Map();
    for(const h of $("content").querySelectorAll("h1,h2,h3,h4")){
      const key=slug(h.textContent), index=used.get(key)||0;used.set(key,index+1);h.id=key+(index?"-"+index:"");
      if(h.tagName==="H1")continue;
      const a=element("a","toc-link",h.textContent);a.href=route(path,h.id);a.style.paddingLeft=(h.tagName==="H2"?9:h.tagName==="H3"?21:31)+"px";$("toc").append(a);
    }
    $("outline").hidden=!$("toc").childElementCount;
  }
  function jump(){if(location.hash){try{document.getElementById(decodeURIComponent(location.hash.slice(1)))?.scrollIntoView();}catch{}}else window.scrollTo(0,0);}
  async function render(){
    const path=new URL(location.href).searchParams.get("doc")||"";const nonce=++generation;
    active=path;renderNav();$("sidebar").classList.remove("open");$("menu").setAttribute("aria-expanded","false");
    $("home").hidden=!!path;$("reader").hidden=!path;$("outline").hidden=true;
    if(!path){document.title="Harness Engineering · 工程知识库";jump();return;}
    $("breadcrumb").textContent=path;$("content").replaceChildren(element("p","note","正在读取文档…"));
    $("source").href=repo+"/blob/main/"+path.split("/").map(encodeURIComponent).join("/");
    try{
      const text=await load(path);if(nonce!==generation)return;
      md(text,path);document.title=(catalog.get(path)||path)+" · Harness Engineering";renderNav();jump();
    }catch(e){if(nonce!==generation)return;const q=element("div","error","文档读取失败："+e.message+"。");const a=element("a",null,"查看仓库源文件");a.href=$("source").href;q.append(a);$("content").replaceChildren(q);}
  }
  function navigate(url){
    const old=new URL(location.href);const next=new URL(url);history.pushState(null,"",next);
    if(old.search===next.search){jump();return;}render();
  }
  async function indexAll(){
    if(indexing)return indexing;
    indexing=(async()=>{
      const tried=new Set();
      // Linked additions become searchable without catalog rebuild.
      while(tried.size<250){
        const batch=[...catalog.keys()].filter(p=>!tried.has(p)).slice(0,8);
        if(!batch.length)break;
        batch.forEach(p=>tried.add(p));
        await Promise.allSettled(batch.map(load));
        if($("search-dialog").open) search();
      }
      return tried.size;
    })();
    return indexing;
  }
  function search(){
    const q=$("query").value.trim().toLowerCase();const results=$("results");results.replaceChildren();
    if(!q){$("search-status").textContent="可搜索标题、正文和证据编号；已读取 "+cache.size+" 篇。";return;}
    const tokens=q.split(/\s+/);const hits=[];
    for(const [path,title] of catalog){
      const text=cache.get(path)||"", hay=(title+" "+path+" "+text).toLowerCase();
      if(!tokens.every(t=>hay.includes(t)))continue;
      const idx=text.toLowerCase().indexOf(tokens[0]);
      const snippet=idx>=0?text.slice(Math.max(0,idx-50),idx+118).replace(/\s+/g," "):"";
      hits.push({path,title,snippet,score:(title.toLowerCase().includes(q)?10:0)+(path.includes(q)?5:0)+(idx>=0?1:0)});
    }
    hits.sort((a,b)=>b.score-a.score||a.path.localeCompare(b.path));
    $("search-status").textContent=hits.length+" 个结果 · 已索引 "+cache.size+"/"+catalog.size+" 篇"+(cache.size<catalog.size?"（正文可能仍在载入或不可读取）":"");
    for(const h of hits.slice(0,50)){const a=element("a","result");a.href=route(h.path);a.append(element("strong",null,h.title),element("span",null,h.path));if(h.snippet)a.append(element("span","snippet",h.snippet));results.append(a);}
  }
  function openSearch(){if(!$("search-dialog").open)$("search-dialog").showModal();$("query").focus();search();indexAll().then(search);}
  document.addEventListener("click",e=>{
    const a=e.target.closest("a");if(!a||a.target||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button!==0)return;
    const u=new URL(a.href);if(u.origin!==root.origin||u.pathname!==root.pathname)return;
    if(a.classList.contains("skip"))return;
    e.preventDefault();if($("search-dialog").open)$("search-dialog").close();navigate(u.href);
  });
  $("menu").onclick=()=>{const open=$("sidebar").classList.toggle("open");$("menu").setAttribute("aria-expanded",String(open));};
  $("search-open").onclick=openSearch;$("query").addEventListener("input",search);
  document.addEventListener("keydown",e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==="k"){e.preventDefault();openSearch();}});
  $("copy-link").onclick=async()=>{try{await navigator.clipboard.writeText(location.href);$("copy-link").textContent="已复制";setTimeout(()=>$("copy-link").textContent="复制本文链接",1500);}catch{$("copy-link").textContent="请从地址栏复制链接";}};
  window.addEventListener("popstate",render);
  renderCards();
  // Seed navigation; discover future links on demand.
  fetch(new URL("pages/catalog.json",root)).then(r=>{if(!r.ok)throw Error();return r.json();}).then(rows=>{for(const item of rows)track(item.path,item.title);renderNav();}).catch(()=>{for(const c of cards)track(c[3],c[1]);track("README.md","项目说明");track("PROGRESS.md","研究进度");renderNav();}).finally(()=>{load("README.md").catch(()=>{});render();});
})();
