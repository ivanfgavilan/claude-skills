// ===== gancho: crudo | editado lado a lado, y el crudo se agranda =====
const H=@@H@@, put=(s,v,t)=>tl.set(s,v,t);
const fondo=(n,a,b)=>{ put("#f"+n,{opacity:1},a); put("#f"+n,{opacity:0},b); };
gsap.set("#r1",{opacity:0}); gsap.set("#f1",{opacity:1}); gsap.set("#tra",{strokeDasharray:1300,strokeDashoffset:1300});
const LIN="drop-shadow(0 0 0 #fff) drop-shadow(3px 0 0 #fff) drop-shadow(-3px 0 0 #fff) drop-shadow(0 -3px 0 #fff)", BN="grayscale(1) contrast(1.75) brightness(.92)", NO="none";
gsap.set("#per",{filter:LIN}); 
F("#pin",{scale:1.03},{scale:1,duration:.5,ease:"power3.out"},0); F("#w1",{y:-8},{y:0,duration:.4},0); F("#w2",{y:12,scale:1.04},{y:0,scale:1,duration:.45},0); F("#w2",{scale:1},{scale:1.07,duration:.1,yoyo:true,repeat:1},H.video);
put("#f1",{opacity:0},H.edito); put("#per",{filter:BN},H.edito); fondo(2,H.edito,H.ia); F("#w3",{y:60,rotation:-7,scale:.8},{y:0,rotation:-4,scale:1,duration:.24,ease:"back.out(2)"},H.edito); F("#tra",{strokeDashoffset:1300},{strokeDashoffset:0,duration:.42,ease:"power2.out"},H.edito); F("#pin",{scale:1.12},{scale:1.02,duration:H.ia-H.edito},H.edito);
put("#per",{filter:LIN},H.ia); fondo(3,H.ia,H.yo); F("#w4",{scale:.4},{scale:1,duration:.26,ease:"back.out(2.2)"},H.ia); F("#rayos",{rotation:0},{rotation:26,duration:H.yo-H.ia,ease:"none"},H.ia); F("#pin",{scale:1.3},{scale:1.08,duration:.3},H.ia); 
put("#per",{filter:NO},H.yo); put("#fvd",{opacity:0},H.yo); fondo(4,H.yo,H.hable); F("#pin",{scale:1},{scale:1.08,duration:H.hable-H.yo,ease:"none"},H.yo);
const TX="yo solamente", ar={get n(){return this._n||0},set n(x){this._n=x;$("#atx").textContent=TX.slice(0,Math.round(x))}}; F(ar,{n:0},{n:TX.length,duration:.36,ease:"none"},H.yo);
put("#per",{filter:LIN},H.hable); fondo(5,H.hable,H.sale+.3); F("#w6",{y:80,scale:.7},{y:0,scale:1,duration:.26,ease:"back.out(2)"},H.hable); F("#pin",{scale:1.2},{scale:1.03,duration:.34},H.hable);
const NS="http://www.w3.org/2000/svg"; [...Array(17)].forEach((_,i)=>{ const r=document.createElementNS(NS,"rect"); r.setAttribute("x",10+i*29); r.setAttribute("y",330); r.setAttribute("width",18); r.setAttribute("height",300); r.setAttribute("rx",9); $("#ond").appendChild(r); const a=k=>.12+.88*Math.abs(Math.sin(i*1.9+k*2.3)); gsap.set(r,{transformOrigin:"50% 50%"}); tl.fromTo(r,{scaleY:.05},{immediateRender:false,keyframes:{scaleY:[.05,a(1),a(2),a(3),a(4),a(5)]},duration:.62,ease:"none"},H.hable); });
[H.edito,H.ia,H.yo,H.hable].forEach(t=>F("#pfl",{opacity:.85},{opacity:0,duration:.16},t));
tl.to("#tit",{opacity:0,y:-30,duration:.12},H.yo-.06); F("#tit2",{opacity:0,y:40},{opacity:1,y:0,duration:.22,ease:"back.out(1.8)"},H.yo); F("#tit em",{scale:1},{scale:1.1,duration:.1,yoyo:true,repeat:1},H.ia); 
// sale: el editado se va y el crudo llena la pantalla
tl.to("#pb",{x:620,rotation:9,duration:.26,ease:"power3.in"},H.sale); tl.to("#tit2,#e1,#e2",{opacity:0,duration:.1},H.sale); F("#pa",{x:0,y:0,scale:1,borderRadius:34},{x:-20,y:-566,scale:1080/510,borderRadius:0,duration:.3,ease:"power3.inOut"},H.sale+.04); put("#hk",{opacity:0},H.sale+.4); F("#r1",{opacity:0,scale:.7},{opacity:1,scale:1,duration:.2,ease:"back.out(2)"},H.sale+.36);
// ===== fin gancho =====
