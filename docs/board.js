'use strict';
const $=id=>document.getElementById(id);
const repo=$('repo').href, base=repo+'/blob/translation-model/';
for(const id of ['rules','propose','guide']) $(id).href=base+'docs/PROTOCOL.md';
$('plan').href=base+'PIPELINE.md';
$('resultsLink').href=repo+'/tree/translation-model/research';
$('state').href='https://raw.githubusercontent.com/martilut/nlp-project-ancient-languages/research-state/board.json';
const el=(tag,txt,cls)=>{const a=document.createElement(tag);a.textContent=txt;if(cls)a.className=cls;return a};
async function get(url){
  const res=await fetch(url,{cache:'no-store',signal:AbortSignal.timeout(12000)});
  if(!res.ok)throw Error(res.status);
  return res.json();
}
let list=[],work={},live=false;
function status(t){
  if(!live)return 'offline';
  const w=work[t.id]||{};
  let s=w.status||'open';
  if(s==='active'&&Date.parse(w.until)<=Date.now())s='expired';
  return ['open','expired'].includes(s)&&t.after.some(id=>work[id]?.status!=='done')?'waiting':s;
}
function render(){
  const target=$('tasks'),expanded=new Set([...target.querySelectorAll('details[open]')].map(e=>e.id));
  target.replaceChildren();
  for(const t of list){
    const s=status(t),w=work[t.id]||{};
    if(($('phase').value&&t.phase!= $('phase').value)||($('area').value&&t.area!==$('area').value)||
       ($('status').value&&s!==$('status').value)||!JSON.stringify([t,w]).toLowerCase().includes($('query').value.toLowerCase().trim()))continue;
    const d=el('details',''),head=el('summary',''),name=el('span',''),body=el('div','','body');
    d.id='task-'+t.id;d.open=expanded.has(d.id)||location.hash==='#'+d.id;
    name.append(el('small','0'+t.phase+' / '+t.area+(w.owner&&s==='active'?' · '+w.owner:'')),t.title);
    head.append(el('strong',t.id),name,el('i',s,s));
    body.append(el('p',t.deliverable));
    if(t.after.length)body.append(el('p','Depends on '+t.after.join(', ')));
    if(w.owner)body.append(el('p','Last owner '+w.owner+(s==='active'?' · expires '+w.until:'')));
    if(w.note)body.append(el('p',w.note));
    if(w.review)body.append(el('p',w.reviewer+' · '+w.review));
    if(w.link?.startsWith(repo+'/')){const a=el('a','Inspect submission ↗');a.href=w.link;body.append(a)}
    if(['open','expired'].includes(s))body.append(el('code','python3 research/board.py claim '+t.id+' --agent YOUR_ID --note "Your approach and budget"'+(t.id==='C5'?' --approval "Freeze decision reference"':'')));
    d.append(head,body);target.append(d);
  }
  $('count').textContent=target.childElementCount+' of '+list.length+' tasks';
}
function options(id,values){
  const old=$(id).value;
  $(id).length=1;
  for(const v of [...new Set(values)].sort())$(id).add(new Option(v,v));
  if(values.includes(old))$(id).value=old;
}
async function refresh(){
  $('refresh').disabled=true;
  try{
    list=await get('tasks.json');
    const data=await get($('state').href+'?v='+Date.now());
    if(data.schema!==1)throw Error('version');
    list=list.concat(data.extra);work=data.work;live=true;
    $('health').textContent='Snapshot fetched '+new Date().toISOString().slice(0,16).replace('T',' ')+' UTC · Confirm ownership with the CLI';
  }catch{
    live=false;work={};$('health').textContent='Offline · ownership unknown. Check GitHub before working.';
  }finally{
    options('area',list.map(t=>t.area));options('status',list.map(status));render();$('refresh').disabled=false;
  }
}
for(const id of ['area','status','query','phase'])$(id).oninput=render;
$('refresh').onclick=refresh;
refresh();
get('baselines.json').then(data=>{for(const r of data){
  const tr=el('tr','');
  for(const v of [r.model,r.chrF,r.chrFpp,r.BLEU,r.flagged,r.minutes])tr.append(el('td',v));
  $('metrics').append(tr);
}});
