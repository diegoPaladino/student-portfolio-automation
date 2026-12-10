export default function(component){
 const {parentElement,data,setTriggerValue}=component;
 const root=parentElement.querySelector('#artistic-editor');
 const priorRoot=globalThis.__portfolioActiveArtisticRoot;
 if(priorRoot&&priorRoot!==root){priorRoot._dispose?.();priorRoot.replaceChildren();}
 globalThis.__portfolioActiveArtisticRoot=root;
 if(root._ready&&root.querySelector('.art-canvas'))return;
 root._dispose?.();root._ready=true;
 let registry=data.registry;
 /* DACE_ENGINE */
 let layer=structuredClone(data.module.artistic_layer||{mode:'auto',objects:[]}),selected=0,playing=true;
 const el=(tag,text,parent=root)=>{const e=document.createElement(tag);if(text)e.textContent=text;parent.append(e);return e;};
 const toolbar=el('div');toolbar.className='art-toolbar';
 const library=el('select',null,toolbar);library.setAttribute('aria-label','Biblioteca artística');
 registry.assets.forEach(a=>el('option',a.label||a.id,library).value=a.id);
 const add=el('button','Inserir objeto',toolbar),remove=el('button','Remover objeto',toolbar),automatic=el('button','Restaurar automático',toolbar),play=el('button','Pausar animação',toolbar),save=el('button','Salvar camada artística',toolbar);
 const list=el('select',null,toolbar);list.setAttribute('aria-label','Objeto selecionado');
 const libraryPanel=el('details');el('summary','Ver biblioteca de objetos',libraryPanel);
 const tiles=el('div',null,libraryPanel);tiles.className='art-library';
 registry.assets.forEach(asset=>{const tile=el('button',null,tiles);tile.type='button';tile.setAttribute('aria-label','Inserir '+(asset.label||asset.id));const thumb=el('img',null,tile);thumb.src=asset.src;thumb.alt='';thumb.loading='lazy';el('span',asset.label||asset.id,tile);tile.onclick=()=>{library.value=asset.id;add.click();};});
 const controls=el('div');controls.className='art-controls';
 const inputs={};
 for(const [key,label] of Object.entries({x:'Posição X',y:'Posição Y',width:'Tamanho',speed:'Velocidade',amplitude:'Amplitude',delay:'Atraso',depth:'Profundidade',rotation:'Rotação',opacity:'Opacidade'})){
  const field=el('label',label,controls),input=el('input',null,field);input.type='number';input.setAttribute('aria-label',label);input.min=data.limits[key][0];input.max=data.limits[key][1];input.step=['amplitude','delay','depth','rotation'].includes(key)?'1':'.01';inputs[key]=input;
  input.onchange=()=>{if(layer.objects[selected]){layer.objects[selected][key]=Math.max(+input.min,Math.min(+input.max,+input.value));draw();}};
 }
 for(const [key,label,values] of [['behavior','Comportamento',data.behaviors],['trajectory','Trajetória',['auto','sinuous','crossing','stationary']],['variant','Cor',['original','warm','cool']]]){
  const field=el('label',label,controls),input=el('select',null,field);input.setAttribute('aria-label',label);inputs[key]=input;
  values.forEach(v=>el('option',v,input).value=v);input.onchange=()=>{if(layer.objects[selected]){layer.objects[selected][key]=input.value;draw();}};
 }
 const note=el('p');note.className='art-note';
 const viewport=el('div');viewport.className='art-viewport';
 const canvas=el('div',null,viewport);canvas.className='chapter visible art-canvas';
 const background=el('img',null,canvas);background.src=data.background;background.alt='Arte-matriz do módulo';background.style.width='100%';background.draggable=false;
 const manual=()=>{if(layer.mode!=='custom'){layer={mode:'custom',objects:plan(data.module,0).map((item,i)=>({asset:item.asset,x:item.box?.x??.03+i*.30,y:item.box?.y??.7,width:item.box?.width??.24,speed:1,amplitude:35,delay:i,depth:1,rotation:0,opacity:1,behavior:'auto',trajectory:'auto',variant:'original'}))};}};
 function draw(){
  canvas.querySelector('.artistic-layer')?.remove();const module={...data.module,artistic_layer:layer};canvas.append(artisticComposition(module,0));
  canvas.classList.toggle('tab-hidden',!playing);
  list.replaceChildren();(layer.mode==='custom'?layer.objects:plan(module,0)).forEach((o,i)=>{const opt=el('option',`${i+1} · ${o.asset}`,list);opt.value=i;});
  list.value=String(selected);
  const current=layer.objects?.[selected];
  Object.entries(inputs).forEach(([key,input])=>{input.disabled=!current;input.value=current?.[key]??({behavior:'auto',trajectory:'auto',variant:'original',speed:1,amplitude:35,delay:0,depth:1,rotation:0,opacity:1,width:.24,x:.1,y:.7}[key]);});
  note.textContent=layer.mode==='auto'?'Composição automática. Insira um objeto para personalizar.':(playing?'Arraste os objetos para posicionar. ':'Animação pausada para posicionar. Use Animar prévia para reproduzir. ')+'Posições sobre textos ou fotografias são transferidas para a faixa artística na prévia e na experiência.';
  canvas.querySelectorAll('.ornament').forEach((node,index)=>{
   node.style.pointerEvents='auto';node.style.cursor='grab';
   node.onpointerdown=e=>{
    playing=false;canvas.classList.add('tab-hidden');play.textContent='Animar prévia';
    manual();selected=index;const box=canvas.getBoundingClientRect(),start={x:e.clientX,y:e.clientY,ox:layer.objects[index].x,oy:layer.objects[index].y};node.setPointerCapture(e.pointerId);
    node.onpointermove=move=>{const o=layer.objects[index];o.x=Math.max(0,Math.min(.98-o.width,start.ox+(move.clientX-start.x)/box.width));o.y=Math.max(0,Math.min(.98-o.width*data.module.width/data.module.height,start.oy+(move.clientY-start.y)/(box.width*data.module.height/data.module.width)));inputs.x.value=o.x.toFixed(3);inputs.y.value=o.y.toFixed(3);};
    node.onpointerup=()=>{node.onpointermove=null;draw();};node.onpointercancel=()=>{node.onpointermove=null;draw();};
   };
  });
 }
 add.onclick=()=>{manual();if(layer.objects.length>=12)return;layer.objects.push({asset:library.value,x:.35,y:.6,width:.24,speed:1,amplitude:35,delay:0,depth:1,rotation:0,opacity:1,behavior:'auto',trajectory:'auto',variant:'original'});selected=layer.objects.length-1;playing=false;play.textContent='Animar prévia';draw();};
 remove.onclick=()=>{manual();layer.objects.splice(selected,1);selected=Math.max(0,selected-1);draw();};
 automatic.onclick=()=>{layer={mode:'auto',objects:[]};selected=0;draw();};
 play.onclick=()=>{playing=!playing;play.textContent=playing?'Pausar animação':'Animar prévia';draw();};
 list.onchange=()=>{manual();selected=+list.value;draw();};
 save.onclick=()=>setTriggerValue('save',structuredClone(layer));draw();
 const observer=new IntersectionObserver(entries=>canvas.classList.toggle('visible',entries[0].isIntersecting));observer.observe(canvas);
 const visibility=()=>canvas.classList.toggle('tab-hidden',document.hidden||!playing);
 document.addEventListener('visibilitychange',visibility);
 root._dispose=()=>{observer.disconnect();document.removeEventListener('visibilitychange',visibility);};
}
