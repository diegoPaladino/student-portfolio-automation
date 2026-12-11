// Fragments never reach HTTP. Remove the invite from this history entry before
// app startup; never persist it in local/session storage, analytics or a URL.
(()=>{
 const fragment=location.hash;
 if(fragment.startsWith('#invite=')){
  const value=fragment.slice(8);
  if(/^[A-Za-z0-9_-]{43}$/.test(value))window.dipeInvite=value;
  history.replaceState(null,'',location.pathname);
 }
})();
