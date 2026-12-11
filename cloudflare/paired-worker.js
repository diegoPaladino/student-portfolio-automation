// Universal four-character access. Server HMAC lookup; private session authorization.
import {response,boundedJson,hash,fresh} from './worker.js';
const enc=new TextEncoder();
const alphabet='ABCDEFGHJKMNPQRSTUVWXYZ23456789';
const hex=bytes=>Array.from(new Uint8Array(bytes)).map(b=>b.toString(16).padStart(2,'0')).join('');
const unhex=value=>Uint8Array.from(value.match(/../g)||[],b=>parseInt(b,16));
export async function mac(secret,value){
 const key=await crypto.subtle.importKey('raw',enc.encode(secret),{name:'HMAC',hash:'SHA-256'},false,['sign']);
 return hex(await crypto.subtle.sign('HMAC',key,enc.encode(value)));
}
async function checkMac(secret,value,expected){
 if(!/^[a-f0-9]{64}$/.test(expected||''))return false;
 const key=await crypto.subtle.importKey('raw',enc.encode(secret),{name:'HMAC',hash:'SHA-256'},false,['verify']);
 return crypto.subtle.verify('HMAC',key,unhex(expected),enc.encode(value));
}
const cookie=(name,value,age)=>`__Host-dipe_${name}=${value}; Path=/; Secure; HttpOnly; SameSite=Strict; Max-Age=${value?age:0}`;
const getCookie=(request,name)=>(request.headers.get('Cookie')||'').match(new RegExp('(?:^|;\\s*)__Host-dipe_'+name+'=([a-f0-9]{64})(?:;|$)'))?.[1]||'';
function answer(status,data={},cookies=[],retry){
 const result=response(status,JSON.stringify(data));
 for(const value of cookies)result.headers.append('Set-Cookie',value);
 if(retry)result.headers.set('Retry-After',String(retry));
 return result;
}
async function budgets(db,realm,items,now){
 // Counters are updated in one D1 transaction; no instance-local limits.
 const results=await db.batch(items.map(([key,seconds,limit])=>db.prepare(`INSERT INTO paired_limits VALUES (?,?,1) ON CONFLICT(bucket) DO UPDATE SET window=excluded.window,count=CASE WHEN paired_limits.window=excluded.window THEN MIN(paired_limits.count+1,?) ELSE 1 END RETURNING count`).bind(realm+':'+key,Math.floor(now/seconds)*seconds,limit+1)));
 return results.every((value,index)=>value.results[0].count<=items[index][2]);
}
async function context(request,env,now){
 const raw=getCookie(request,'context');if(!raw)return null;
 return env.ACCESS_DB.prepare(`SELECT c.verifier,i.verifier AS invite,i.code_verifier FROM paired_contexts c JOIN paired_invites i ON i.verifier=c.invite WHERE c.verifier=? AND c.expires>? AND i.expires>? AND i.revoked=0 AND i.realm=?`).bind(await hash(raw),now,now,env.ACCESS_REALM).first();
}
async function authorize(request,env,now){
 const raw=getCookie(request,'session');if(!raw)return null;
 return env.ACCESS_DB.prepare(`SELECT i.subject,p.active_release FROM paired_sessions s JOIN paired_invites i ON i.verifier=s.invite JOIN paired_releases p ON p.realm=i.realm AND p.subject=i.subject WHERE s.verifier=? AND s.expires>? AND i.expires>? AND i.revoked=0 AND i.realm=?`).bind(await hash(raw),now,now,env.ACCESS_REALM).first();
}
export default {async fetch(request,env){
 try{
  const url=new URL(request.url),db=env.ACCESS_DB,now=Math.floor(Date.now()/1000),realm=env.ACCESS_REALM;
  if(!['homologation','production'].includes(realm)||!env.ACCESS_PEPPER||env.ACCESS_PEPPER.length<43)return answer(503);
  if(url.protocol!=='https:'||url.search)return answer(403);
  if(request.method==='POST'){
   if(request.headers.get('Origin')!==url.origin)return answer(403);
   let data;try{data=await boundedJson(request);}catch{return answer(400);}
   const client=await mac(env.ACCESS_PEPPER,'client:'+Math.floor(now/86400)+':'+(request.headers.get('CF-Connecting-IP')||'unknown'));
   if(url.pathname==='/api/context'){
    if(!await budgets(db,realm,[['exchange-global',60,200],['exchange-client:'+client,60,30]],now))return answer(429,{},[],60);
    const secret=typeof data.link==='string'&&/^[A-Za-z0-9_-]{43}$/.test(data.link)?data.link:'';
    const verifier=await mac(env.ACCESS_PEPPER,'link:'+secret);
    const invite=await db.prepare('SELECT verifier FROM paired_invites WHERE verifier=? AND realm=? AND expires>? AND revoked=0').bind(verifier,realm,now).first();
    if(!secret||!invite)return answer(401);
    const raw=fresh();
    await db.batch([
     db.prepare('DELETE FROM paired_contexts WHERE expires<=?').bind(now),
     db.prepare('DELETE FROM paired_sessions WHERE verifier=?').bind(await hash(getCookie(request,'session'))),
     db.prepare('INSERT INTO paired_contexts SELECT ?,verifier,? FROM paired_invites WHERE verifier=? AND realm=? AND revoked=0 AND expires>?').bind(await hash(raw),now+600,verifier,realm,now)
    ]);
    return answer(200,{ready:true},[cookie('context',raw,600),cookie('session','',0)]);
   }
   if(url.pathname==='/api/login'){
    // A new login attempt never leaves another child's old session usable.
    const old=getCookie(request,'session');
    if(old)await db.prepare('DELETE FROM paired_sessions WHERE verifier=?').bind(await hash(old)).run();
    const cleared=[cookie('session','',0),cookie('context','',0)];
    const code=typeof data.code==='string'?data.code.trim().toUpperCase():'';
    const lookup=await mac(env.ACCESS_PEPPER,'universal:'+realm+':'+code);
    const attempt=realm+':universal:'+lookup;
    if(!await budgets(db,realm,[['login-global-minute',60,60],['login-global-day',86400,1000],['login-client:'+client,60,10],['login-code:'+lookup,900,5],['login-code-day:'+lookup,86400,20]],now))return answer(429,{},cleared,60);
    const backoff=await db.prepare('SELECT until FROM paired_backoff WHERE invite=?').bind(attempt).first();
    if(backoff&&backoff.until>now)return answer(429,{},cleared,Math.min(900,backoff.until-now));
    const current=code.length===4&&[...code].every(c=>alphabet.includes(c))?await db.prepare(`SELECT i.verifier AS invite,i.code_verifier FROM universal_codes u JOIN paired_invites i ON i.verifier=u.invite AND i.realm=u.realm AND i.subject=u.subject JOIN paired_releases p ON p.realm=i.realm AND p.subject=i.subject WHERE u.realm=? AND u.code_lookup=? AND i.revoked=0 AND i.expires>? AND p.active_release IS NOT NULL`).bind(realm,lookup,now).first():null;
    const valid=current&&await checkMac(env.ACCESS_PEPPER,'code:'+current.invite+':'+code,current.code_verifier);
    if(!valid){
     await db.prepare(`INSERT INTO paired_backoff VALUES (?,1,?,?) ON CONFLICT(invite) DO UPDATE SET failures=CASE WHEN updated<? THEN 1 ELSE MIN(failures+1,9) END,until=?+MIN(900,5*(1<<MIN(CASE WHEN updated<? THEN 0 ELSE failures END,8))),updated=?`).bind(attempt,now+5,now,now-1800,now,now-1800,now).run();
     return answer(401,{},cleared);
    }
    const raw=fresh();
    const result=await db.batch([
     db.prepare(`INSERT INTO paired_sessions SELECT ?,i.verifier,? FROM universal_codes u JOIN paired_invites i ON i.verifier=u.invite AND i.realm=u.realm AND i.subject=u.subject JOIN paired_releases p ON p.realm=i.realm AND p.subject=i.subject WHERE u.realm=? AND u.code_lookup=? AND i.verifier=? AND i.revoked=0 AND i.expires>? AND p.active_release IS NOT NULL`).bind(await hash(raw),now+3600,realm,lookup,current.invite,now),
     db.prepare('DELETE FROM paired_sessions WHERE expires<=?').bind(now),
     db.prepare('DELETE FROM paired_backoff WHERE invite=?').bind(attempt),
     db.prepare('DELETE FROM paired_limits WHERE window<? AND bucket LIKE ?').bind(now-172800,realm+':%')
    ]);
    if(result[0].meta.changes!==1)return answer(401,{},cleared);
    return answer(200,{},[cookie('session',raw,3600),cookie('context','',0)]);
   }
   if(url.pathname==='/api/logout'){
    const raw=getCookie(request,'session');
    if(raw)await db.prepare('DELETE FROM paired_sessions WHERE verifier=?').bind(await hash(raw)).run();
    return answer(200,{},[cookie('session','',0),cookie('context','',0)]);
   }
   return answer(404);
  }
  if(request.method!=='GET')return answer(405);
  if(url.pathname==='/api/context')return answer(200,{ready:!!await context(request,env,now)});
  const access=await authorize(request,env,now);if(!access||!access.active_release)return answer(401);
  if(!/^[a-f0-9]{32}$/.test(access.subject)||!/^[a-f0-9]{32}$/.test(access.active_release))return answer(503);
  let name;
  if(url.pathname==='/api/manifest')name='manifest.json';
  else if(url.pathname.startsWith('/api/resource/'))name=url.pathname.slice(14);
  if(!name||!/^(?:manifest\.json|[a-f0-9]{64}\.webp|portfolio\.pdf)$/.test(name))return answer(404);
  const prefix=`${realm}/releases/${access.subject}/${access.active_release}/`;
  const marker=await env.PRIVATE_PORTFOLIOS.get(prefix+'complete.json');if(!marker)return answer(503);
  const complete=await marker.json();if(!Object.hasOwn(complete.files,name))return answer(404);
  const object=await env.PRIVATE_PORTFOLIOS.get(prefix+name);if(!object)return answer(404);
  return response(200,object.body,name.endsWith('.webp')?'image/webp':name.endsWith('.pdf')?'application/pdf':'application/json; charset=utf-8');
 }catch{return answer(503);}
}};
