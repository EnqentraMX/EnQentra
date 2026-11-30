/* EnQentra — lógica del sitio */
const ENQ = {
  // WhatsApp del equipo de ventas (formato 52 + 10 dígitos). Vacío = el usuario elige contacto.
  waVentas: '',
  precio: '$500'
};

const PALETAS = [
  ['#FF2E7E','#7B3BF5','#FFB21A'], ['#14C4A2','#2F6BFF','#FFF6EA'], ['#FFB21A','#FF2E7E','#120B24'],
  ['#7B3BF5','#120B24','#14C4A2'], ['#2F6BFF','#14C4A2','#FFB21A'], ['#FF7A2E','#FF2E7E','#FFF6EA'],
  ['#120B24','#FF2E7E','#FFB21A'], ['#14C4A2','#FFB21A','#120B24']
];

function hash(s){let h=2166136261;for(const c of s){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return h>>>0}
function rnd(seed){let t=seed;return()=>{t+=0x6D2B79F5;let r=Math.imul(t^t>>>15,1|t);r^=r+Math.imul(r^r>>>7,61|r);return((r^r>>>14)>>>0)/4294967296}}

/* Portada generativa: patrón tipo papel picado + arco, única por salón */
function portada(seed, texto, variante=0){
  const r = rnd(hash(seed)+variante*97);
  const [a,b,c] = PALETAS[(hash(seed)+variante)%PALETAS.length];
  const id = 'g'+hash(seed+variante);
  const formas = [];
  const n = 7 + Math.floor(r()*5);
  for(let i=0;i<n;i++){
    const x=r()*400, y=r()*300, s=10+r()*38, rot=r()*360, t=Math.floor(r()*4), op=(.18+r()*.5).toFixed(2);
    if(t===0) formas.push(`<circle cx="${x}" cy="${y}" r="${s}" fill="${c}" opacity="${op}"/>`);
    else if(t===1) formas.push(`<rect x="${x}" y="${y}" width="${s}" height="${s}" fill="${c}" opacity="${op}" transform="rotate(${rot} ${x} ${y})"/>`);
    else if(t===2) formas.push(`<path d="M${x} ${y-s} L${x+s*.3} ${y-s*.3} L${x+s} ${y} L${x+s*.3} ${y+s*.3} L${x} ${y+s} L${x-s*.3} ${y+s*.3} L${x-s} ${y} L${x-s*.3} ${y-s*.3}Z" fill="${c}" opacity="${op}"/>`);
    else formas.push(`<circle cx="${x}" cy="${y}" r="${s}" fill="none" stroke="${c}" stroke-width="3" opacity="${op}"/>`);
  }
  const iniciales = texto.replace(/[^A-Za-zÁÉÍÓÚÑáéíóúñ0-9 ]/g,'').split(' ').filter(w=>w.length>2 && !/^(de|del|las|los|la|el|y)$/i.test(w)).slice(0,2).map(w=>w[0]).join('').toUpperCase() || texto[0];
  const arcoX = 120 + r()*160;
  return `<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
    <defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>
    <pattern id="${id}p" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="13" cy="13" r="2" fill="#fff" opacity=".18"/></pattern></defs>
    <rect width="400" height="300" fill="url(#${id})"/><rect width="400" height="300" fill="url(#${id}p)"/>
    ${formas.join('')}
    <path d="M${arcoX-70} 300 V190 a70 70 0 0 1 140 0 V300Z" fill="#fff" opacity=".14"/>
    <path d="M${arcoX-44} 300 V200 a44 44 0 0 1 88 0 V300Z" fill="#fff" opacity=".12"/>
    <text x="380" y="285" text-anchor="end" font-family="Bricolage Grotesque, sans-serif" font-weight="800" font-size="120" fill="#fff" opacity=".9" letter-spacing="-6">${variante?'':iniciales}</text>
  </svg>`;
}

/* Papel picado colgante */
function picado(cont, cuantos){
  const col=['#FF2E7E','#FFB21A','#14C4A2','#7B3BF5','#2F6BFF','#FF7A2E'];
  let h='<div class="cuerda"></div>';
  for(let i=0;i<cuantos;i++){
    const c=col[i%col.length];
    h+=`<svg viewBox="0 0 80 100"><path d="M0 0H80V82L72 90L64 82L56 90L48 82L40 90L32 82L24 90L16 82L8 90L0 82Z" fill="${c}"/>
      <circle cx="40" cy="34" r="12" fill="#120B24" opacity=".9"/><path d="M40 52l6 10h-12z" fill="#120B24"/>
      <rect x="14" y="14" width="8" height="8" transform="rotate(45 18 18)" fill="#120B24"/><rect x="58" y="14" width="8" height="8" transform="rotate(45 62 18)" fill="#120B24"/>
      <circle cx="18" cy="60" r="4" fill="#120B24"/><circle cx="62" cy="60" r="4" fill="#120B24"/></svg>`;
  }
  cont.innerHTML=h;
}

const waNum = t => t.replace(/\D/g,'');
const ventasLink = msg => ENQ.waVentas ? `https://wa.me/${ENQ.waVentas}?text=${encodeURIComponent(msg)}` : `https://wa.me/?text=${encodeURIComponent(msg)}`;

/* ---------- favoritos ---------- */
const FAV_KEY='enq_lista';
function favs(){try{return JSON.parse(localStorage.getItem(FAV_KEY))||[]}catch(e){return []}}
function setFavs(v){try{localStorage.setItem(FAV_KEY,JSON.stringify(v))}catch(e){}}
function pintaLista(){
  const el=document.querySelector('.milista'); if(!el) return;
  const n=favs().length; el.querySelector('b').textContent=n; el.classList.toggle('ver',n>0);
}

/* ---------- HOME ---------- */
function iniciaHome(){
  const datos = window.SALONES||[];
  const grid = document.getElementById('grid'), conteo=document.getElementById('conteo');
  const q = document.getElementById('q'), zonaSel=document.getElementById('zona');
  let evento='Todos', soloFav=false;

  [...new Set(datos.map(s=>s.zona))].sort().forEach(z=>zonaSel.insertAdjacentHTML('beforeend',`<option>${z}</option>`));

  function render(){
    const txt=q.value.trim().toLowerCase(), z=zonaSel.value, f=favs();
    const lista=datos.filter(s=>(evento==='Todos'||s.eventos.includes(evento))&&(z==='Todas'||s.zona===z)&&(!soloFav||f.includes(s.slug))&&(!txt||(s.nombre+' '+s.zona+' '+s.tipo).toLowerCase().includes(txt)));
    conteo.textContent = `${lista.length} ${lista.length===1?'lugar':'lugares'}`;
    grid.innerHTML = lista.length ? lista.map(s=>`
      <a class="card" href="/${s.slug}/">
        <div class="portada">${portada(s.slug,s.nombre)}<span class="tipo">${s.tipo}</span></div>
        <button class="fav ${f.includes(s.slug)?'on':''}" data-slug="${s.slug}" aria-label="Guardar en mi lista">♥</button>
        <div class="info"><h3>${s.nombre}</h3><div class="zona">📍 ${s.zona}</div>
        <div class="etiquetas">${s.eventos.map(e=>`<span>${e}</span>`).join('')}</div></div>
      </a>`).join('') : `<div class="vacio">No encontramos lugares con esos filtros. Prueba con otra zona o tipo de evento.</div>`;
  }
  document.querySelectorAll('.chip[data-ev]').forEach(ch=>ch.addEventListener('click',()=>{
    document.querySelectorAll('.chip[data-ev]').forEach(c=>c.classList.remove('on')); ch.classList.add('on'); evento=ch.dataset.ev; render();
  }));
  q.addEventListener('input',render); zonaSel.addEventListener('change',render);
  document.getElementById('buscar').addEventListener('click',e=>{e.preventDefault();document.getElementById('salones').scrollIntoView();render()});
  grid.addEventListener('click',e=>{
    const b=e.target.closest('.fav'); if(!b) return; e.preventDefault();
    let f=favs(); f=f.includes(b.dataset.slug)?f.filter(x=>x!==b.dataset.slug):[...f,b.dataset.slug]; setFavs(f); b.classList.toggle('on'); pintaLista(); if(soloFav) render();
  });
  document.querySelector('.milista').addEventListener('click',()=>{soloFav=!soloFav;document.querySelector('.milista span').textContent=soloFav?'Ver todos':'Mi lista';document.getElementById('salones').scrollIntoView();render()});
  render(); pintaLista();

  // palabra que gira
  const palabras=['boda','XV años','fiesta infantil','bautizo','graduación','posada'];
  const g=document.querySelector('.gira'); let i=0;
  setInterval(()=>{i=(i+1)%palabras.length; g.innerHTML=`<span>${palabras[i]}</span>`},2200);

  document.querySelectorAll('[data-ventas]').forEach(a=>a.href=ventasLink('Hola, tengo un salón de eventos y quiero activar mi perfil en EnQentra.'));
}

/* ---------- PERFIL ---------- */
function iniciaPerfil(){
  const s = window.SALON;
  document.querySelector('.p-hero .fondo').innerHTML = portada(s.slug, s.nombre);
  document.querySelectorAll('.galeria div').forEach((d,i)=>d.insertAdjacentHTML('afterbegin',portada(s.slug,s.nombre,i+1)));
  document.querySelectorAll('.portada-mini').forEach(el=>el.innerHTML=portada(el.dataset.seed,el.dataset.nombre));

  const meses=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
  const dias=['domingo','lunes','martes','miércoles','jueves','viernes','sábado'];
  const hoy=new Date(); hoy.setHours(0,0,0,0);
  let vista=new Date(hoy.getFullYear(),hoy.getMonth(),1), sel=null;
  const cal=document.getElementById('cal'), titulo=document.getElementById('mes'), prev=document.getElementById('prev'), next=document.getElementById('next');
  const tipo=document.getElementById('tipo'), inv=document.getElementById('inv'), btn=document.getElementById('pedir');

  function pinta(){
    titulo.textContent=`${meses[vista.getMonth()]} ${vista.getFullYear()}`;
    prev.disabled = vista<=new Date(hoy.getFullYear(),hoy.getMonth(),1);
    let h=['D','L','M','M','J','V','S'].map(d=>`<div class="dow">${d}</div>`).join('');
    const ini=vista.getDay(), tot=new Date(vista.getFullYear(),vista.getMonth()+1,0).getDate();
    for(let i=0;i<ini;i++) h+='<div></div>';
    for(let d=1;d<=tot;d++){
      const f=new Date(vista.getFullYear(),vista.getMonth(),d), dow=f.getDay();
      const cls=[(dow===5||dow===6||dow===0)?'finde':'', sel&&+sel===+f?'sel':''].join(' ');
      h+=`<button type="button" class="${cls}" data-t="${+f}" ${f<hoy?'disabled':''}>${d}</button>`;
    }
    cal.innerHTML=h; actualiza();
  }
  cal.addEventListener('click',e=>{const b=e.target.closest('button[data-t]'); if(!b||b.disabled) return; sel=new Date(+b.dataset.t); pinta();});
  prev.onclick=()=>{vista.setMonth(vista.getMonth()-1);pinta()}; next.onclick=()=>{vista.setMonth(vista.getMonth()+1);pinta()};
  [tipo,inv].forEach(el=>el.addEventListener('input',actualiza));

  function actualiza(){
    const fecha = sel ? `el ${dias[sel.getDay()]} ${sel.getDate()} de ${meses[sel.getMonth()]} de ${sel.getFullYear()}` : 'una fecha que estoy planeando';
    const msg = `Hola, encontré ${s.nombre} en EnQentra (enqentramx.com). ¿Tienen disponible ${fecha} para ${tipo.value.toLowerCase()}${inv.value?` de aproximadamente ${inv.value} invitados`:''}? Me gustaría saber precios y paquetes. Gracias.`;
    btn.href = `https://wa.me/${waNum(s.tel)}?text=${encodeURIComponent(msg)}`;
    btn.querySelector('span').textContent = sel ? `Preguntar por el ${sel.getDate()} de ${meses[sel.getMonth()]}` : 'Preguntar disponibilidad';
  }
  pinta();

  document.querySelectorAll('[data-ventas]').forEach(a=>a.href=ventasLink(`Hola, soy de ${s.nombre} y quiero activar nuestro perfil en EnQentra (enqentramx.com/${s.slug}/).`));
  const f=document.querySelector('.fav-perfil');
  if(f){const pinta2=()=>{f.classList.toggle('on',favs().includes(s.slug));f.textContent=favs().includes(s.slug)?'♥ En mi lista':'♡ Guardar'};pinta2();
    f.onclick=()=>{let v=favs();v=v.includes(s.slug)?v.filter(x=>x!==s.slug):[...v,s.slug];setFavs(v);pinta2()};}
}

document.addEventListener('DOMContentLoaded',()=>{
  const p=document.querySelector('.picado'); if(p) picado(p, window.innerWidth<600?6:11);
  if(document.body.dataset.pagina==='home') iniciaHome();
  if(document.body.dataset.pagina==='perfil') iniciaPerfil();
});
