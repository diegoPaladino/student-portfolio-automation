// Bundled as Pages advanced-mode _worker.js; private data never enters ASSETS.
import api from './worker.js';
import paired from './paired-worker.js';
import upload from './upload-worker.js';
export default {async fetch(request,env,ctx){
 const url=new URL(request.url);
 if(url.pathname==='/ops/upload')return upload.fetch(request,env,ctx);
 if(url.pathname.startsWith('/api/'))return (env.ACCESS_MODE==='paired'?paired:api).fetch(request,env,ctx);
 // Explicit static allowlist: never let SPA fallbacks pretend private files exist.
 const path=url.pathname;
 if(request.method!=='GET'&&request.method!=='HEAD')return new Response(null,{status:405,headers:{'Cache-Control':'no-store'}});
 if(!(path==='/'||path==='/index.html'||/^\/(?:app|access|decorations|choreography)\.(?:js|css)$/.test(path)||/^\/art\/(?:environment\/)?[a-z-]+\.webp$/.test(path)||path==='/art/registry.json'||/^\/fonts\/[a-z-]+\.(?:ttf|txt)$/.test(path)))return new Response(null,{status:404,headers:{'Cache-Control':'no-store','X-Content-Type-Options':'nosniff'}});
 const asset=await env.ASSETS.fetch(request);
 // The application shell must not inherit a zone's browser-cache TTL.
 // Artwork/fonts keep their existing policy; authenticated responses are separate.
 if(path==='/'||path==='/index.html'||/\.(?:js|css)$/.test(path)){
  const result=new Response(asset.body,asset);
  result.headers.set('Cache-Control','no-store, max-age=0');
  result.headers.set('CDN-Cache-Control','no-store');
  result.headers.set('Cloudflare-CDN-Cache-Control','no-store');
  result.headers.set('Pragma','no-cache');
  result.headers.set('Expires','0');
  return result;
 }
 return asset;
}};
