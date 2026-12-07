/* EnQentra — lógica del sitio */
const WA_VENTAS = window.ENQ_WA || '529511836468';
const PALETAS = [
  ['#B5532C','#5E2A18','#E8A23B'], ['#3F5B4A','#1E2A22','#E9DCC6'], ['#8C3B22','#2A1A14','#D9A066'],
  ['#6B4A3A','#231A16','#C9B79C'], ['#A8643A','#3A2318','#F1E4CF'], ['#4E6B57','#2B3A30','#E8A23B']
];
const icon = (n, c='ic') => `<svg class="${c}" aria-hidden="true"><use href="#i-${n}"/></svg>`;
const EV_ICON = {'Todos':'todos','Posadas':'posadas','Bodas':'bodas','XV años':'xv','Infantiles':'infantiles','Bautizos':'bautizos','Cumpleaños':'cumpleanos','Graduaciones':'graduaciones','Empresariales':'empresariales','Aniversarios':'corazon','Primera Comunión':'bautizos'};

function hash(s){let h=2166136261;for(const c of s){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return h>>>0}
function rnd(seed){let t=seed;return()=>{t+=0x6D2B79F5;let r=Math.imul(t^t>>>15,1|t);r^=r+Math.imul(r^r>>>7,61|r);return((r^r>>>14)>>>0)/4294967296}}

/* Portada generativa única por salón */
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

/* Navidad: esferas, estrellas de piñata y nochebuenas colgando */
function esfera(c1,c2,id){return `<svg viewBox="0 0 60 80"><defs><radialGradient id="${id}" cx=".35" cy=".35" r=".75"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".25" stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></radialGradient></defs>
  <rect x="24" y="8" width="12" height="10" rx="2" fill="#FFD36B"/><circle cx="30" cy="8" r="4" fill="none" stroke="#FFD36B" stroke-width="2"/>
  <circle cx="30" cy="46" r="27" fill="url(#${id})"/><path d="M5 42c16 7 34 7 50 0" stroke="#fff" stroke-opacity=".55" stroke-width="3" fill="none"/><path d="M8 54c14 6 30 6 44 0" stroke="#FFD36B" stroke-opacity=".8" stroke-width="2" fill="none" stroke-dasharray="2 5"/></svg>`}
function estrellaPinata(c1,c2){let p='';const R=34,r=14,cx=40,cy=38,n=7;for(let i=0;i<n*2;i++){const a=-Math.PI/2+i*Math.PI/n,d=i%2?r:R;p+=(i?'L':'M')+(cx+d*Math.cos(a)).toFixed(1)+' '+(cy+d*Math.sin(a)).toFixed(1)}
  const tir=[...Array(7)].map((_,i)=>{const a=-Math.PI/2+i*2*Math.PI/7,x=cx+R*Math.cos(a),y=cy+R*Math.sin(a);return y>30?`<path d="M${x} ${y} q3 9 -1 16" stroke="${i%2?c2:'#FFD36B'}" stroke-width="2.5" fill="none" stroke-linecap="round"/>`:''}).join('');
  return `<svg viewBox="0 0 80 100">${tir}<path d="${p}Z" fill="${c1}" stroke="#FFD36B" stroke-width="2"/><circle cx="40" cy="38" r="11" fill="${c2}"/><circle cx="40" cy="38" r="5" fill="#FFD36B"/></svg>`}
function nochebuena(){let h='';for(let i=0;i<6;i++)h+=`<path d="M50 50 C40 30 46 12 50 4 C54 12 60 30 50 50Z" fill="#E3123B" transform="rotate(${i*60} 50 50)"/>`;
  for(let i=0;i<6;i++)h+=`<path d="M50 50 C44 38 47 28 50 22 C53 28 56 38 50 50Z" fill="#FF3B5C" transform="rotate(${i*60+30} 50 50)"/>`;
  return `<svg viewBox="0 0 100 100"><g transform="rotate(15 50 50)">${[0,1,2,3].map(i=>`<path d="M50 50 C30 44 18 52 8 60 C22 64 36 60 50 50Z" fill="#1F7A4D" transform="rotate(${i*90+45} 50 50)"/>`).join('')}${h}</g>${[0,1,2,3,4].map(i=>`<circle cx="${46+Math.cos(i*1.25)*4}" cy="${50+Math.sin(i*1.25)*4}" r="2.2" fill="#FFD36B"/>`).join('')}</svg>`}
function navidad(cont){
  const cols=[['#FF2E7E','#9B0F48'],['#FFB21A','#C46A00'],['#14C4A2','#0A6E5B'],['#7B3BF5','#3B138F'],['#2F6BFF','#14328F'],['#E3123B','#7A0A20']];
  const n = window.innerWidth<600?5:9; let h='';
  for(let i=0;i<n;i++){
    const largo=30+((i*53)%90), x=(i+.5)/n*100, [c1,c2]=cols[i%cols.length], tam=i%3===1?86:62;
    const pieza = i%3===1 ? estrellaPinata(c1,c2) : esfera(c1,c2,'es'+i+Math.floor(Math.random()*1e4));
    h+=`<div class="colgante" style="left:${x}%;--l:${largo}px;--t:${tam}px;animation-delay:${-(i*0.7)}s"><i></i>${pieza}</div>`;
  }
  h+=`<div class="flor f1">${nochebuena()}</div><div class="flor f2">${nochebuena()}</div>`;
  cont.innerHTML=h;
}
function luces(cont){let h='';const cols=['#FFB21A','#FF2E7E','#14C4A2','#fff','#7B3BF5'];for(let i=0;i<40;i++)h+=`<span style="left:${(i+.5)*2.5}%;top:${6+Math.sin(i*.55)*6}px;background:${cols[i%5]};animation-delay:${(i%7)*.3}s"></span>`;cont.innerHTML=h}

const waNum = t => t.replace(/\D/g,'');
const ventasLink = msg => `https://wa.me/${WA_VENTAS}?text=${encodeURIComponent(msg)}`;

/* favoritos */
const FAV_KEY='enq_lista';
function favs(){try{return JSON.parse(localStorage.getItem(FAV_KEY))||[]}catch(e){return []}}
function setFavs(v){try{localStorage.setItem(FAV_KEY,JSON.stringify(v))}catch(e){}}
function pintaLista(){const el=document.querySelector('.milista'); if(!el) return; const n=favs().length; el.querySelector('b').textContent=n; el.classList.toggle('ver',n>0);}

/* ---------- HOME ---------- */
function iniciaHome(){
  const datos = (window.SALONES||[]);
  const grid=document.getElementById('grid'), lista=document.getElementById('lista'), mas=document.getElementById('mas'), conteo=document.getElementById('conteo');
  const q=document.getElementById('q'), zonaSel=document.getElementById('zona');
  let capV='0', soloFav=false, rap='';
  [...new Set(datos.map(s=>s.zona))].sort().forEach(z=>zonaSel.insertAdjacentHTML('beforeend',`<option>${z}</option>`));
  const capOk=(c,v)=>{v=+v; if(!v) return true; if(!c) return false; return v===50?c<=50:v===100?c>50&&c<=100:v===150?c>100&&c<=150:c>150;};
  const money=n=>'$'+n.toLocaleString('es-MX');
  const rapOk=s=>!rap||(rap==='alb'?s.alb:rap==='jardin'?/jard|quinta|finca/i.test(s.tipo+' '+s.nombre):rap==='c100'?s.cap&&s.cap<=100:rap==='c150'?s.cap>150:rap==='precio'?!!s.desde:true);
  document.querySelectorAll('.rap').forEach(b=>b.addEventListener('click',()=>{rap=rap===b.dataset.rap?'':b.dataset.rap; document.querySelectorAll('.rap').forEach(x=>x.classList.toggle('on',x.dataset.rap===rap)); render(); document.getElementById('salones').scrollIntoView({behavior:'smooth'});}));
  const bf=document.querySelector('.busca-fija'), b3=document.querySelector('.b3');
  if(bf&&b3&&'IntersectionObserver' in window){new IntersectionObserver(([en])=>{bf.hidden=en.isIntersecting}).observe(b3); bf.querySelector('button').onclick=()=>{scrollTo({top:0,behavior:'smooth'});setTimeout(()=>q.focus(),400)};}
  const filas=document.getElementById('filas');
  const mini=(s,i=0)=>`<a class="card mini" href="/${s.slug}/" style="animation-delay:${Math.min(i,8)*60}ms"><div class="portada"><img class="foto" src="${s.foto}" alt="${s.nombre}" loading="lazy">${s.logo?`<img class="logo-mini" src="${s.logo}" alt="">`:''}${s.desde?`<span class="precio-b">Desde ${money(s.desde)}</span>`:''}</div>
      <button class="fav" data-slug="${s.slug}" aria-label="Guardar en mi lista">${icon('corazon')}</button>
      <div class="info"><h3>${s.nombre}</h3><div class="zona">${s.zona}</div><div class="linea">${icon('usuarios','ic mini')}${s.cap?'Hasta '+s.cap+' personas':'Capacidad: pregunta'}</div></div></a>`;
  function hazFilas(){
    const act=datos.filter(s=>s.activo&&s.foto), zn=(s,k)=>s.zona.toLowerCase().includes(k);
    const rec=[...act].sort((a,b)=>(b.alta||'').localeCompare(a.alta||'')).slice(0,12);
    const def=[['Recién agregados',rec],['Con alberca',act.filter(s=>s.alb)],['Para menos de 100 personas',act.filter(s=>s.cap&&s.cap<=100)],
      ['Con precio publicado',act.filter(s=>s.desde).sort((a,b)=>a.desde-b.desde)],['En Xoxocotlán',act.filter(s=>zn(s,'xoxo'))],['En Etla',act.filter(s=>zn(s,'etla'))],
      ['En Atzompa',act.filter(s=>zn(s,'atzompa')||zn(s,'azompa'))],['En Juchitán y el Istmo',act.filter(s=>['juchit','espinal','ixtepec','tehuantepec','salina','unión hidalgo','ixtaltepec'].some(k=>zn(s,k)))],['En Tuxtepec',act.filter(s=>zn(s,'tuxtepec'))],['En la Costa',act.filter(s=>['puerto escondido','huatulco','pochutla','pinotepa','río grande'].some(k=>zn(s,k)))],['En la Mixteca',act.filter(s=>['huajuapan','tlaxiaco','nochixtl','juxtlahuaca'].some(k=>zn(s,k)))],['Para más de 150 personas',act.filter(s=>s.cap>150)],['Todos los salones',act]];
    return def.filter(([,l])=>l.length>=3).map(([t,l])=>`<section class="fila-s"><h3>${t}<span>${l.length}</span></h3><div class="fs-track">${l.map(mini).join('')}</div></section>`).join('');
  }
  function render(){
    const txt=q.value.trim().toLowerCase(), z=zonaSel.value, cv=capV, f=favs();
    const ok=datos.filter(s=>(z==='Todas'||s.zona===z)&&capOk(s.cap,cv)&&(!soloFav||f.includes(s.slug))&&rapOk(s)&&(!txt||(s.nombre+' '+s.zona+' '+s.tipo).toLowerCase().includes(txt)));
    const top=ok.filter(s=>s.activo&&s.foto), base=ok.filter(s=>!(s.activo&&s.foto));
    const libre=cv==='0'&&z==='Todas'&&!txt&&!soloFav&&!rap;
    filas.hidden=!libre; grid.hidden=libre; conteo.hidden=libre;
    if(libre){filas.innerHTML=hazFilas(); filas.querySelectorAll('.fav').forEach(b=>b.classList.toggle('on',f.includes(b.dataset.slug)));}
    conteo.textContent=`${ok.length} ${ok.length===1?'lugar':'lugares'}`;
    grid.innerHTML = top.length ? top.map(mini).join('') : (base.length?'':`<div class="vacio">${icon('buscar')}<p>No encontramos lugares con esos filtros.<br>Prueba con otra zona o capacidad.</p></div>`);
    mas.style.display = base.length ? '' : 'none';
    lista.innerHTML = base.map(s=>`<a class="fila" href="/${s.slug}/"><div><b>${s.nombre}</b><span>${s.tipo} · ${s.zona}</span></div><span class="ver">Ver ${icon('flecha','ic mini')}</span></a>`).join('');
  }
  document.querySelectorAll('.chip[data-cap]').forEach(ch=>ch.addEventListener('click',()=>{document.querySelectorAll('.chip[data-cap]').forEach(c=>c.classList.toggle('on',c===ch)); capV=ch.dataset.cap; render(); ch.scrollIntoView({behavior:'smooth',inline:'center',block:'nearest'});}));
  [q,zonaSel].forEach(el=>el.addEventListener(el===q?'input':'change',render));
  document.getElementById('buscar').addEventListener('click',e=>{e.preventDefault();document.getElementById('salones').scrollIntoView();render()});
  [grid,filas].forEach(el=>el.addEventListener('click',e=>{
    const b=e.target.closest('.fav'); if(!b) return; e.preventDefault();
    let f=favs(); f=f.includes(b.dataset.slug)?f.filter(x=>x!==b.dataset.slug):[...f,b.dataset.slug]; setFavs(f); b.classList.toggle('on'); pintaLista(); if(soloFav) render();
  }));
  document.querySelector('.milista').addEventListener('click',()=>{soloFav=!soloFav;document.querySelector('.milista span').textContent=soloFav?'Ver todos':'Mi lista';document.getElementById('salones').scrollIntoView();render()});
  render(); pintaLista();

  // carrusel de fotos reales
  const sl=[...document.querySelectorAll('.slide')], dots=[...document.querySelectorAll('.dots i')], cap=document.querySelector('.slide-cap');
  let k=0; const pon=n=>{sl[k].classList.remove('on');dots[k]&&dots[k].classList.remove('on');k=n;sl[k].classList.add('on');dots[k]&&dots[k].classList.add('on');
    cap.href=sl[k].dataset.u; cap.querySelector('.sc-n').textContent=sl[k].dataset.n; cap.querySelector('.sc-z').textContent=sl[k].dataset.z;};
  if(sl.length){pon(0); if(sl.length>1) setInterval(()=>pon((k+1)%sl.length),6000); dots.forEach((d,i)=>d.addEventListener('click',()=>pon(i)));}

  const palabras=['posada','boda','XV años','fiesta infantil','bautizo','graduación'];
  const g=document.querySelector('.gira'); let i=0;
  setInterval(()=>{i=(i+1)%palabras.length; g.innerHTML=`<span>${palabras[i]}</span>`},2800);
  document.querySelectorAll('[data-ventas]').forEach(a=>a.href=ventasLink('Hola, tengo un salón de eventos y quiero activar mi perfil en EnQentra.'));
}

/* ---------- PERFIL ---------- */
function iniciaPerfil(){
  const s = window.SALON;
  const fondo=document.querySelector('.p-hero .fondo'); if(fondo&&!fondo.querySelector('img')) fondo.innerHTML = portada(s.slug, s.nombre);
  document.querySelectorAll('.galeria.bloqueada > div:not(.candado)').forEach((d,i)=>d.innerHTML=portada(s.slug,s.nombre,i+1));
  document.querySelectorAll('.portada-mini').forEach(el=>el.insertAdjacentHTML('afterbegin',portada(el.dataset.seed,el.dataset.nombre)));

  const meses=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
  const dias=['domingo','lunes','martes','miércoles','jueves','viernes','sábado'];
  const ocupadas=new Set(s.ocupadas||[]);
  const iso=f=>`${f.getFullYear()}-${String(f.getMonth()+1).padStart(2,'0')}-${String(f.getDate()).padStart(2,'0')}`;
  const hoy=new Date(); hoy.setHours(0,0,0,0);
  let vista=new Date(hoy.getFullYear(),hoy.getMonth(),1), sel=null;
  if(new Date(hoy.getFullYear(),hoy.getMonth()+1,0).getDate()-hoy.getDate()<5) vista.setMonth(vista.getMonth()+1);
  const cal=document.getElementById('cal'), titulo=document.getElementById('mes'), prev=document.getElementById('prev'), next=document.getElementById('next');
  const tipo=document.getElementById('tipo'), inv=document.getElementById('inv'), btn=document.getElementById('pedir');

  function pinta(){
    titulo.textContent=`${meses[vista.getMonth()]} ${vista.getFullYear()}`;
    prev.disabled = vista<=new Date(hoy.getFullYear(),hoy.getMonth(),1);
    let h=['D','L','M','M','J','V','S'].map(d=>`<div class="dow">${d}</div>`).join('');
    const ini=vista.getDay(), tot=new Date(vista.getFullYear(),vista.getMonth()+1,0).getDate();
    for(let i=0;i<ini;i++) h+='<div></div>';
    for(let d=1;d<=tot;d++){
      const f=new Date(vista.getFullYear(),vista.getMonth(),d), dow=f.getDay(), ocu=ocupadas.has(iso(f));
      const cls=[(dow===5||dow===6||dow===0)?'finde':'', sel&&+sel===+f?'sel':'', ocu?'ocu':''].join(' ');
      h+=`<button type="button" class="${cls}" data-t="${+f}" ${f<hoy||ocu?'disabled':''} ${ocu?'title="Ocupado"':''}>${d}</button>`;
    }
    cal.innerHTML=h; actualiza();
  }
  cal.addEventListener('click',e=>{const b=e.target.closest('button[data-t]'); if(!b||b.disabled) return; sel=new Date(+b.dataset.t); pinta();});
  prev.onclick=()=>{vista.setMonth(vista.getMonth()-1);pinta()}; next.onclick=()=>{vista.setMonth(vista.getMonth()+1);pinta()};
  [tipo,inv].forEach(el=>el.addEventListener('input',actualiza));
  function actualiza(){
    const fecha = sel ? `el ${dias[sel.getDay()]} ${sel.getDate()} de ${meses[sel.getMonth()]} de ${sel.getFullYear()}` : 'una fecha que estoy planeando';
    const msg = `Hola, encontré ${s.nombre} en EnQentra (enqentramx.com). ¿Tienen disponible ${fecha} para ${tipo.value.toLowerCase().replace('xv años','XV años')}${inv.value?` de aproximadamente ${inv.value} invitados`:''}? Me gustaría saber precios y paquetes. Gracias.`;
    btn.href = `https://wa.me/${waNum(s.tel)}?text=${encodeURIComponent(msg)}`; document.querySelectorAll('.wa-flot,.barra-wa a').forEach(x=>x.href=btn.href);
    btn.querySelector('span').textContent = sel ? `Preguntar por el ${sel.getDate()} de ${meses[sel.getMonth()]}` : 'Preguntar disponibilidad';
  }
  document.querySelector('.p-hero')?.insertAdjacentHTML('beforeend','<span class="bajar" aria-hidden="true"></span>');
  document.body.insertAdjacentHTML('beforeend',`<a class="wa-flot" target="_blank" rel="noopener" aria-label="Preguntar por WhatsApp">${icon('whatsapp')}</a>`);
  document.body.insertAdjacentHTML('beforeend',`<div class="barra-wa"><div><b>${s.cap?'Hasta '+s.cap+' personas':'Pregunta capacidad'}</b><span>Respuesta directa del salón</span></div><a target="_blank" rel="noopener">${icon('whatsapp')}Cotizar</a></div>`);
  document.querySelectorAll('.wa-flot,.barra-wa a').forEach(x=>x.href=btn.href);
  const fl=document.querySelector('.wa-flot'), ped=document.getElementById('pedir');
  const chk=()=>{const r=ped.getBoundingClientRect(); fl.classList.toggle('ver', window.scrollY>300 && (r.bottom<0||r.top>innerHeight));};
  addEventListener('scroll',chk,{passive:true}); chk();
  if('IntersectionObserver' in window){
    const els=document.querySelectorAll('.p-cuerpo .bloque, .dueno-banner, .galeria.foto a, .evento, .parecidos .card');
    els.forEach(el=>el.classList.add('rv'));
    const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){const d=[...en.target.parentNode.children].indexOf(en.target);en.target.style.transitionDelay=Math.min(d,5)*70+'ms';en.target.classList.add('in');io.unobserve(en.target);}}),{threshold:.12});
    els.forEach(el=>io.observe(el));
  }
  pinta();

  document.querySelectorAll('[data-ventas]').forEach(a=>a.href=ventasLink(s.slug==='demo'?'Hola, vi el perfil de ejemplo de EnQentra y quiero uno así para mi salón.':`Hola, soy de ${s.nombre} y quiero activar nuestro perfil en EnQentra (enqentramx.com/${s.slug}/).`));
  const f=document.querySelector('.fav-perfil'), f2=document.querySelector('.fav-perfil2');
  const p2=()=>{const on=favs().includes(s.slug); if(f){f.classList.toggle('on',on);f.innerHTML=icon('corazon')+(on?'Guardado':'Guardar')} if(f2) f2.classList.toggle('on',on);}; p2();
  [f,f2].forEach(b=>b&&(b.onclick=()=>{let v=favs();v=v.includes(s.slug)?v.filter(x=>x!==s.slug):[...v,s.slug];setFavs(v);p2()}));
  // galería deslizable
  const pg=document.getElementById('pg');
  if(pg){const n=document.getElementById('pg-n'); pg.addEventListener('scroll',()=>{n.textContent=Math.round(pg.scrollLeft/pg.clientWidth)+1},{passive:true});
    document.querySelector('.pg-todas').onclick=()=>pg.querySelector('a').click();}
  const sh=document.getElementById('compartir');
  if(sh) sh.onclick=async()=>{const url=location.origin+location.pathname, t=`${s.nombre} en EnQentra`;
    if(navigator.share){try{await navigator.share({title:t,text:t,url})}catch(e){}} else open('https://wa.me/?text='+encodeURIComponent(t+': '+url),'_blank');};
  // leer más
  const st=document.getElementById('sobre-txt'), lm=document.querySelector('.leer');
  if(st&&lm){const chk=()=>{lm.hidden=st.scrollHeight<=st.clientHeight+4&&st.classList.contains('corto')}; chk();
    lm.onclick=()=>{st.classList.toggle('corto'); lm.textContent=st.classList.contains('corto')?'Leer más':'Leer menos';}; window.__leerChk=chk;}
}

