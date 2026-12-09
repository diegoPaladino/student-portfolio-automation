// Original vector motifs. Decoration never represents a child's evidence.
const motifs={
 plane:'<path d="M3 30 60 7 37 57 27 37Z" fill="#e7a16a"/><path d="m3 30 57-23-33 30Z" fill="#ffe9cd"/><path d="m27 37 33-30-23 50Z" fill="#c97750"/>',
 balloon:'<path d="M32 3C0 3 4 33 29 46L27 52h10l-2-6C60 33 64 3 32 3Z" fill="#e0a475"/><path d="M32 3C13 8 18 34 32 47Z" fill="#f8d6b6"/><path d="m32 52-5 10" stroke="#8b6d5a"/>',
 flower:'<path d="M32 34v29m0-12L15 42m17 4 17-12" stroke="#77916c" stroke-width="4"/><path d="M32 24C4-5 4 43 27 32 0 54 57 53 38 32 64 45 61 1 35 24 46-9 13-5 32 24" fill="#e8b1aa"/><path d="m25 25 13-1-5 13Z" fill="#f9df8e"/>',
 butterfly:'<path d="M31 32C-6-6-6 51 28 42 5 65 43 66 33 39 60 66 70 7 35 30Z" fill="#ba9eca"/><path d="m31 29 4 21" stroke="#76627c" stroke-width="3"/><path d="m6 14 24 17L14 33Z" fill="#e6d6ec"/>',
 leaf:'<path d="M6 57C-3 10 40 0 59 4 62 39 44 62 6 57Z" fill="#789a73"/><path d="M6 57 51 12 30 56Z" fill="#b9c99b"/>',
 star:'<path d="m32 2 9 19 21 3-16 16 4 22-18-10-20 10 4-22L1 24l22-3Z" fill="#e6b960"/><path d="m32 2 0 31L1 24l22-3Zm0 31 18 29-18-10-20 10Z" fill="#fae3aa"/>',
 book:'<path d="M3 9 31 15 61 8v45l-30 7L3 54Z" fill="#93aea7"/><path d="m7 5 24 10v39L7 47Zm28 10L57 5v42l-22 7Z" fill="#f5eddb"/>',
 pencil:'<path d="m20 6 18-4 16 49-9 12-14-7Z" fill="#dfa65e"/><path d="m20 6 9-2 16 47-14 5Z" fill="#f9dba0"/><path d="m31 56 14 7 9-12Z" fill="#e4c2a4"/>',
 fruit:'<path d="M32 16C3-2-7 54 23 61c9 3 10-1 18 0C70 60 68 0 32 16Z" fill="#d99179"/><path d="M32 16Q28 1 48 1 47 13 32 16" fill="#82966c"/><path d="M14 23 29 19 23 53Z" fill="#efb49a"/>',
 drop:'<path d="M32 1C28 18 4 29 8 47 16 72 61 64 58 39 56 26 38 13 32 1Z" fill="#8ab6c5"/><path d="M32 1 18 43l21 14Z" fill="#c7e1e4"/>',
 bee:'<path d="M28 28C5 2-1 37 25 36 51-3 68 32 39 37" fill="#dbe7dd"/><path d="M14 33 34 24 53 37 44 53 23 54 10 43Z" fill="#dcb665"/><path d="m24 29 5 25m9-29 5 28" stroke="#7e765d" stroke-width="6"/>',
 seed:'<path d="M14 48C1 20 19 0 43 7 66 15 59 43 38 56Z" fill="#b68d61"/><path d="M14 48 43 7 38 56Z" fill="#ddbb8d"/>',
 plant:'<path d="m13 41 39 0-8 21H21Z" fill="#c98e73"/><path d="M32 43V17" stroke="#76916a" stroke-width="4"/><path d="M31 30C4 29 9 6 13 8 30 9 34 18 31 30Zm3-9C33 2 55 0 58 4 60 19 43 24 34 21Z" fill="#9cb58c"/>',
 mask:'<path d="m7 6 49 3-5 31-20 18L13 43Z" fill="#bc9ab6"/><path d="m7 6 24 4v48L13 43Z" fill="#d9bdd0"/><path d="m15 22 11 1m12 1 11 1M23 37q8 12 20-1" fill="none" stroke="#705d75" stroke-width="4"/>',
 ribbon:'<path d="M4 18 58 6 49 29 20 35 43 48 35 62 6 44 15 26Z" fill="#d89b8b"/><path d="m4 18 54-12-9 23-34-3Z" fill="#f1c3ac"/>',
 letter:'<path d="m24 5 14 0 23 55H46l-5-14H20l-5 14H2Zm7 16-7 15h13Z" fill="#b5a0bf"/><path d="m24 5 7 16-7 15-9 24H2Z" fill="#dac8df"/>',
 confetti:'<path d="m9 5 13 4-6 17-13-4Zm29 19 18-7 5 13-18 7ZM17 45l12-7 10 17-13 7Z" fill="#dca78c"/><path d="m37 1 8 10-11 8-8-10ZM4 37l8-4 4 8-8 4Z" fill="#a6b797"/>'
};
// Order follows the existing approved catalog: literacy, theatre, stories,
// planting, sensory garden, water, responsibility, family seeds, food, creativity.
const contexts=[['plane','balloon'],['book','letter'],['mask','ribbon'],['book','star'],['plant','seed'],['flower','bee'],['drop','leaf'],['pencil','book'],['seed','butterfly'],['fruit','leaf'],['pencil','confetti'],['book','star'],['plane','flower']];
export function decorate(module, seed){
 const container=document.createElement('div');container.className='decorations';container.setAttribute('aria-hidden','true');
 const project=module.project,exclusions=[...module.photos.map(p=>p.box),...module.text.map(t=>t.box).filter(Boolean)];
 const marginX=14/module.width,marginY=36/module.height;
 const overlaps=(a,b)=>a.x-marginX<b.x+b.width&&b.x<a.x+a.width+marginX&&a.y-marginY<b.y+b.height&&b.y<a.y+a.height+marginY;
 (contexts[project%contexts.length]||contexts[0]).forEach((name,i)=>{
  const width=.055,height=width*module.width/module.height;
  const candidates=[.20,.72,.90,.07].flatMap(y=>[.003,.942].map(x=>({x,y,width,height})));
  const box=candidates.find(candidate=>!exclusions.some(b=>overlaps(candidate,b)));
  if(!box)return;exclusions.push(box);
  const item=document.createElement('span');item.className='ornament '+(i?'foreground':'ambient');
  item.innerHTML=`<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg">${motifs[name]}</svg>`;
  item.style.left=box.x*100+'%';item.style.top=box.y*100+'%';item.style.width=box.width*100+'%';
  item.style.setProperty('--delay',`${-((seed+project*7+i*13)%19)}s`);item.style.setProperty('--duration',`${12+(project*3+i*5)%11}s`);
  container.append(item);
 });return container;
}
