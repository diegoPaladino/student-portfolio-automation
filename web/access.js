// Universal access never requires a fragment. Clear retired invitation URLs
// without exchanging or persisting their secret.
(()=>{
 const fragment=location.hash;
 if(fragment.startsWith('#invite=')){
  history.replaceState(null,'',location.pathname);
 }
})();