/* Visor de fotos flotante */
function visor(){
  const fotos=[...document.querySelectorAll('[data-lb]')]; if(!fotos.length) return;
  const urls=fotos.map(a=>a.getAttribute('href'));
  const el=document.createElement('div'); el.className='visor'; el.setAttribute('role','dialog'); el.setAttribute('aria-modal','true');
  el.innerHTML=`<button class="v-cerrar" aria-label="Cerrar">✕</button><button class="v-prev" aria-label="Anterior">‹</button>
    <figure><img alt=""><figcaption></figcaption></figure><button class="v-next" aria-label="Siguiente">›</button>`;
  document.body.appendChild(el);
  const img=el.querySelector('img'), cap=el.querySelector('figcaption'); let i=0, x0=null;
  const muestra=n=>{i=(n+urls.length)%urls.length; img.classList.remove('ok'); img.src=urls[i]; cap.textContent=`${i+1} / ${urls.length}`;};
  img.onload=()=>img.classList.add('ok');
  const abre=n=>{muestra(n); el.classList.add('ver'); document.documentElement.style.overflow='hidden';};
  const cierra=()=>{el.classList.remove('ver'); document.documentElement.style.overflow='';};
  fotos.forEach((a,n)=>a.addEventListener('click',ev=>{ev.preventDefault(); abre(n);}));
  el.querySelector('.v-cerrar').onclick=cierra;
  el.querySelector('.v-prev').onclick=ev=>{ev.stopPropagation(); muestra(i-1)};
  el.querySelector('.v-next').onclick=ev=>{ev.stopPropagation(); muestra(i+1)};
  el.addEventListener('click',ev=>{if(ev.target===el||ev.target.tagName==='FIGURE') cierra();});
  document.addEventListener('keydown',ev=>{if(!el.classList.contains('ver')) return; if(ev.key==='Escape') cierra(); if(ev.key==='ArrowLeft') muestra(i-1); if(ev.key==='ArrowRight') muestra(i+1);});
  el.addEventListener('touchstart',ev=>{x0=ev.touches[0].clientX},{passive:true});
  el.addEventListener('touchend',ev=>{if(x0===null) return; const dx=ev.changedTouches[0].clientX-x0; if(Math.abs(dx)>50) muestra(i+(dx<0?1:-1)); x0=null;});
  if(urls.length<2) el.classList.add('una');
}

