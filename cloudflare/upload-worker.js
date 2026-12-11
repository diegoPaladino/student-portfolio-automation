// Job-scoped, expiring upload capability. No listing, deletion or arbitrary keys.
import {response} from './worker.js';
const enc=new TextEncoder();
export default {async fetch(request,env){
 try{
  if(!env.UPLOAD_SECRET||!env.UPLOAD_JOB||!['PUT','HEAD'].includes(request.method)||new URL(request.url).search)return response(404);
  const key=request.headers.get('X-Object-Key')||'',signature=request.headers.get('Authorization')?.replace(/^Upload /,'')||'';
  if(!/^[a-f0-9]{64}$/.test(signature)||key.length>256)return response(403);
  const signing=await crypto.subtle.importKey('raw',enc.encode(env.UPLOAD_SECRET),{name:'HMAC',hash:'SHA-256'},false,['verify']);
  const signed=enc.encode(env.UPLOAD_JOB+':'+key);
  if(!await crypto.subtle.verify('HMAC',signing,Uint8Array.from(signature.match(/../g),b=>parseInt(b,16)),signed))return response(403);
  const now=Math.floor(Date.now()/1000),db=env.ACCESS_DB;
  const item=await db.prepare(`SELECT o.sha256,o.bytes,o.marker,j.realm FROM publication_objects o JOIN publication_jobs j ON j.id=o.job WHERE o.job=? AND o.key=? AND j.expires>? AND (j.kind='synthetic' OR j.approved=1) AND j.state IN ('prepared','uploading')`).bind(env.UPLOAD_JOB,key,now).first();
  if(!item||!key.startsWith(item.realm+'/releases/')||item.bytes>32*1024*1024)return response(403);
  if(item.marker){const missing=await db.prepare('SELECT COUNT(*) AS n FROM publication_objects WHERE job=? AND marker=0 AND verified=0').bind(env.UPLOAD_JOB).first();if(missing.n)return response(409);}
  const existing=await env.PRIVATE_PORTFOLIOS.head(key);
  if(existing){
   const sum=existing.checksums?.sha256;const hex=sum&&Array.from(new Uint8Array(sum)).map(b=>b.toString(16).padStart(2,'0')).join('');
   if(existing.size!==item.bytes||hex!==item.sha256)return response(409);
  }else{
   if(request.method==='HEAD')return response(404);
   if(request.headers.get('Content-Length')!==String(item.bytes))return response(400);
   await env.PRIVATE_PORTFOLIOS.put(key,request.body,{sha256:item.sha256,httpMetadata:{contentType:key.endsWith('.pdf')?'application/pdf':key.endsWith('.webp')?'image/webp':'application/json',cacheControl:'no-store'},customMetadata:{sha256:item.sha256}});
   const stored=await env.PRIVATE_PORTFOLIOS.head(key);
   if(!stored||stored.size!==item.bytes||!stored.checksums?.sha256)return response(503);
  }
  await db.prepare('UPDATE publication_objects SET verified=1 WHERE job=? AND key=?').bind(env.UPLOAD_JOB,key).run();
  return response(200,JSON.stringify({verified:true,sha256:item.sha256,bytes:item.bytes}));
 }catch{return response(503);}
}};
