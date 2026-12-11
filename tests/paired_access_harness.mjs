// Actual paired Worker against transactional SQLite, deterministic synthetic data.
import {DatabaseSync} from 'node:sqlite';
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import paired,{mac} from '../cloudflare/paired-worker.js';
import uploader from '../cloudflare/upload-worker.js';
const database=new DatabaseSync(':memory:');database.exec(readFileSync('cloudflare/paired-schema.sql','utf8'));
const db={prepare(sql){return {bind(...args){return {sql,args,async first(){return database.prepare(sql).get(...args)||null;},async run(){return {meta:{changes:Number(database.prepare(sql).run(...args).changes)}};}};}};},async batch(statements){
 database.exec('BEGIN');try{const results=statements.map(({sql,args})=>{
  const statement=database.prepare(sql);
  if(/RETURNING/i.test(sql))return {results:statement.all(...args),meta:{changes:1}};
  const result=statement.run(...args);return {results:[],meta:{changes:Number(result.changes)}};
 });database.exec('COMMIT');return results;}catch(error){database.exec('ROLLBACK');throw error;}
}};
let now=1900000000;Date.now=()=>now*1000;
const realm='homologation',pepper='S'.repeat(64),origin='https://synthetic.example',subject='a'.repeat(32),second='b'.repeat(32),release='c'.repeat(32),asset='d'.repeat(64)+'.webp',other='e'.repeat(64)+'.webp';
const objects=new Map();
for(const [owner,name] of [[subject,asset],[second,other]]){
 const prefix=`${realm}/releases/${owner}/${release}/`;
 objects.set(prefix+'complete.json',JSON.stringify({files:{[name]:'synthetic','manifest.json':'synthetic','portfolio.pdf':'synthetic'}}));
 objects.set(prefix+'manifest.json',JSON.stringify({subject:owner}));objects.set(prefix+name,'SYNTHETIC');objects.set(prefix+'portfolio.pdf','PDF');
 database.prepare('INSERT INTO paired_releases VALUES (?,?,?)').run(realm,owner,release);
}
const env={ACCESS_DB:db,ACCESS_PEPPER:pepper,ACCESS_REALM:realm,PRIVATE_PORTFOLIOS:{async get(key){const body=objects.get(key);return body===undefined?null:{body,async json(){return JSON.parse(body);}};}}};
async function invite(owner,link,code,expires=now+86400){
 const verifier=await mac(pepper,'link:'+link),codeVerifier=await mac(pepper,'code:'+verifier+':'+code);
 database.prepare('INSERT INTO paired_invites VALUES (?,?,?,?,?,0)').run(verifier,realm,owner,codeVerifier,expires);return verifier;
}
const linkA='A'.repeat(43),linkB='B'.repeat(43);const inviteA=await invite(subject,linkA,'K7M4'),inviteB=await invite(second,linkB,'B3T8');
function req(path,body,cookie='',ip='client-1',requestOrigin=origin){return new Request(origin+path,{method:body===undefined?'GET':'POST',headers:{...(body===undefined?{}:{'Content-Type':'application/json','Origin':requestOrigin}),'CF-Connecting-IP':ip,...(cookie?{Cookie:cookie}:{})},body:body===undefined?undefined:JSON.stringify(body)});}
const call=(path,body,cookie,ip,from)=>paired.fetch(req(path,body,cookie,ip,from),env);
const cookies=result=>result.headers.getSetCookie().map(v=>v.split(';')[0]).filter(v=>!v.endsWith('=')).join('; ');
const checks=[];function equal(label,actual,expected){assert.equal(actual,expected,label);checks.push(label);}
equal('code alone denied',(await call('/api/login',{code:'K7M4'})).status,401);
equal('invalid link denied',(await call('/api/context',{link:'X'.repeat(43)})).status,401);
equal('foreign origin denied',(await call('/api/context',{link:linkA},'','x','https://foreign.example')).status,403);
equal('anonymous resource denied',(await call('/api/resource/'+asset)).status,401);
let result=await call('/api/context',{link:linkA});equal('link exchange',result.status,200);let context=cookies(result);
assert.ok(['Secure','HttpOnly','SameSite=Strict','Path=/'].every(v=>result.headers.get('Set-Cookie').includes(v)));
equal('incompatible link code denied',(await call('/api/login',{code:'B3T8'},context)).status,401);
equal('progressive delay',(await call('/api/login',{code:'K7M4'},context)).status,429);now+=6;
result=await call('/api/login',{code:'k7m4'},context);equal('case insensitive four-character login',result.status,200);const session=cookies(result);
equal('one-use context replay denied',(await call('/api/login',{code:'K7M4'},context)).status,401);
equal('own manifest',(await call('/api/manifest',undefined,session)).status,200);
equal('own resource',(await call('/api/resource/'+asset,undefined,session)).status,200);
equal('cross subject resource',(await call('/api/resource/'+other,undefined,session)).status,404);
equal('private HTML denied',(await call('/api/resource/private.html',undefined,session)).status,404);
equal('private no-store',(await call('/api/resource/portfolio.pdf',undefined,session)).headers.get('Cache-Control'),'no-store');
equal('realm separation',(await paired.fetch(req('/api/manifest',undefined,session),{...env,ACCESS_REALM:'production'})).status,401);
database.prepare('UPDATE paired_invites SET revoked=1 WHERE verifier=?').run(inviteA);
equal('revocation kills live session',(await call('/api/manifest',undefined,session)).status,401);
equal('revoked link denied',(await call('/api/context',{link:linkA})).status,401);
context=cookies(await call('/api/context',{link:linkB}));now+=601;
equal('temporary context expiry',(await call('/api/login',{code:'B3T8'},context)).status,401);
context=cookies(await call('/api/context',{link:linkB}));result=await call('/api/login',{code:'B3T8'},context);equal('second subject login',result.status,200);let sessionB=cookies(result);
equal('reverse isolation',(await call('/api/resource/'+asset,undefined,sessionB)).status,404);now+=3601;
equal('session expiration',(await call('/api/manifest',undefined,sessionB)).status,401);
now+=86400;context=cookies(await call('/api/context',{link:linkB}));equal('credential expiration',(await call('/api/login',{code:'B3T8'},context)).status,401);
// Distributed guesses share a per-link counter across different clients.
const linkC='C'.repeat(43);const verifierC=await invite(subject,linkC,'F9R2',now+86400);context=cookies(await call('/api/context',{link:linkC}));
for(let i=0;i<5;i++){equal('distributed failed guess '+i,(await call('/api/login',{code:'H5C7'},context,'different-client-'+i)).status,401);now+=5*(2**i)+1;}
equal('shared link budget despite rotated clients',(await call('/api/login',{code:'F9R2'},context,'fresh-client')).status,429);
now+=901;context=cookies(await call('/api/context',{link:linkC}));result=await call('/api/login',{code:'F9R2'},context);equal('temporary block recovers',result.status,200);sessionB=cookies(result);
equal('logout',(await call('/api/logout',{},sessionB)).status,200);equal('logout revoked session',(await call('/api/manifest',undefined,sessionB)).status,401);
// One transaction prevents two successful consumers of one context.
context=cookies(await call('/api/context',{link:linkC}));const race=await Promise.all([call('/api/login',{code:'F9R2'},context),call('/api/login',{code:'F9R2'},context)]);
equal('atomic single-consumer context',race.filter(v=>v.status===200).length,1);
// Persistent global budget cannot be avoided by rotating clients or links.
database.prepare('INSERT OR REPLACE INTO paired_limits VALUES (?,?,?)').run(realm+':login-global-minute',Math.floor(now/60)*60,60);
context=cookies(await call('/api/context',{link:linkC}));equal('global budget',(await call('/api/login',{code:'F9R2'},context,'new-global-client')).status,429);
const bad=await call('/api/login',{code:'F9R2'});equal('generic failure body',await bad.text(),'{}');
const linkD='D'.repeat(43);await invite(second,linkD,'H5C7',now+86400);
const winningSession=cookies(race.find(v=>v.status===200));
equal('new individual link changes context',(await call('/api/context',{link:linkD},winningSession)).status,200);
equal('new link clears previous authenticated subject',(await call('/api/manifest',undefined,winningSession)).status,401);
// Upload capability is disabled without secrets and never accepts arbitrary keys.
equal('upload disabled',(await uploader.fetch(new Request(origin+'/ops/upload',{method:'PUT'}),env)).status,404);
equal('upload unapproved',(await uploader.fetch(new Request(origin+'/ops/upload',{method:'PUT'}),{...env,UPLOAD_SECRET:'x'.repeat(64),UPLOAD_JOB:'f'.repeat(32)})).status,403);
console.log(JSON.stringify({passed:checks.length,checks}));database.close();
