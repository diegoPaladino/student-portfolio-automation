// Server-authorized access adapter; requires D1, private R2 and same-origin HTTPS.
const encoder=new TextEncoder();
const csp="default-src 'none'; frame-ancestors 'none'; base-uri 'none'";
const hash=async value=>Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',encoder.encode(value)))).map(b=>b.toString(16).padStart(2,'0')).join('');
const fresh=()=>Array.from(crypto.getRandomValues(new Uint8Array(32))).map(b=>b.toString(16).padStart(2,'0')).join('');
function response(status,body='{}',kind='application/json',cookie){
 const headers=new Headers({'Content-Type':kind,'Cache-Control':'no-store','Referrer-Policy':'no-referrer','X-Content-Type-Options':'nosniff','X-Frame-Options':'DENY','X-Robots-Tag':'noindex, nofollow, noarchive','Content-Security-Policy':csp});
 if(cookie)headers.set('Set-Cookie',cookie);
 if(kind==='application/pdf')headers.set('Content-Disposition','attachment; filename="portfolio-2026.pdf"');
 return new Response(body,{status,headers});
}
async function boundedJson(request){
 if(request.headers.get('Content-Type')!=='application/json')throw new Error('input');
 const reader=request.body?.getReader();if(!reader)throw new Error('input');let bytes=0,parts=[];
 try{while(true){const {done,value}=await reader.read();if(done)break;bytes+=value.byteLength;if(bytes>4096)throw new Error('input');parts.push(value);}}
 finally{await reader.cancel();}
 const combined=new Uint8Array(bytes);let offset=0;for(const part of parts){combined.set(part,offset);offset+=part.length;}
 const data=JSON.parse(new TextDecoder().decode(combined));if(!data||Array.isArray(data)||typeof data!=='object')throw new Error('input');return data;
}
const cookie=session=>`portfolio_session=${session}; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=${session?3600:0}`;
export {response,boundedJson,hash,fresh};
async function authorized(request,db,now){
 const session=(request.headers.get('Cookie')||'').match(/(?:^|;\s*)portfolio_session=([a-zA-Z0-9_-]{40,128})(?:;|$)/)?.[1];
 if(!session)return null;
 return db.prepare(`SELECT p.subject,p.active_release FROM sessions s JOIN tokens t ON t.verifier=s.token_verifier JOIN subjects p ON p.subject=t.subject WHERE s.verifier=? AND s.expires>? AND t.expires>? AND t.revoked=0`).bind(await hash(session),now,now).first();
}
export default {async fetch(request,env){
 try{
  const url=new URL(request.url),db=env.ACCESS_DB,now=Math.floor(Date.now()/1000);
  if(url.protocol!=='https:'||url.search)return response(403);
  if(!url.pathname.startsWith('/api/'))return response(404);
  if(request.method==='POST'){
   if(request.headers.get('Origin')!==url.origin)return response(403);
   let data;try{data=await boundedJson(request);}catch{return response(400);}
   if(url.pathname==='/api/login'){
    const client=await hash(request.headers.get('CF-Connecting-IP')||'unknown'),window=Math.floor(now/60);
    const count=await db.prepare(`INSERT INTO attempts VALUES (?,?,1) ON CONFLICT(client) DO UPDATE SET window=excluded.window,count=CASE WHEN attempts.window=excluded.window THEN attempts.count+1 ELSE 1 END RETURNING count`).bind(client,window).first();
    if(count.count>10)return response(429);
    await db.prepare('DELETE FROM attempts WHERE window<?').bind(window-2).run();
    const token=typeof data.token==='string'&&data.token.length<=256?data.token:'';
    const valid=await db.prepare('SELECT verifier FROM tokens WHERE verifier=? AND revoked=0 AND expires>?').bind(await hash(token),now).first();
    if(!valid)return response(401);
    const session=fresh();
    await db.prepare('DELETE FROM sessions WHERE expires<=?').bind(now).run();
    await db.prepare('INSERT INTO sessions VALUES (?,?,?)').bind(await hash(session),valid.verifier,now+3600).run();
    return response(200,'{}','application/json',cookie(session));
   }
   if(url.pathname==='/api/logout'){
    const session=(request.headers.get('Cookie')||'').match(/(?:^|;\s*)portfolio_session=([a-zA-Z0-9_-]{40,128})(?:;|$)/)?.[1];
    if(session)await db.prepare('DELETE FROM sessions WHERE verifier=?').bind(await hash(session)).run();
    return response(200,'{}','application/json',cookie(''));
   }
   return response(404);
  }
  if(request.method!=='GET')return response(405);
  const access=await authorized(request,db,now);
  if(!access||!access.active_release)return response(401);
  if(!/^[a-f0-9]{32}$/.test(access.subject)||!/^[a-f0-9]{32}$/.test(access.active_release))return response(503);
  let name;
  if(url.pathname==='/api/manifest')name='manifest.json';
  else if(url.pathname.startsWith('/api/resource/')){
   name=url.pathname.slice('/api/resource/'.length);
   if(!/^(?:[a-f0-9]{64}\.webp|portfolio\.pdf)$/.test(name))return response(404);
  }else return response(404);
  const prefix=`releases/${access.subject}/${access.active_release}/`;
  const marker=await env.PRIVATE_PORTFOLIOS.get(prefix+'complete.json');if(!marker)return response(503);
  const complete=await marker.json();if(!Object.hasOwn(complete.files,name))return response(404);
  const object=await env.PRIVATE_PORTFOLIOS.get(prefix+name);if(!object)return response(404);
  const type=name.endsWith('.webp')?'image/webp':name.endsWith('.pdf')?'application/pdf':'application/json; charset=utf-8';
  return response(200,object.body,type);
 }catch{return response(503);}
}};