const EVI={'Bodas':'bodas','XV años':'xv','Infantiles':'infantiles','Bautizos':'bautizos','Cumpleaños':'cumpleanos','Graduaciones':'graduaciones','Empresariales':'empresariales','Posadas':'posadas'};
const esc=t=>String(t??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const conTiempo=(pr,ms)=>Promise.race([pr,new Promise(r=>setTimeout(()=>r(null),ms))]);
async function aplicaPanel(){
  const s=window.SALON; if(!s) return;
  const d=await conTiempo(fetch('/api/s/'+s.slug).then(r=>r.ok?r.json():null).catch(()=>null),2500); if(!d) return;
  s.ocupadas=d.ocupadas||s.ocupadas; if(d.cap) s.cap=d.cap;
  const g=document.getElementById('pg');
  if(g&&d.fotos&&d.fotos.length){g.className='pg-track n'+Math.min(d.fotos.length,5); g.innerHTML=d.fotos.map((u,i)=>`<a href="${esc(u)}" data-lb><img src="${esc(u)}" alt="${esc(s.nombre)}, foto ${i+1}"${i?' loading="lazy"':''}></a>`).join('');
    ['pg-t','pg-t2'].forEach(id=>{const x=document.getElementById(id); if(x) x.textContent=d.fotos.length;});}
  const st=document.getElementById('sobre-txt'); if(st&&d.descripcion) st.textContent=d.descripcion;
  const br=document.getElementById('b-recientes');
  if(br&&d.recientes){br.hidden=!d.recientes.length; br.querySelector('.eventos').innerHTML=d.recientes.map(r=>`<article class="evento"><img src="${esc(r.foto)}" alt="${esc(r.tipo)}" loading="lazy"><div><span class="ev-tipo">${icon(EVI[r.tipo]||'todos','ic mini')}${esc(r.tipo)}</span><b>${esc(r.texto)}</b><small>${esc(r.fecha)}</small></div></article>`).join('');}
}
async function aplicaServicio(){
  const slug=location.pathname.split('/')[2]; if(!slug) return;
  const d=await conTiempo(fetch('/api/s/'+slug).then(r=>r.ok?r.json():null).catch(()=>null),2500); if(!d) return;
  const g=document.getElementById('pg');
  if(g&&d.fotos&&d.fotos.length){g.className='pg-track n'+Math.min(d.fotos.length,5); g.innerHTML=d.fotos.map((u,i)=>`<a href="${esc(u)}" data-lb><img src="${esc(u)}" alt="foto ${i+1}"${i?' loading="lazy"':''}></a>`).join(''); const t=document.getElementById('pg-t'); if(t) t.textContent=d.fotos.length;}
  const st=document.getElementById('sobre-txt'); if(st&&d.descripcion) st.textContent=d.descripcion;
  const ul=document.getElementById('sv-items'); if(ul&&d.items&&d.items.length) ul.innerHTML=d.items.map(x=>`<li>${icon('chispa')}<span>${esc(x)}</span></li>`).join('');
  if(d.cotiza&&window.COTIZA) window.COTIZA=d.cotiza;
}
async function aplicaResumen(){
  const r=await conTiempo(fetch('/api/resumen').then(x=>x.ok?x.json():null).catch(()=>null),1500); if(!r||!window.SALONES) return;
  window.SALONES.forEach(s=>{const o=r[s.slug]; if(!o) return; if(o.foto) s.foto=o.foto; if(o.cap) s.cap=o.cap; if(o.desde) s.desde=o.desde;});
}
function cuenta(slug,t){try{fetch('/api/ev',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({slug,t}),keepalive:true});}catch(e){}}
function rastrea(){
  const s=window.SALON; if(!s||s.slug==='demo') return;
  const u=new URL(location.href);
  if(u.searchParams.has('d')){u.searchParams.delete('d');history.replaceState(null,'',u.pathname+(u.search||'')+u.hash);
    try{localStorage.setItem('enq-dueno-'+s.slug,'1');}catch(e){} cuenta(s.slug,'d'); return;}
  let dueno=false; try{dueno=localStorage.getItem('enq-dueno-'+s.slug)==='1';}catch(e){}
  if(dueno) return;
  try{if(!sessionStorage.getItem('enq-v-'+s.slug)){sessionStorage.setItem('enq-v-'+s.slug,'1');cuenta(s.slug,'v');}}catch(e){cuenta(s.slug,'v');}
  document.addEventListener('click',e=>{const a=e.target.closest('a[href*="wa.me"]'); if(a) cuenta(s.slug,'wa');},true);
}
function cotizador(){
  const C=window.COTIZA, P=window.PROV, el=document.getElementById('cz'); if(!C||!el) return;
  const $m=n=>'$'+Math.round(n).toLocaleString('es-MX');
  const st={inv:C.inv||60, fecha:'', base:new Set((C.base||[]).map((b,i)=>b.on?i:-1).filter(i=>i>=0)), elige:new Set(), partes:(C.partes||[]).map(()=>0), ex:(C.extras||[]).map(()=>0)};
  const esc2=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  let h=`<div class="cz-row"><label>Invitados<div class="cz-num"><button type="button" data-inv="-10">−</button><input id="cz-inv" type="number" min="10" step="10" value="${st.inv}"><button type="button" data-inv="10">+</button></div></label><label>Fecha<input id="cz-fecha" type="date"></label></div>`;
  if(C.base) h+=`<h3>${esc2(C.base_t||'Elige tu servicio')}</h3><div class="cz-ops">${C.base.map((b,i)=>`<button type="button" class="cz-op${st.base.has(i)?' on':''}" data-b="${i}"><b>${esc2(b.n)}</b><small>${b.txt||(b.pp?$m(b.pp)+' por persona':$m(b.p||0))}</small></button>`).join('')}</div>`;
  (C.partes||[]).forEach((g,gi)=>{h+=`<h3>${esc2(g.t)}</h3><div class="cz-ops">${g.op.map((o,i)=>`<button type="button" class="cz-op${i===0?' on':''}" data-g="${gi}" data-o="${i}"><b>${esc2(o.n)}</b><small>${o.pu?$m(o.pu)+(o.por>1?' c/u · 1 por '+o.por+' pers.':' c/u'):'—'}</small></button>`).join('')}</div>`;});
  if(C.elige){h+=`<h3>${esc2(C.elige.t)} <span class="cz-cnt" id="cz-cnt">0/${C.elige.max}</span></h3><div class="cz-chips">`;
    C.elige.opciones.forEach((o,i)=>{h+= o[0]==='#'?`<span class="cz-sub">${esc2(o.slice(1))}</span>`:`<button type="button" class="cz-chip" data-e="${i}">${esc2(o)}</button>`;}); h+='</div>';}
  if(C.extras&&C.extras.length){h+=`<h3>Extras</h3><div class="cz-ex">${C.extras.map((x,i)=>`<div class="cz-x" data-x="${i}"><div><b>${esc2(x.n)}</b><small>${x.txt||(x.p?$m(x.p)+(x.cant?' c/u':''):x.pp?$m(x.pp)+' por persona':'Sin costo')}</small></div>${x.cant?`<div class="cz-num sm"><button type="button" data-xm="${i}">−</button><span id="cz-x${i}">0</span><button type="button" data-xp="${i}">+</button></div>`:`<button type="button" class="cz-tg" data-xt="${i}">Agregar</button>`}</div>`).join('')}</div>`;}
  h+=`<div class="cz-tot"><div><small>Total estimado</small><b id="cz-total">$0</b><span id="cz-det"></span></div><a class="btn verde" id="cz-wa" target="_blank" rel="noopener">${icon('whatsapp')}<span>Enviar mi pedido</span></a></div><p class="cz-nota">Precio aproximado. El proveedor confirma disponibilidad y precio final por WhatsApp.</p>`;
  el.innerHTML=h;
  const inv=document.getElementById('cz-inv'), fe=document.getElementById('cz-fecha'); fe.min=new Date().toISOString().slice(0,10);
  function calc(){
    const n=Math.max(1,+inv.value||0); let t=0; const L=[];
    (C.base||[]).forEach((b,i)=>{if(!st.base.has(i))return; const c=(b.pp||0)*Math.max(n,b.min||0)+(b.p||0); t+=c; L.push(`• ${b.n}`);});
    (C.partes||[]).forEach((g,gi)=>{const o=g.op[st.partes[gi]]; if(!o.pu) return; const q=Math.ceil(n/(o.por||1)); t+=q*o.pu; L.push(`• ${q} × ${g.t.toLowerCase()}: ${o.n}`);});
    if(C.elige&&st.elige.size) L.push(`• ${C.elige.t.replace(/\s*\(.*\)/,'')}: ${[...st.elige].map(i=>C.elige.opciones[i]).join(', ')}`);
    (C.extras||[]).forEach((x,i)=>{const q=st.ex[i]; if(!q) return; t+=(x.p||0)*q+(x.pp||0)*n; L.push(`• ${x.cant?q+' × ':''}${x.n}`);});
    document.getElementById('cz-total').textContent=$m(t);
    document.getElementById('cz-det').textContent=`${n} invitados${fe.value?' · '+new Date(fe.value+'T12:00').toLocaleDateString('es-MX',{day:'numeric',month:'long'}):''}`;
    const cnt=document.getElementById('cz-cnt'); if(cnt) cnt.textContent=`${st.elige.size}/${C.elige.max}`;
    const msg=`Hola, vi ${P.nombre} en EnQentra y quiero cotizar:\n\n${fe.value?'Fecha: '+new Date(fe.value+'T12:00').toLocaleDateString('es-MX',{weekday:'long',day:'numeric',month:'long'})+'\n':''}Invitados: ${n}\n${L.join('\n')}\n\nTotal estimado en EnQentra: ${$m(t)}\n¿Tienen disponible?`;
    const url=`https://wa.me/${P.tel}?text=${encodeURIComponent(msg)}`;
    document.querySelectorAll('#cz-wa,.wa-sv').forEach(a=>a.href=url);
  }
  el.addEventListener('click',e=>{const b=e.target.closest('button'); if(!b) return; const d=b.dataset;
    if(d.inv){inv.value=Math.max(10,(+inv.value||0)+ +d.inv);}
    else if(d.b!==undefined){const i=+d.b; if(C.base_uno){st.base=new Set([i]); el.querySelectorAll('[data-b]').forEach(x=>x.classList.toggle('on',x===b));} else {st.base.has(i)?st.base.delete(i):st.base.add(i); b.classList.toggle('on');}}
    else if(d.g!==undefined){st.partes[+d.g]=+d.o; el.querySelectorAll(`[data-g="${d.g}"]`).forEach(x=>x.classList.toggle('on',x===b));}
    else if(d.e!==undefined){const i=+d.e; if(st.elige.has(i)){st.elige.delete(i);b.classList.remove('on');} else if(st.elige.size<C.elige.max){st.elige.add(i);b.classList.add('on');} else {b.animate([{transform:'translateX(-4px)'},{transform:'translateX(4px)'},{transform:'none'}],{duration:200});}}
    else if(d.xp!==undefined||d.xm!==undefined){const i=+(d.xp??d.xm); st.ex[i]=Math.max(0,st.ex[i]+(d.xp!==undefined?1:-1)); document.getElementById('cz-x'+i).textContent=st.ex[i];}
    else if(d.xt!==undefined){const i=+d.xt; st.ex[i]=st.ex[i]?0:1; b.classList.toggle('on',!!st.ex[i]); b.textContent=st.ex[i]?'Agregado ✓':'Agregar';}
    calc();});
  [inv,fe].forEach(x=>x.addEventListener('input',calc)); calc();
  document.getElementById('cz-wa').addEventListener('click',()=>{try{cuenta(location.pathname.split('/')[2],'wa')}catch(e){}});
}
function tira(){
  const b=document.body, pag=b.dataset.pagina; if(pag!=='perfil'&&pag!=='servicio') return;
  if(pag==='servicio'&&!document.querySelector('.wa-flot')){const a=document.querySelector('.wa-sv'); if(a){document.body.insertAdjacentHTML('beforeend',`<a class="wa-flot" target="_blank" rel="noopener" aria-label="Cotizar por WhatsApp">${icon('whatsapp')}</a>`);}}
  const llave='enq-tira-'+location.pathname; try{if(localStorage.getItem(llave)) return;}catch(e){}
  const t=((b.dataset.tipo||'')+' '+(b.dataset.cat||'')).toLowerCase(), tp=(b.dataset.tipo||'').toLowerCase();
  const F=pag==='perfil'?['¿Tienes un evento? Contáctanos','Aparta tu fecha antes de que se ocupe','Pregunta por tu fecha sin compromiso','Cotiza directo con el salón']
    :/banquet|taquiza|comida|cocina|buffet|catering|cazuela/.test(tp)?['El mejor sabor para tu evento','Tus invitados hablarán de la comida','Cotiza tu menú sin compromiso']
    :/snack|barra|dulce|postre|pastel/.test(t)?['Sorprende a tus invitados','Dale un toque dulce a tu fiesta','Tus invitados lo van a amar']
    :/banquet|taquiza|comida|cocina|buffet|catering|snack/.test(t)?['El mejor sabor para tu evento','Tus invitados hablarán de la comida','Cotiza tu menú sin compromiso']
    :/decora|globo|flor/.test(t)?['Hacemos realidad tu idea','Que tu fiesta luzca espectacular']
    :/mobiliario|carpa|renta/.test(t)?['Todo listo para tu evento','Mobiliario elegante para tu fiesta']
    :['¿Tienes un evento? Contáctanos','Cotiza sin compromiso'];
  const C=pag==='perfil'?['Será un gusto recibirte','Te esperamos con gusto','Celebra con nosotros','Hagamos tu evento inolvidable']
    :/banquet|taquiza|comida|cocina|buffet|catering|cazuela/.test(tp)?['Será un gusto atenderte','Cocinamos para ti','Con todo el sazón para tu fiesta']
    :/snack|barra|dulce|postre|pastel/.test(t)?['Será un gusto endulzar tu fiesta','Será un gusto atenderte','Hecho con mucho cariño']
    :/decora|globo|flor/.test(t)?['Será un gusto decorar tu fiesta','Creamos momentos para ti']
    :/mobiliario|carpa|renta/.test(t)?['Será un gusto atenderte','A tus órdenes para tu evento']
    :['Será un gusto atenderte'];
  const pick=a=>a[Math.floor(Math.random()*a.length)], frase=pick(F), cierre=pick(C);
  const nom=((window.SALON&&window.SALON.nombre)||(window.PROV&&window.PROV.nombre)||(document.querySelector('h1')||{}).textContent||'').trim();
  let hecho=false;
  function sale(){
    if(hecho||scrollY<220) return; hecho=true; removeEventListener('scroll',sale);
    try{localStorage.setItem(llave,'1');}catch(e){}
    const fl=document.querySelector('.wa-flot'); if(fl) fl.classList.add('ver');
    const ref=document.querySelector('.wa-flot,.wa-sv,.barra-wa a');
    const el=document.createElement('a'); el.className='tira'; el.target='_blank'; el.rel='noopener';
    el.href=(ref&&ref.href)||'#'; el.innerHTML=`<span>${frase}</span><b>${cierre}${nom?' · '+nom:''}</b>`;
    document.body.appendChild(el);
    requestAnimationFrame(()=>requestAnimationFrame(()=>el.classList.add('abre')));
    setTimeout(()=>{el.classList.remove('abre'); el.classList.add('cierra'); setTimeout(()=>el.remove(),700);},3100);
  }
  addEventListener('scroll',sale,{passive:true});
  if(pag==='servicio') addEventListener('scroll',()=>{const fl=document.querySelector('.wa-flot'); if(fl){const a=document.querySelector('.wa-sv'); if(a) fl.href=a.href; fl.classList.toggle('ver',scrollY>300);}},{passive:true});
}
document.addEventListener('DOMContentLoaded',async()=>{
  setTimeout(tira,0);
  document.querySelectorAll('[data-ventas-s]').forEach(a=>a.href=ventasLink('Hola, doy servicios para eventos y quiero anunciarme en EnQentra.'));
  if(document.body.dataset.pagina==='perfil') rastrea();
  if(document.body.dataset.pagina==='perfil') await aplicaPanel();
  if(document.body.dataset.pagina==='home') await aplicaResumen();
  visor();
  document.querySelectorAll('.navidad').forEach(navidad);
  document.querySelectorAll('.luces').forEach(luces);
  if(document.body.dataset.pagina==='home') iniciaHome();
  if(document.body.dataset.pagina==='perfil') iniciaPerfil();
  if(document.body.dataset.pagina==='servicio') await aplicaServicio();
  if(document.body.dataset.pagina==='servicio') cotizador();
  if(document.body.dataset.pagina==='servicio'){
    const pg=document.getElementById('pg'), n=document.getElementById('pg-n');
    if(pg){pg.addEventListener('scroll',()=>{n.textContent=Math.round(pg.scrollLeft/pg.clientWidth)+1},{passive:true}); const t=document.querySelector('.pg-todas'); if(t) t.onclick=()=>pg.querySelector('a').click();}
    const st=document.getElementById('sobre-txt'), lm=document.querySelector('.leer');
    if(st&&lm){lm.hidden=st.scrollHeight<=st.clientHeight+4; lm.onclick=()=>{st.classList.toggle('corto'); lm.textContent=st.classList.contains('corto')?'Leer más':'Leer menos';};}
  }
});
