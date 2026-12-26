/* Карта маршрутов «Классик»: фильм по дням, пауза, просмотр любого дня, профиль высоты.
   Данные — assets/data/routemap.json (собирает tools/route-map/build.py), разметка — templates/_routemap.html */
(function(){
var box=document.querySelector('[data-routemap]');if(!box||!window.fetch||!window.ResizeObserver||!window.IntersectionObserver)return;
var LG=document.documentElement.lang,LI={ru:0,en:1,ar:2}[LG]||0,DATA=null,LINKS=[].slice.call(box.querySelectorAll('[data-tour]')),FF=getComputedStyle(box).fontFamily;
var S=[{day:'День',of:function(i,n){return 'День '+i+' из '+n},tip:'Нажмите на любой день, чтобы увидеть его дорогу на карте',again:'Ещё раз',pause:'Пауза',go:'Продолжить',m:'м'},
  {day:'Day',of:function(i,n){return 'Day '+i+' of '+n},tip:'Select any day to see its road on the map',again:'Play again',pause:'Pause',go:'Continue',m:'m'},
  {day:'اليوم',of:function(i,n){return 'اليوم '+i+' من '+n},tip:'اضغط على أي يوم لترى طريقه على الخريطة',again:'مرة أخرى',pause:'إيقاف مؤقت',go:'متابعة',m:'m'}][LI];
var NS='http://www.w3.org/2000/svg',$=function(i){return document.getElementById('rm-'+i)},calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
if(box.dataset.mode==='stops')[['Остановка',function(i,n){return 'Остановка '+i+' из '+n},'Нажмите на любую остановку, чтобы увидеть дорогу до неё'],['Stop',function(i,n){return 'Stop '+i+' of '+n},'Select any stop to see the road to it'],['المحطة',function(i,n){return 'المحطة '+i+' من '+n},'اضغط على أي محطة لترى الطريق إليها']].slice(LI,LI+1).forEach(function(q){S.day=q[0];S.of=q[1];S.tip=q[2]});
var map=$('map'),svg=$('svg'),pins=$('pins');
function el(n,a,p){var e=document.createElementNS(NS,n);for(var k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e}
function show(e,v){e.style.display=v?'':'none'}
function fmt(n){return String(Math.round(n/10)*10).replace(/\B(?=(\d{3})+$)/g,'\u00a0')}

var ruler=document.createElement('canvas').getContext('2d');
function width(t,f){ruler.font=f+' '+FF;return ruler.measureText(t).width}

var T,X,Y,C,L,TL,END,marks,top0,t=0,playing=false,focus=-1,view=null,last=0,raf=0,visible=false,started=false,W=800,H=430,shownDay=-2,flip=1;

/* ---------- сборка тура: длины, шкала времени, метки ---------- */
function build(tour){
  T=tour;X=[];Y=[];C=[0];var i;
  for(i=0;i<T.pts.length;i+=2){X.push(T.pts[i]);Y.push(T.pts[i+1])}
  for(i=1;i<X.length;i++)C.push(C[i-1]+Math.hypot(X[i]-X[i-1],Y[i]-Y[i-1]));
  L=C[C.length-1];
  var d='M'+X.map(function(x,i){return x+' '+Y[i]}).join('L');['ghost','case','main','seg'].forEach(function(k){$(k).setAttribute('d',d)});
  var n=T.days.length,V=L/(n*1.15+3);TL=[];END=0;
  function add(k,dur,day,a,b){TL.push({k:k,t0:END,t1:END+=dur,day:day,a:a,b:b})}
  add('hold',.5,0,0,0);add('in',1.8,0,0,0);add('land',.8,0,0,0);
  T.days.forEach(function(D,i){var a=C[D.a],m=C[D.m],b=C[D.b];D.q0=END;
    if(i===n-1){if(b>a)add('move',Math.max(.9,(b-a)/V),i,a,b);D.q=END;add('out',2,i,b,b);return}
    if(m>a)add('move',Math.max(.7,(m-a)/V),i,a,m);
    add('see',1.25,i,m,m);D.q=END-.15;
    if(b>m)add('move',Math.max(.6,(b-m)/V),i,m,b);
  });
  marks=T.marks.map(function(m){return {n:m.n[LI],x:m.x,y:m.y,d:m.d,s:C[m.i]}});
  pins.textContent='';
  marks.forEach(function(m){
    var g=m.g=el('g',{'class':'pin'},pins);m.num=m.d.join(' · ');m.pw=m.d.length?Math.max(22,width(m.num,'700 12px')+13):9;m.ph=m.d.length?22:9;
    m.tie=el('line',{stroke:'#fff','stroke-width':1.2},g);m.o=el('circle',{r:2.6,fill:'#fff'},g);m.b=el('g',{},g);
    el('rect',{x:-m.pw/2,y:-m.ph/2,width:m.pw,height:m.ph,rx:m.ph/2,fill:m.d.length?'#d42c12':'#fff',stroke:m.d.length?'#fff':'#000','stroke-width':1.5},m.b);
    if(m.d.length)el('text',{'class':'num',y:4.3},m.b).textContent=m.num;
    m.l=el('text',{'class':'lbl'+(m.d.length?'':' via')},g);m.w=width(m.n,m.d.length?'700 14px':'600 12px')+4;m.lh=15;
    el('tspan',{},m.l).textContent=m.n;
    m.rank=m.d.length?m.d.length+1:0;
    if(m.d.length)g.addEventListener('click',function(){pick(m.d[(m.d.indexOf(focus+1)+1)%m.d.length]-1)})});
  /* профиль высоты */
  top0=Math.max(2600,Math.max.apply(null,T.h)*1.12);var p='M0 100',N=500,j=0;
  for(i=0;i<=N;i++){while(j<C.length-2&&C[j+1]<L*i/N)j++;p+='L'+i*1000/N+' '+(100-T.h[j]/top0*80).toFixed(1)}
  p+='L1000 100Z';$('pa').setAttribute('d',p);$('pd').setAttribute('d',p);
  /* тексты */
  $('cta').href=T.link.href;$('price').textContent=T.link.dataset.price;
  LINKS.forEach(function(a){if(a===T.link)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')});
  var list=$('days');list.textContent='';list.scrollTop=list.scrollLeft=0;
  T.days.forEach(function(D,i){var b=D.btn=document.createElement('button');b.type='button';b.className='day';
    b.innerHTML='<i></i><span><b></b><small></small></span>';b.querySelector('i').textContent=i+1;b.querySelector('b').textContent=D.t[LI];b.querySelector('small').textContent=D.p[LI];
    b.addEventListener('click',function(){pick(i)});list.appendChild(b)});
  $('prof').setAttribute('aria-valuemax',n);shownDay=-2;view=null;focus=-1;t=0;flip=1;
}
/* точка на линии по пройденной длине */
function at(s){var a=0,b=C.length-1;while(b-a>1){var m=(a+b)>>1;if(C[m]<=s)a=m;else b=m}var k=C[b]>C[a]?Math.min(1,(s-C[a])/(C[b]-C[a])):0;return {x:X[a]+(X[b]-X[a])*k,y:Y[a]+(Y[b]-Y[a])*k,h:T.h[a]+(T.h[b]-T.h[a])*k}}
function ease(k){return k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2}
function now(){for(var i=0;i<TL.length-1&&TL[i].t1<=t;i++);var e=TL[i],k=Math.max(0,Math.min(1,(t-e.t0)/(e.t1-e.t0)));return {e:e,k:k,s:e.a+(e.b-e.a)*ease(k)}}
/* ---------- кадр камеры ---------- */
function whole(){var r=W/H,w=Math.max(1000,537*r),h=w/r;return [(1000-w)/2,(537-h)/2,w,h]}
/* карта не приближается: в кадре всегда вся страна */
function goal(){return whole()}
/* ---------- рисование ---------- */
function arc(a,inn,k){var right=a[0]>500,o=[right?1015:-15,inn?60:30],c=[a[0]+(right?100:-100),a[1]-190],f=function(q){var r=1-q;return [r*r*o[0]+2*r*q*c[0]+q*q*a[0],r*r*o[1]+2*r*q*c[1]+q*q*a[1]]};
  return {d:'M'+o+'Q'+c+' '+a,p:f(inn?k:1-k),q:f(inn?Math.min(1,k+.01):1-k-.01)}}
function draw(dt){
  var n=now(),e=n.e,p=at(n.s),g=goal(n,p),fin=t>=END,i;
  if(!view||calm)view=g.slice();else{var a=1-Math.exp(-dt/(e.k==='move'&&focus<0?.32:.42));for(i=0;i<4;i++)view[i]+=(g[i]-view[i])*a}
  var u=view[2]/W;svg.setAttribute('viewBox',view.map(function(v){return v.toFixed(2)}).join(' '));
  $('ghost').setAttribute('stroke-width',1.5*u);
  [['case',6],['main',3.4]].forEach(function(q){var l=$(q[0]);show(l,n.s>.5);l.setAttribute('stroke-width',q[1]*u);l.setAttribute('stroke-dasharray',n.s+' '+(L+99));l.setAttribute('opacity',focus>=0?.45:1)});
  var sg=$('seg'),D=focus>=0?T.days[focus]:null;show(sg,D&&D.b>D.a);if(D&&D.b>D.a){sg.setAttribute('stroke-width',3.6*u);sg.setAttribute('stroke-dasharray','0 '+C[D.a]+' '+(C[D.b]-C[D.a])+' '+(L+99))}
  /* автобус и самолёт */
  var ground=focus<0&&(e.k==='land'||e.k==='move'||e.k==='see');show($('van'),ground);
  if(ground){$('van').setAttribute('transform','translate('+p.x+' '+p.y+') scale('+1.05*u+')');if(e.k==='move'){var f=at(Math.min(L,n.s+4)).x-p.x;if(Math.abs(f)>.7)flip=f<0?-1:1}$('vanb').setAttribute('transform','scale('+flip+' 1)')}
  var air=focus<0&&(e.k==='in'||(e.k==='out'&&!fin));show($('plane'),air);show($('fly'),air);
  if(air){var q=arc(e.k==='in'?T.a0:T.a1,e.k==='in',ease(n.k));$('fly').setAttribute('d',q.d);$('fly').setAttribute('stroke-width',1.6*u);$('fly').setAttribute('stroke-dasharray',.1*u+' '+5*u);
    var s=e.k==='in'?1:-1;s=Math.atan2(q.q[1]-q.p[1],q.q[0]-q.p[0])*57.3+90;$('plane').setAttribute('transform','translate('+q.p[0]+' '+q.p[1]+') rotate('+s+') scale('+1.9*u+')')}
  $('seaG').setAttribute('transform','translate(95 330) scale('+u+')');
  /* фото дня */
  var phd=focus>=0?focus:(e.k==='see'?e.day:-1),pd=phd>=0?T.days[phd]:null,pic=$('photo'),has=pd&&pd.ph;show(pic,!!has);
  layout(u,n,fin,has?pd:null,pic);
  /* профиль и подписи */
  if(D)p=at(C[D.m]);var k=(D?C[D.m]:n.s)/L;$('pcr').setAttribute('width',k*1000);$('pm').style.left='calc('+k*100+'% - '+k+'px)';$('pm').style.setProperty('--y',(100-p.h/top0*80)+'%');$('alt').textContent='≈ '+fmt(p.h)+' '+S.m;
  hud(focus>=0?focus:fin?-1:e.day);
  var bt=fin&&focus<0?S.again:playing?S.pause:S.go;if($('btn').textContent!==bt)$('btn').textContent=bt;
  var far=0;for(i=0;i<4;i++)far=Math.max(far,Math.abs(g[i]-view[i]));return far>.3;
}
function layout(u,n,fin,pd,pic){
  /* на телефоне метки мельче, проездные точки без подписей, фото дня — под картой */
  var sm=map.clientWidth<600,Q=sm?.86:1,W=map.clientWidth/Q,H=map.clientHeight/Q;u*=Q;if(sm){show(pic,false);pd=null}
  function sx(x){return (x-view[0])/u}function sy(y){return (y-view[1])/u}
  var on=marks.filter(function(m){m.on=fin||m.s<=n.s+.6&&n.e.t0>=T.days[0].q0;show(m.g,m.on);if(m.on){m.X=m.px=sx(m.x);m.Y=m.py=sy(m.y)}return m.on}),i,j,r,a,b;
  /* раздвигаем номера, которые накладываются */
  for(r=0;r<14;r++)for(i=0;i<on.length;i++)for(j=i+1;j<on.length;j++){a=on[i];b=on[j];var dx=b.px-a.px,dy=b.py-a.py,ox=(a.pw+b.pw)/2+3-Math.abs(dx),oy=(a.ph+b.ph)/2+3-Math.abs(dy);
    if(ox>0&&oy>0){var wa=a.rank>b.rank?.25:a.rank<b.rank?.75:.5;if(ox<oy){var h=dx<0?-ox:ox;a.px-=h*wa;b.px+=h*(1-wa)}else{h=dy<0?-oy:oy;a.py-=h*wa;b.py+=h*(1-wa)}}}
  var busy=on.map(function(m){return [m.px-m.pw/2-2,m.py-m.ph/2-2,m.px+m.pw/2+2,m.py+m.ph/2+2]});
  if(W>0){var bw=$('btn').offsetWidth/Q+20;busy.push([W-bw,0,W,60])}
  if(pd){var m0=on.filter(function(m){return m===marks[pd.at]})[0];if(!m0)show(pic,false);else{
    var z=W<600?.78:1,up=m0.py>98,qx=Math.max(40,Math.min(W-40,m0.px)),qy=m0.py+(up?-1:1)*(16+36*z);if(up&&qy-37*z<60&&qx+37*z>W-bw)qy=m0.py+16+36*z;
    pic.setAttribute('transform','translate('+(view[0]+qx*u)+' '+(view[1]+qy*u)+') scale('+u*z+')');if(pic.k!==pd.ph){pic.k=pd.ph;$('phi').setAttribute('href',box.dataset.img+pd.ph+'.webp')}busy.push([qx-37*z,qy-37*z,qx+37*z,qy+37*z])}}
  on.slice().sort(function(a,b){return b.rank-a.rank}).forEach(function(m){
    m.g.setAttribute('transform','translate('+(view[0]+m.px*u)+' '+(view[1]+m.py*u)+') scale('+u+')');
    var ex=m.X-m.px,ey=m.Y-m.py,off=Math.hypot(ex,ey)>7;show(m.tie,off);show(m.o,off);if(off){m.tie.setAttribute('x2',ex);m.tie.setAttribute('y2',ey);m.o.setAttribute('cx',ex);m.o.setAttribute('cy',ey)}
    if(sm&&!m.d.length){show(m.l,false);return}
    var w=m.w,h=m.lh,gx=m.pw/2+5,gy=m.ph/2+4,S={r:[gx,-h/2],l:[-gx-w,-h/2],b:[-w/2,gy],t:[-w/2,-gy-h],rb:[gx-4,gy-6],lb:[-gx-w+4,gy-6],rt:[gx-4,-gy-h+6],lt:[-gx-w+4,-gy-h+6]},ok=null;
    [m.side||'r','r','l','b','t','rb','lb','rt','lt'].some(function(k){var q=[m.px+S[k][0],m.py+S[k][1]];q.push(q[0]+w,q[1]+h);
      if(q[0]<3||q[1]<3||q[2]>W-3||q[3]>H-3)return false;
      for(var i=0;i<busy.length;i++){var z=busy[i];if(q[0]<z[2]&&q[2]>z[0]&&q[1]<z[3]&&q[3]>z[1])return false}
      ok=k;busy.push(q);return true});
    show(m.l,!!ok);if(!ok)return;m.side=ok;var c=ok==='b'||ok==='t',lf=ok[0]==='l',x0=c?0:lf?S[ok][0]+w:S[ok][0];
    m.l.setAttribute('text-anchor',c?'middle':lf?'end':'start');[].forEach.call(m.l.childNodes,function(ts,i){ts.setAttribute('x',x0);ts.setAttribute('y',S[ok][1]+12+i*15)})});
}
function hud(i){
  if(i===shownDay)return;shownDay=i;var D=T.days[i],n=T.days.length;
  $('hd').textContent=D?S.of(i+1,n):T.daysText;$('hn').textContent=D?D.t[LI]:T.name;var hi=$('hi');hi.hidden=!(D&&D.ph);if(D&&D.ph)hi.src=box.dataset.img+D.ph+'.webp';$('hs').textContent=D?D.p[LI]:S.tip;
  T.days.forEach(function(q,j){q.btn.classList.toggle('on',j===i);q.btn.classList.toggle('was',!D||j<i);q.btn.setAttribute('aria-pressed',j===i)});
  var pr=$('prof');pr.setAttribute('aria-valuenow',D?i+1:n);pr.setAttribute('aria-valuetext',D?S.day+' '+(i+1)+', '+D.t[LI]:T.name);
  if(D){var b=$('days'),o=calm?'auto':'smooth',q=D.btn;b.scrollTo({top:q.offsetTop-b.clientHeight/2+q.offsetHeight/2,left:q.offsetLeft-b.clientWidth/2+q.offsetWidth/2,behavior:o})}
}
/* ---------- часы и управление ---------- */
function tick(ts){raf=0;var dt=last?Math.min(.05,(ts-last)/1000):.016;last=ts;if(!visible)return;
  if(playing){t+=dt;if(t>=END){t=END;playing=false}}
  var more=draw(dt);if(playing||more)kick();else last=0}
function kick(){if(!raf&&visible)raf=requestAnimationFrame(tick)}
function pick(i){if(focus===i){resume();return}started=true;focus=i;playing=false;if(t<END)t=T.days[i].q;kick()}
function resume(){focus=-1;if(t<END)playing=!calm;kick()}
function press(){started=true;if(focus>=0){resume();return}if(t>=END){t=0;playing=true;view=calm?null:view}else playing=!playing;kick()}
function start(){started=true;if(calm)t=END;else playing=true;kick()}
$('btn').addEventListener('click',press);
function dayAt(x){var r=$('prof').getBoundingClientRect(),s=(x-r.left)/r.width*L,d=0;T.days.forEach(function(D,i){if(C[D.b]>C[D.a]&&s>=C[D.a])d=i});return d}
$('prof').addEventListener('click',function(e){var i=dayAt(e.clientX);if(i!==focus)pick(i)});
$('prof').addEventListener('keydown',function(e){var k={ArrowRight:1,ArrowUp:1,ArrowLeft:-1,ArrowDown:-1}[e.key],n=T.days.length,c=focus>=0?focus:t>=END?(k>0?-1:n):now().e.day,i=e.key==='Home'?0:e.key==='End'?n-1:k?Math.max(0,Math.min(n-1,c+k)):-1;if(i<0)return;e.preventDefault();if(i!==focus)pick(i)});
LINKS.forEach(function(a){a.addEventListener('click',function(e){if(e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;var q=DATA.tours[a.dataset.tour];if(!q)return;e.preventDefault();e.stopPropagation();if(T===q)return;playing=false;build(q);
  var tb=$('tabs');tb.scrollTo({left:a.offsetLeft-tb.clientWidth/2+a.offsetWidth/2,behavior:calm?'auto':'smooth'});start()})});
function size(){var w=map.clientWidth,h=map.clientHeight;if(!w||w===W&&h===H)return;W=w;H=h;view=null;kick()}
fetch(box.dataset.src).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){
  DATA=j;$('b1').setAttribute('d',j.border);$('b2').setAttribute('d',j.border);$('out').setAttribute('d','M0 0H1000V537H0Z '+j.border);
  LINKS.forEach(function(a){var q=j.tours[a.dataset.tour];if(q){q.link=a;var s=a.textContent.trim(),c=s.search(/[,،][^,،]*$/);q.name=s.slice(0,c);q.daysText=s.slice(c+1).trim()}});
  var k=LINKS.filter(function(a){return j.tours[a.dataset.tour]})[0];if(!k)return;
  $('btn').hidden=false;build(j.tours[k.dataset.tour]);W=map.clientWidth||W;H=map.clientHeight||H;
  new ResizeObserver(size).observe(map);
  /* заставка сайта закрывает первый экран: фильм стартует, когда страница открылась */
  var root=document.documentElement,go=function(){new IntersectionObserver(function(e){var z=e[e.length-1];visible=z.isIntersecting;map.classList.toggle('idle',!visible);last=0;if(visible){if(!started&&z.intersectionRatio>=.35)start();else kick()}},{threshold:[0,.35]}).observe(map)};
  var ready=function(){if(root.classList.contains('ready'))go();else{var mo=new MutationObserver(function(){if(root.classList.contains('ready')){mo.disconnect();go()}});mo.observe(root,{attributes:true,attributeFilter:['class']})}};
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(function(){build(T);ready()});else ready();
}).catch(function(){$('btn').hidden=true});
box.__map={seek:function(s){t=Math.min(s,END);playing=false;focus=-1;view=null;visible=true;started=true;kick()},end:function(){return END},pick:pick,days:function(){return T.days.map(function(d){return d.q})},state:function(){return {t:t,playing:playing,focus:focus,day:now().e.day}}};
})();
