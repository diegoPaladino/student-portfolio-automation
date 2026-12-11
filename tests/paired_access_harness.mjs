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
 database.prepare('INSERT INTO paired_invites VALUES (?,?,?,?,?,0)').run(verifier,realm,owner,codeVerifier,expires);
 database.prepare('INSERT INTO universal_codes VALUES (?,?,?,?) ON CONFLICT(realm,subject) DO UPDATE SET code_lookup=excluded.code_lookup,invite=excluded.invite').run(realm,await mac(pepper,'universal:'+realm+':'+code),verifier,owner);return verifier;
}
const linkA='A'.repeat(43),linkB='B'.repeat(43);const inviteA=await invite(subject,linkA,'K7M4'),inviteB=await invite(second,linkB,'B3T8');
function req(path,body,cookie='',ip='client-1',requestOrigin=origin){return new Request(origin+path,{method:body===undefined?'GET':'POST',headers:{...(body===undefined?{}:{'Content-Type':'application/json','Origin':requestOrigin}),'CF-Connecting-IP':ip,...(cookie?{Cookie:cookie}:{})},body:body===undefined?undefined:JSON.stringify(body)});}
const call=(path,body,cookie,ip,from)=>paired.fetch(req(path,body,cookie,ip,from),env);
const cookies=result=>result.headers.getSetCookie().map(v=>v.split(';')[0]).filter(v=>!v.endsWith('=')).join('; ');
const checks=[];function equal(label,actual,expected){assert.equal(actual,expected,label);checks.push(label);}
equal('anonymous manifest denied',(await call('/api/manifest')).status,401);
equal('anonymous photo denied',(await call('/api/resource/'+asset)).status,401);
equal('anonymous PDF denied',(await call('/api/resource/portfolio.pdf')).status,401);
equal('foreign origin denied',(await call('/api/login',{code:'K7M4'},'','x','https://foreign.example')).status,403);
equal('wrong code denied',(await call('/api/login',{code:'H5C7'})).status,401);
equal('wrong code backoff',(await call('/api/login',{code:'H5C7'})).status,429);now+=6;
equal('invalid format denied',(await call('/api/login',{code:'TOOLONG'})).status,401);
equal('non-string code denied',(await call('/api/login',{code:1234})).status,401);
let result=await call('/api/login',{code:'k7m4'});equal('code alone, case insensitive login',result.status,200);let session=cookies(result);
equal('secure cookie attributes',['Secure','HttpOnly','SameSite=Strict','Path=/'].every(v=>result.headers.get('Set-Cookie').includes(v)),true);
equal('own manifest',(await call('/api/manifest',undefined,session)).status,200);
equal('correct subject',(await (await call('/api/manifest',undefined,session)).json()).subject,subject);
equal('own photo',(await call('/api/resource/'+asset,undefined,session)).status,200);
equal('cross subject photo denied',(await call('/api/resource/'+other,undefined,session)).status,404);
equal('private HTML denied',(await call('/api/resource/private.html',undefined,session)).status,404);
equal('path traversal denied',(await call('/api/resource/../portfolio.pdf',undefined,session)).status,404);
equal('PDF downloadable',(await call('/api/resource/portfolio.pdf',undefined,session)).status,200);
equal('private no-store',(await call('/api/resource/portfolio.pdf',undefined,session)).headers.get('Cache-Control'),'no-store');
equal('realm separation',(await paired.fetch(req('/api/manifest',undefined,session),{...env,ACCESS_REALM:'production'})).status,401);
equal('failed new login',(await call('/api/login',{code:'J8P6'},session)).status,401);
equal('failed new login invalidates previous session',(await call('/api/manifest',undefined,session)).status,401);
now+=61;result=await call('/api/login',{code:'B3T8'});equal('second subject login without context',result.status,200);let sessionB=cookies(result);
equal('second correct subject',(await (await call('/api/manifest',undefined,sessionB)).json()).subject,second);
equal('reverse isolation',(await call('/api/resource/'+asset,undefined,sessionB)).status,404);
equal('logout',(await call('/api/logout',{},sessionB)).status,200);
equal('logout revokes session',(await call('/api/manifest',undefined,sessionB)).status,401);
result=await call('/api/login',{code:'K7M4'});session=cookies(result);
database.prepare('UPDATE paired_invites SET revoked=1 WHERE verifier=?').run(inviteA);
equal('revocation kills live session',(await call('/api/manifest',undefined,session)).status,401);
equal('revoked code denied',(await call('/api/login',{code:'K7M4'})).status,401);
result=await call('/api/login',{code:'B3T8'});sessionB=cookies(result);now+=3601;
equal('session expiration',(await call('/api/manifest',undefined,sessionB)).status,401);
now+=86400;equal('credential expiration',(await call('/api/login',{code:'B3T8'})).status,401);
// Different guessed values are still bounded by persistent client/global counters.
now+=61;
for(let i=0;i<5;i++){equal('distributed guess '+i,(await call('/api/login',{code:'F9R2'},'','rotated-client-'+i)).status,401);now+=5*(2**i)+1;}
equal('same guessed code budget across clients',(await call('/api/login',{code:'F9R2'},'','fresh-client')).status,429);
now+=901;const linkC='C'.repeat(43);await invite(subject,linkC,'F9R2',now+86400);
result=await call('/api/login',{code:'F9R2'});equal('temporary block recovers',result.status,200);session=cookies(result);
database.prepare('INSERT OR REPLACE INTO paired_limits VALUES (?,?,?)').run(realm+':login-global-minute',Math.floor(now/60)*60,60);
equal('global budget despite rotated client',(await call('/api/login',{code:'F9R2'},'','new-global-client')).status,429);
equal('generic failure body',await (await call('/api/login',{code:'AAAA'},'','new-client')).text(),'{}');
now+=61;database.prepare('INSERT OR REPLACE INTO paired_limits VALUES (?,?,?)').run(realm+':login-global-day',Math.floor(now/86400)*86400,1000);
equal('daily global budget',(await call('/api/login',{code:'F9R2'},'','new-day-client')).status,429);
let duplicateRejected=false;
try{database.prepare('INSERT INTO universal_codes VALUES (?,?,?,?)').run(realm,await mac(pepper,'universal:'+realm+':F9R2'),inviteB,second);}catch{duplicateRejected=true;}
equal('unique realm code enforced',duplicateRejected,true);
equal('upload disabled',(await uploader.fetch(new Request(origin+'/ops/upload',{method:'PUT'}),env)).status,404);
equal('upload unapproved',(await uploader.fetch(new Request(origin+'/ops/upload',{method:'PUT'}),{...env,UPLOAD_SECRET:'x'.repeat(64),UPLOAD_JOB:'f'.repeat(32)})).status,403);
console.log(JSON.stringify({passed:checks.length,checks}));database.close();
