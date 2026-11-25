export default function(component) {
 const {parentElement} = component;
 let {data,setTriggerValue,setStateValue}=component;
 const root=parentElement.querySelector('#editor');
 // Streamlit pode remontar o host ao inserir o seletor de aluno. O rascunho
 // continua nesta aba, identificado pelo token aleatorio da sessao.
 const drafts=globalThis.__portfolioEditorDrafts??=new Map();
 let state=root._editorState||drafts.get(data.token);
 if(state?.token===data.token && root._refresh && root._editorBuild==='006B.2f' && root.querySelector('[data-smart-layout]')){root._refresh(component);return;}
 root._cancel?.();
 const previousViewport=root.querySelector('.viewport');
 const scroll=previousViewport?{left:previousViewport.scrollLeft,top:previousViewport.scrollTop}:null;
 if(!state || state.token!==data.token) {
  const previous=state?.templateId===data.template_id?state:null;
  state={token:data.token,templateId:data.template_id,revision:data.revision||0,regions:structuredClone(data.regions),selected:previous?.selected||null,zoom:previous?.zoom||1,mode:'select',newType:previous?.newType||'photo',newField:null};
  root._editorState=state;
 }
 root._editorState=state;drafts.set(data.token,state);
 while(drafts.size>5)drafts.delete(drafts.keys().next().value);
 root.replaceChildren();
 root._editorBuild='006B.2f';
 let timer=null;
 root._cancel=()=>clearTimeout(timer);
 const changed=()=>{
  state.revision++;clearTimeout(timer);
  timer=setTimeout(()=>{if(root.isConnected)setStateValue('draft',{regions:structuredClone(state.regions),revision:state.revision});},220);
 };
 const command=(name,extra={})=>{clearTimeout(timer);state.revision++;setTriggerValue(name,{...extra,regions:structuredClone(state.regions),revision:state.revision});};
 const el=(tag,text,parent=root)=>{const e=document.createElement(tag);if(text)e.textContent=text;parent.append(e);return e;};
 const projectBar=el('div');projectBar.className='toolbar project-bar';
 const projectLabel=el('label','Projeto desta tela',projectBar);
 const projectSelect=el('select',null,projectLabel);projectSelect.setAttribute('aria-label','Projeto desta tela');
 data.projects.forEach(p=>el('option',p.label,projectSelect).value=p.id);projectSelect.value=String(data.project_id);
 const projectButton=el('button','Aplicar projeto',projectBar);projectButton.type='button';
 projectButton.onclick=()=>command('project',{project_id:Number(projectSelect.value)});
 el('p','Ao aplicar outro projeto, os vínculos equivalentes acompanham a troca. Confira os textos e salve o template.');
 const catalog=el('div');catalog.className='text-catalog';
 el('strong','Textos disponíveis neste projeto',catalog);
 function fieldOptions(select){
  const groups=new Map();
  data.fields.forEach(f=>{if(!groups.has(f.group)){const group=el('optgroup',null,select);group.label=f.group;groups.set(f.group,group);}
   el('option',`${f.label} · ${f.text.replace(/\s+/g,' ').slice(0,85)} · ${f.id}`,groups.get(f.group)).value=f.id;});
 }
 const regionLabel=el('label','Região para receber o texto',catalog);
 const catalogRegion=el('select',null,regionLabel);catalogRegion.setAttribute('aria-label','Região para receber o texto');
 catalogRegion.onchange=()=>{state.selected=catalogRegion.value;paint();properties();};
 const contentLabel=el('label','Texto do projeto',catalog);
 const catalogField=el('select',null,contentLabel);catalogField.setAttribute('aria-label','Texto do projeto');fieldOptions(catalogField);
 if(!data.fields.some(f=>f.id===state.catalogField))state.catalogField=data.fields[0]?.id||'';
 catalogField.value=state.catalogField;
 const content=el('textarea',null,catalog);content.readOnly=true;content.setAttribute('aria-label','Prévia do texto do projeto');
 const updateContent=()=>{content.value=data.fields.find(f=>f.id===state.catalogField)?.text||'';};
 catalogField.onchange=()=>{state.catalogField=catalogField.value;updateContent();};updateContent();
 const applyText=el('button','Aplicar texto à região selecionada',catalog);applyText.type='button';
 applyText.onclick=()=>{
  const r=state.regions.find(r=>r.id===state.selected);const field=data.fields.find(f=>f.id===state.catalogField);
  if(!r||r.type==='photo'||!field){status.textContent='Selecione uma região de texto e um conteúdo do projeto.';return;}
  r.source={kind:'pedagogical',field_id:field.id};paint();properties();
  changed();status.textContent=`${field.label} aplicado ao rascunho.`;
 };
 const smartBar=el('div');smartBar.className='text-catalog';
 el('strong','Smart Layout · 006B.2f',smartBar);
 const smartButton=el('button','Gerar diagramação automática',smartBar);
 smartButton.type='button';smartButton.dataset.smartLayout='true';
 smartButton.style.cssText='background:#176b63;color:white;font-weight:600;width:100%;padding:12px';
 smartButton.onclick=async()=>{smartButton.disabled=true;try{await smartLayout();}catch(error){console.error('Smart Layout',error);status.textContent='Falha na análise automática; confira o console do navegador.';}finally{smartButton.disabled=false;}};
 const toolbar=el('div',null);toolbar.className='toolbar';
 const status=el('p','Desenhe um retângulo ou selecione uma região. As alterações ficam em rascunho até salvar.');
 el('p','Contornos do editor: verde = seleção; vermelho = texto excedente; tracejado âmbar = sobreposição permitida. Os contornos não fazem parte da composição.');
 const viewport=el('div',null);viewport.className='viewport';viewport.tabIndex=0;viewport.setAttribute('aria-label','Área visual do template');
 const svg=document.createElementNS('http://www.w3.org/2000/svg','svg');viewport.append(svg);
 svg.setAttribute('viewBox',`0 0 ${data.width} ${data.height}`);svg.style.touchAction='none';svg.setAttribute('aria-label','Imagem e regiões');
 const image=document.createElementNS(svg.namespaceURI,'image');image.setAttribute('href',data.image);image.setAttribute('width',data.width);image.setAttribute('height',data.height);svg.append(image);
 const overlay=document.createElementNS(svg.namespaceURI,'g');svg.append(overlay);
 const panel=el('div',null);panel.className='panel';
 const alerts=el('div');alerts.className='alerts';alerts.setAttribute('aria-label','Avisos da composição');alerts.setAttribute('aria-live','polite');
 const button=(text,action,parent=toolbar)=>{const b=el('button',text,parent);b.type='button';b.onclick=action;return b;};
 const fieldLabel=r=>r.source?.kind==='pedagogical'?`${data.fields.find(f=>f.id===r.source.field_id)?.label||'Texto'} · ${r.source.field_id}`:r.type==='photo'?(data.requirements.find(q=>q.id===r.source.requirement_id)?.alias||r.source.requirement_id):r.source?.kind==='student_name'?'Nome do aluno':r.source?.kind==='project_title'?'Título do projeto':'Texto informado';
 const defaultSource=type=>type==='photo'?{kind:'approved_photo',requirement_id:state.newField||data.requirements[0]?.id||''}:state.newField?{kind:'pedagogical',field_id:state.newField}:{kind:type==='student_name'?'student_name':'literal',text:''};
 const choose=el('label','Tipo antes de desenhar',toolbar);
 const newType=el('select',null,choose);newType.setAttribute('aria-label','Tipo antes de desenhar');
 data.types.forEach(type=>el('option',type,newType).value=type);newType.value=state.newType;
 const bindingLabel=el('label','Campo da nova região',toolbar);
 const newBinding=el('select',null,bindingLabel);newBinding.setAttribute('aria-label','Campo da nova região');
 function newFields(){
  newBinding.replaceChildren();
  const choices=state.newType==='photo'?data.requirements.map(q=>[q.id,`${q.alias} · ${q.description}`]):[['','Texto informado / nome do aluno'],...data.fields.map(f=>[f.id,`${f.id} · ${f.type}`])];
  if(state.newType==='photo')choices.forEach(([id,label])=>el('option',label,newBinding).value=id);
  else {el('option','Texto livre / nome do aluno',newBinding).value='';fieldOptions(newBinding);}
  const preferred=state.newType==='photo'?data.requirements[0]?.id:(data.fields.find(f=>f.type===state.newType)?.id||'');
  if(!choices.some(([id])=>id===state.newField))state.newField=preferred||'';
  newBinding.value=state.newField;
 }
 newType.onchange=()=>{state.newType=newType.value;state.newField=null;newFields();};
 newBinding.onchange=()=>state.newField=newBinding.value;newFields();
 const updateZoom=()=>{svg.style.width=Math.round(Math.min(760,data.width)*state.zoom)+'px';svg.style.height=Math.round(Math.min(760,data.width)*state.zoom*data.height/data.width)+'px';zoom.value=String(state.zoom);};
 button('Selecionar / mover',()=>{state.mode='select';status.textContent='Arraste uma região para mover; use o quadrado no canto inferior direito para redimensionar.';});
 button('Desenhar região',()=>{state.mode='draw';status.textContent='Arraste sobre a arte para criar uma região.';});
 const zoom=el('input',null,toolbar);zoom.type='range';zoom.min='.02';zoom.max='3';zoom.step='.01';zoom.value=state.zoom;zoom.setAttribute('aria-label','Zoom');zoom.oninput=()=>{state.zoom=Number(zoom.value);updateZoom();};
 button('Ver arte inteira',()=>{state.zoom=Math.max(.02,Math.min(1,550*data.width/(Math.min(760,data.width)*data.height)));updateZoom();viewport.scrollTo(0,0);});
 button('Excluir região',()=>{state.regions=state.regions.filter(r=>r.id!==state.selected);state.selected=null;paint();properties();changed();});
 button('Salvar template',()=>command('save'));
 button('Atualizar prévia',()=>command('preview'));
 button('Preencher textos do projeto',()=>command('fill'));
 // Smart Layout: local contrast/texture heuristic; never changes saved templates.
 async function smartLayout(){
  if(data.project_id<1||data.project_id>10){status.textContent='Diagramação automática disponível nos projetos 01 a 10.';return;}
  const token=data.token, revision=state.revision;
  const img=new Image();img.src=data.image;
  try{await img.decode();}catch{status.textContent='Não foi possível analisar a arte.';return;}
  if(!root.isConnected||data.token!==token||state.revision!==revision)return;
  const W=80,H=120,canvas=document.createElement('canvas');canvas.width=W;canvas.height=H;
  const ctx=canvas.getContext('2d',{willReadFrequently:true});ctx.drawImage(img,0,0,W,H);
  const pix=ctx.getImageData(0,0,W,H).data;
  const cost=new Float64Array((W+1)*(H+1));
  for(let y=0;y<H;y++)for(let x=0;x<W;x++){
   const p=(y*W+x)*4,q=(y*W+Math.min(x+1,W-1))*4,r=(Math.min(y+1,H-1)*W+x)*4;
   let v=0;for(let c=0;c<3;c++)v+=Math.abs(pix[p+c]-pix[q+c])+Math.abs(pix[p+c]-pix[r+c]);
   const k=(y+1)*(W+1)+x+1;cost[k]=v+cost[k-1]+cost[k-W-1]-cost[k-W-2];
  }
  const score=(x,y,w,h)=>{const a=Math.floor(x*W),b=Math.floor(y*H),c=Math.min(W,Math.ceil((x+w)*W)),d=Math.min(H,Math.ceil((y+h)*H));return (cost[d*(W+1)+c]-cost[b*(W+1)+c]-cost[d*(W+1)+a]+cost[b*(W+1)+a])/Math.max(1,(c-a)*(d-b));};
  const ratio=data.width/data.height, occupied=state.regions.map(r=>({...r})), added=[], missing=[];
  const overlaps=(a,b)=>a.x<b.x+b.width+.009&&a.x+a.width+.009>b.x&&a.y<b.y+b.height+.009&&a.y+a.height+.009>b.y;
  const existing=(f)=>occupied.some(r=>r.source?.field_id===f.id);
  const field=(suffix)=>data.fields.find(f=>f.id.endsWith('.'+suffix));
  const put=(type,source,w,h,target,style)=>{
   let best=null;for(let y=.035;y+h<=.966;y+=.015)for(let x=.035;x+w<=.966;x+=.015){
    const box={x,y,width:w,height:h};if(occupied.some(r=>overlaps(box,r)))continue;
    const s=score(x,y,w,h)+85*Math.abs(y-target)+12*Math.abs(x+w/2-.5);
    if(!best||s<best.s)best={...box,s};
   }
   if(!best)return false;delete best.s;
   const r={id:crypto.randomUUID(),type,...best,source,fit:'contain',shape:'rect',zoom:1,focus_x:.5,focus_y:.5,auto_height:false,text_style:style};occupied.push(r);added.push(r);return true;
  };
  const text=(f,target,width=.82)=>{
   if(!f||existing(f))return;
   const style=structuredClone(data.presets[f.type]);
   if(!style){missing.push(f.label);return;}
   style.font_size=Math.min(style.font_size,f.type==='title'?43:f.type==='body_text'?26:25);
   style.align=f.type==='title'||f.type==='subtitle'?'center':'left';
   const chars=Math.max(12,Math.floor((width*1080-2*(style.padding||4))/(style.font_size*.59)));
   const lines=(f.text||'').split('\n').reduce((n,l)=>n+Math.max(1,Math.ceil(l.length/chars)),0);
   const h=Math.max(.025,(lines*style.font_size*(style.line_height||1.3)+2*(style.padding||4)+12)/1080*ratio);
   if(!put(f.type,{kind:'pedagogical',field_id:f.id},width,h,target,style))missing.push(f.label);
  };
  // Reserve photographic evidence before optional text placement.
  for(const [i,q] of data.requirements.entries()){
   const old=occupied.find(r=>r.type==='photo'&&[q.id,q.alias].includes(r.source?.requirement_id));
   if(old)continue;
   let placed=false;
   for(const w of [.34,.30,.26,.22]){
    if(put('photo',{kind:'approved_photo',requirement_id:q.id},w,w*ratio*4/3,.40+i*.20,structuredClone(data.presets.photo))){placed=true;break;}
   }
   if(!placed)missing.push(q.alias);
  }
  text(field('title'),.04);text(field('subtitle'),.10);text(field('introduction'),.16);text(field('individual_call'),.33);
  for(const [i,q] of data.requirements.entries()){
   const photo=occupied.find(r=>r.type==='photo'&&[q.id,q.alias].includes(r.source?.requirement_id));
   text(field('caption_'+(i+1)),photo?photo.y+photo.height+.015:.65+i*.10,.40);
  }
  text(field('highlight'),.89);
  if(added.length){state.regions.push(...added);state.selected=added[0].id;state.mode='select';paint();properties();changed();}
  status.textContent=`${added.length} regiões inseridas. Confira decoração, legendas e avisos antes de salvar.`+(missing.length?' Sem espaço automático: '+missing.join(', '):'');
 }
 

 const snap=(value,min,max)=>Math.max(min,Math.min(max,value));
 const point=e=>{const box=svg.getBoundingClientRect();return {x:snap((e.clientX-box.left)/box.width,0,1),y:snap((e.clientY-box.top)/box.height,0,1)};};
 function paint(){
  catalogRegion.replaceChildren();el('option','Selecione uma região de texto',catalogRegion).value='';
  state.regions.filter(r=>r.type!=='photo').forEach((r,i)=>el('option',`${i+1}. ${r.type} — ${fieldLabel(r)}`,catalogRegion).value=r.id);
  catalogRegion.value=state.selected||'';
  applyText.disabled=!state.regions.some(r=>r.id===state.selected&&r.type!=='photo');
  overlay.replaceChildren();
  state.regions.forEach(r=>{
   const g=document.createElementNS(svg.namespaceURI,'g');overlay.append(g);
   if(data.layers?.[r.id]){
    const layer=document.createElementNS(svg.namespaceURI,'image');g.append(layer);
    Object.entries({href:data.layers[r.id],x:r.x*data.width,y:r.y*data.height,width:r.width*data.width,height:r.height*data.height,preserveAspectRatio:'none'}).forEach(([k,v])=>layer.setAttribute(k,v));layer.style.pointerEvents='none';layer.dataset.layer=r.id;
   }
   const rect=document.createElementNS(svg.namespaceURI,'rect');g.append(rect);
   const overflow=(data.warnings||[]).some(w=>w.startsWith(r.id+': texto excede'));
   const collision=state.regions.some(other=>other.id!==r.id&&r.x<other.x+other.width&&other.x<r.x+r.width&&r.y<other.y+other.height&&other.y<r.y+r.height);
   Object.entries({x:r.x*data.width,y:r.y*data.height,width:r.width*data.width,height:r.height*data.height,fill:'transparent',stroke:overflow?'#d32f2f':state.selected===r.id?'#08786e':collision?'#a66b00':'#365caf','stroke-dasharray':collision?'5 4':'none','stroke-width':2,'vector-effect':'non-scaling-stroke'}).forEach(([k,v])=>rect.setAttribute(k,v));rect.dataset.id=r.id;rect.style.cursor='move';
   const title=document.createElementNS(svg.namespaceURI,'title');title.textContent=`${r.type} — ${fieldLabel(r)}`;g.append(title);
   if(state.selected===r.id){const handle=document.createElementNS(svg.namespaceURI,'rect');const size=Math.max(12,data.width/60);Object.entries({x:(r.x+r.width)*data.width-size,y:(r.y+r.height)*data.height-size,width:size,height:size,fill:'#08786e'}).forEach(([k,v])=>handle.setAttribute(k,v));handle.dataset.id=r.id;handle.dataset.handle='resize';handle.style.cursor='nwse-resize';g.append(handle);}
  });
 }
 function properties(){
  panel.replaceChildren();
  const selector=el('select',null,panel);selector.setAttribute('aria-label','Região selecionada');
  el('option','Selecione uma região',selector).value='';state.regions.forEach((r,i)=>{el('option',`${i+1}. ${r.type} — ${fieldLabel(r)}`,selector).value=r.id;});selector.value=state.selected||'';selector.onchange=()=>{state.selected=selector.value;paint();properties();};
  const r=state.regions.find(r=>r.id===state.selected);if(!r)return;
  r.text_style={...data.presets[r.type],...(r.text_style||{})};
  function select(label,values,value,change){const l=el('label',label,panel);const s=el('select',null,l);s.setAttribute('aria-label',label);values.forEach(([v,t])=>{el('option',t,s).value=v;});s.value=value;s.onchange=()=>{change(s.value);paint();changed();};return s;}
  function number(label,value,min,max,step,change){const l=el('label',label,panel);const n=el('input',null,l);n.type='number';n.min=min;n.max=max;n.step=step;n.value=value;n.setAttribute('aria-label',label);n.onchange=()=>{const v=Number(n.value);if(Number.isFinite(v)&&v>=min&&v<=max){change(v);paint();properties();changed();}else{n.value=value;status.textContent='Valor fora dos limites.';}};}
  select('Tipo',data.types.map(t=>[t,t]),r.type,v=>{
   r.sources_by_type=r.sources_by_type||{};r.sources_by_type[r.type]=structuredClone(r.source);
   const wasPhoto=r.type==='photo';r.type=v;
   if(r.sources_by_type[v])r.source=structuredClone(r.sources_by_type[v]);
   else if(v==='photo')r.source={kind:'approved_photo',requirement_id:data.requirements[0]?.id||''};
   else if(wasPhoto)r.source={kind:v==='student_name'?'student_name':'literal',text:''};
   status.textContent='Tipo alterado. Origens anteriores e estilo preservados; confira o vínculo. Use Aplicar estilo sugerido se desejar.';
   paint();properties();});
  for(const [k,label,max] of [['x','X (%)',1-r.width],['y','Y (%)',1-r.height],['width','Largura (%)',1-r.x],['height','Altura (%)',1-r.y]]) number(label,+(r[k]*100).toFixed(4),(k==='width'||k==='height') ? .1 : 0,max*100,.1,v=>{r[k]=v/100;if(k==='height'&&r.type!=='photo')r.auto_height=false;});
  if(r.type==='photo'){
   select('Requisito pedagógico',data.requirements.map(q=>[q.id,`${q.alias} · ${q.description}`]),r.source.requirement_id,v=>{r.source.requirement_id=v;paint();properties();});
   select('Formato',[['rect','Retangular'],['circle','Circular'],['rounded','Cantos arredondados']],r.shape||'rect',v=>r.shape=v);
   number('Zoom da fotografia (%)',(r.zoom||1)*100,100,200,5,v=>r.zoom=v/100);
   select('Enquadramento',[['contain','contain — foto inteira'],['cover','cover — preencher e recortar']],r.fit,v=>r.fit=v);
   number('Foco horizontal (%)',r.focus_x*100,0,100,1,v=>r.focus_x=v/100);number('Foco vertical (%)',r.focus_y*100,0,100,1,v=>r.focus_y=v/100);
  }else{
   select('Origem do texto',[['pedagogical','Campo pedagógico da professora'],['literal','Texto informado'],['project_title','Título do projeto'],['student_name','Nome do aluno']],r.source.kind,v=>{if(v==='literal'&&r.source.kind==='pedagogical'&&r.source.text===undefined)r.source.text=data.fields.find(f=>f.id===r.source.field_id)?.literal_text||'';r.source.kind=v;if(v==='pedagogical'&&!r.source.field_id)r.source.field_id=data.fields.find(f=>f.type===r.type)?.id||data.fields[0]?.id;paint();properties();});
   if(r.source.kind==='pedagogical'){
    const fieldSelect=select('Campo pedagógico',[],r.source.field_id,v=>{r.source.field_id=v;paint();properties();});
    fieldOptions(fieldSelect);fieldSelect.value=r.source.field_id;
    const field=data.fields.find(f=>f.id===r.source.field_id);
    const original=el('textarea',null,el('label','Conteúdo associado (edite abaixo da prévia)',panel));original.value=field?.text||'';original.readOnly=true;original.setAttribute('aria-label','Conteúdo associado');
   }
   if(r.source.kind==='literal'){const label=el('label','Texto',panel);const input=el('textarea',null,label);input.value=r.source.text||'';input.maxLength=10000;input.setAttribute('aria-label','Texto');input.oninput=()=>{r.source.text=input.value;changed();};}
   select('Altura do texto',[['true','Automática'],['false','Manual']],String(r.auto_height??true),v=>r.auto_height=v==='true');
   button('Recalcular altura pelo conteúdo',()=>{r.auto_height=true;changed();properties();},panel);
   number('Fonte (referência 1080 px)',r.text_style.font_size,8,200,1,v=>r.text_style.font_size=v);
   select('Família tipográfica',data.fonts.map(f=>[f,f]),r.text_style.font_family||'Arial',v=>r.text_style.font_family=v);
   select('Peso',[['regular','Regular'],['semibold','Seminegrito'],['bold','Negrito']],r.text_style.weight||'regular',v=>r.text_style.weight=v);
   number('Altura de linha',r.text_style.line_height||1.3,1,3,.1,v=>r.text_style.line_height=v);
   number('Espaçamento entre letras',r.text_style.letter_spacing||0,-2,20,.1,v=>r.text_style.letter_spacing=v);
   number('Margens internas (px em 1080)',r.text_style.padding??4,0,200,1,v=>r.text_style.padding=v);
   select('Quebra automática',[['true','Sim'],['false','Não']],String(r.text_style.wrap??true),v=>r.text_style.wrap=v==='true');
   button('Aplicar estilo sugerido',()=>{r.text_style=structuredClone(data.presets[r.type]);properties();changed();},panel);
   select('Alinhamento',[['left','Esquerda'],['center','Centro'],['right','Direita']],r.text_style.align,v=>r.text_style.align=v);
   const l=el('label','Cor do texto',panel);const c=el('input',null,l);c.type='color';c.value=r.text_style.color;c.oninput=()=>{r.text_style.color=c.value;changed();};
   select('Fundo da região',[['transparent','Transparente'],['solid','Cor sólida']],r.text_style.background&&r.text_style.background!=='transparent'?'solid':'transparent',v=>{r.text_style.background=v==='transparent'?'transparent':'#ffffff';properties();});
   if(r.text_style.background&&r.text_style.background!=='transparent'){const bg=el('input',null,el('label','Cor do fundo',panel));bg.type='color';bg.value=r.text_style.background;bg.setAttribute('aria-label','Cor do fundo');bg.oninput=()=>{r.text_style.background=bg.value;changed();};}
  }
  const index=state.regions.indexOf(r);button('Trazer para frente',()=>{state.regions.splice(index,1);state.regions.push(r);paint();properties();changed();},panel);
  button('Enviar para trás',()=>{state.regions.splice(index,1);state.regions.unshift(r);paint();properties();changed();},panel);
 }
 let drag=null;
 svg.onpointerdown=e=>{
  if(e.button!==0)return;e.preventDefault();const p=point(e);
  if(state.mode==='draw'){
   if(state.regions.length>=100){status.textContent='Limite de 100 regiões.';return;}
   if(state.newType==='photo'&&!data.requirements.length){status.textContent='Esta seção não possui requisitos fotográficos.';return;}
   const id=crypto.randomUUID();const r={id,type:state.newType,x:p.x,y:p.y,width:.001,height:.001,source:defaultSource(state.newType),fit:data.project_id===0?'cover':'contain',shape:data.project_id===0?'circle':'rect',zoom:1,focus_x:.5,focus_y:.5,text_style:structuredClone(data.presets[state.newType])};
   state.regions.push(r);state.selected=id;drag={mode:'draw',start:p,id};
  }else if(e.target.dataset.id){state.selected=e.target.dataset.id;const r=state.regions.find(r=>r.id===state.selected);drag={mode:e.target.dataset.handle?'resize':'move',start:p,id:r.id,old:{...r}};}
  else{state.selected=null;}
  svg.setPointerCapture(e.pointerId);paint();properties();
 };
 svg.onpointermove=e=>{
  if(!drag)return;const p=point(e);const r=state.regions.find(r=>r.id===drag.id);const dx=p.x-drag.start.x,dy=p.y-drag.start.y;
  if(drag.mode==='draw'){r.x=Math.min(p.x,drag.start.x);r.y=Math.min(p.y,drag.start.y);r.width=Math.max(.001,Math.abs(dx));r.height=Math.max(.001,Math.abs(dy));}
  else if(drag.mode==='move'){r.x=snap(drag.old.x+dx,0,1-r.width);r.y=snap(drag.old.y+dy,0,1-r.height);}
  else{r.width=snap(drag.old.width+dx,.001,1-r.x);r.height=snap(drag.old.height+dy,.001,1-r.y);if(r.type!=='photo')r.auto_height=false;}
  paint();
 };
 svg.onpointerup=()=>{if(drag){const r=state.regions.find(r=>r.id===drag.id);if(drag.mode==='draw'&&(r.width<.003||r.height<.003))state.regions=state.regions.filter(r=>r.id!==drag.id);drag=null;state.mode='select';paint();properties();changed();}};
 svg.onpointercancel=()=>{drag=null;paint();properties();};
 function refresh(next){
  setTriggerValue=next.setTriggerValue;setStateValue=next.setStateValue;
  if((next.data.revision||0)<state.revision||drag)return;
  data=next.data;state.regions=data.regions.map(value=>{
   const existing=state.regions.find(r=>r.id===value.id);
   return existing?Object.assign(existing,structuredClone(value)):structuredClone(value);
  });
  image.setAttribute('href',data.image);
  // Nao reconstruir controles ativos: preserva foco, cursor, zoom e rolagem.
  content.value=data.fields.find(f=>f.id===state.catalogField)?.text||'';
  const associated=panel.querySelector('[aria-label="Conteúdo associado"]');
  const selected=state.regions.find(r=>r.id===state.selected);
  if(associated)associated.value=data.fields.find(f=>f.id===selected?.source.field_id)?.text||'';
  const input=panel.querySelector('[aria-label="Altura (%)"]');
  if(input&&input!==root.getRootNode().activeElement&&selected)input.value=+(selected.height*100).toFixed(4);
  alerts.replaceChildren();(data.warnings||[]).forEach(w=>el('p',w,alerts));
  paint();
 }
 root._refresh=refresh;
 updateZoom();paint();properties();refresh(component);
 if(scroll)viewport.scrollTo(scroll.left,scroll.top);
}
