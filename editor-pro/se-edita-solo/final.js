// ===== segunda parte =====
const Z=@@Z@@, ON=@@ON@@, px=(s,v,t)=>tl.set(s,v,t);
const CC=["#c2","#c2b"], cam=(s,dy)=>({x:540-505*s,y:1046-(dy||0)-1235*s,scale:s});
const plano=(t,s0,s1,d,dy)=>{ F(CC,cam(s0,dy),{...cam(s1,dy),duration:d,ease:"none"},t); };
const golpe=(t,s0,s1,dy)=>F(CC,cam(s0,dy),{...cam(s1,dy),duration:.32,ease:"power3.out"},t);
gsap.set(CC,cam(2)); 
const NS2="http://www.w3.org/2000/svg";
// "lo mejor no es eso": freno
tl.to("#box",{autoAlpha:0,y:120,duration:.2},Z.d); tl.to("#r2",{autoAlpha:0,duration:.2},Z.d); F("#osc",{opacity:0},{opacity:.42,duration:.4},Z.d); plano(Z.d,2,2.28,Z.ref-Z.d);
// referencia -> mi video
px("#osc",{opacity:0},Z.uno); px("#rf",{opacity:1},Z.ref); px("#rf",{opacity:0},Z.uno); F("#fla",{opacity:.5},{opacity:0,duration:.2},Z.ref);
F("#rl",{x:-540},{x:0,duration:.3,ease:"back.out(1.2)"},Z.ref); F("#rr",{x:540},{x:0,duration:.3,ease:"back.out(1.2)"},Z.ref); F("#g1",{scale:0},{scale:1,duration:.25,ease:"back.out(2)"},Z.ref+.14); F("#g2",{scale:0},{scale:1,duration:.25,ease:"back.out(2)"},Z.ref+.2);
F("#rl",{scale:1},{scale:1.03,duration:.14,yoyo:true,repeat:1},Z.gustan); 
gsap.set("#neg",{y:-660}); gsap.set("#ns1,#ns2",{opacity:0});
F("#barre",{x:20,opacity:1},{x:530,duration:Z.edit-Z.como,ease:"none"},Z.como); F("#barre",{x:550},{x:1060,duration:.4,ease:"power2.inOut"},Z.edit); px("#barre",{opacity:0},Z.edit+.4);
F("#rc",{opacity:1,clipPath:"inset(0px 510px 0px 0px)"},{opacity:1,clipPath:"inset(0px 0px 0px 0px)",duration:.4,ease:"power2.inOut"},Z.edit);
F("#neg",{y:-660},{y:0,duration:.34,ease:"power3.out"},Z.edit+.46); F("#ns1",{opacity:0,y:20},{opacity:1,y:0,duration:.16},Z.aprende); F("#ns2",{opacity:0,scale:.4,rotation:-6},{opacity:1,scale:1,rotation:-2,duration:.24,ease:"back.out(2.4)"},Z.ellos);
[...Array(21)].forEach((_,i)=>{ const r=document.createElementNS(NS2,"rect"); r.setAttribute("x",4+i*20); r.setAttribute("y",10); r.setAttribute("width",10); r.setAttribute("height",200); r.setAttribute("rx",5); $("#mo").appendChild(r); const a=k=>(.12+.88*Math.abs(Math.sin(i*1.7+k*2.1)))*(1-Math.abs(i-10)/13); gsap.set(r,{transformOrigin:"50% 50%",scaleY:.05}); tl.fromTo(r,{scaleY:.05},{immediateRender:false,keyframes:{scaleY:[.05,a(1),a(2),a(3),a(4),a(5)]},duration:1.2,ease:"none"},Z.edit+.46); });
// numeros gigantes
const numero=(n,t,p)=>{ px("#num",{textContent:n},t); F("#num",{opacity:1,scale:1.5,x:0,y:0},{opacity:1,scale:1,duration:.2,ease:"power3.out"},t); tl.to("#num",{scale:.09,x:-390,y:-560,duration:.16,ease:"power3.in"},t+.28); px("#num",{opacity:0},t+.43); F(p,{opacity:0,scale:.5},{opacity:1,scale:1,duration:.24,ease:"back.out(2.4)"},t+.42); F("#fla",{opacity:.6},{opacity:0,duration:.2},t); golpe(t,2.35,2.05); };
// paso 1: la onda real de la grabacion
F("#box",{autoAlpha:0,y:160},{autoAlpha:1,y:0,duration:.3,ease:"back.out(1.4)"},Z.uno); numero("1",Z.uno,"#p1"); plano(Z.uno+.32,2.05,2.14,Z.dos-Z.uno-.32);
F("#on",{opacity:0,y:-40,scale:.94},{opacity:1,y:0,scale:1,duration:.26,ease:"back.out(1.6)"},Z.graba);
let k=0; const buenas=ON.filter(o=>o[1]).length; ON.forEach((o,i)=>{ const e=document.createElement("i"); e.style.left=(34+i*5.95)+"px"; e.style.height=(o[0]*150)+"px"; e.style.marginTop=(-o[0]*75)+"px"; $("#on").appendChild(e); F(e,{scaleY:0},{scaleY:1,duration:.16},Z.graba+.06+i*.004);
 if(!o[1]){ tl.to(e,{backgroundColor:"#FF3B30",duration:.05},Z.err+i*.0055); F(e,{y:0,opacity:1},{y:130+(i%5)*14,opacity:0,rotation:(i%7-3)*14,duration:.32,ease:"power2.in"},Z.solo+(i%9)*.035); }
 else { tl.to(e,{backgroundColor:"#14B8D4",duration:.05},Z.err+i*.0055); tl.to(e,{x:(34+(k++)*(886/(buenas-1)))-(34+i*5.95),scaleX:3.4,duration:.36,ease:"power3.inOut"},Z.solo+.36); } });
const rl={get v(){return this._v||0},set v(x){this._v=x;$("#onr").textContent=Math.floor(x/60)+":"+String(Math.floor(x%60)).padStart(2,"0");}}; rl.v=0; F(rl,{v:0},{v:298,duration:.7,ease:"power2.out"},Z.graba+.1); F(rl,{v:298},{v:35,duration:.6,ease:"power2.inOut"},Z.solo+.12);
px("#ont",{textContent:"Los errores"},Z.lleno); px("#ont",{color:"#FF3B30"},Z.lleno); px("#ont",{textContent:"Lo que ves"},Z.solo+.4); px("#ont",{color:"#0E8FA6"},Z.solo+.4); F("#onr",{scale:1},{scale:1.35,duration:.16,yoyo:true,repeat:1},Z.solo+.62);
tl.to("#on,#p1",{autoAlpha:0,y:-50,duration:.14},Z.dos-.12);
// paso 2: los dos archivos entran al chat
numero("2",Z.dos,"#p2"); plano(Z.dos+.32,2.05,2.14,Z.tres-Z.dos-.32);
F("#a1",{opacity:0,x:-420,rotation:-22},{opacity:1,x:0,rotation:-4,duration:.3,ease:"back.out(1.5)"},Z.video); F("#mas2",{opacity:0,scale:.2},{opacity:1,scale:1,duration:.2,ease:"back.out(2.4)"},Z.tamb); F("#a2",{opacity:0,x:420,rotation:22},{opacity:1,x:0,rotation:4,duration:.3,ease:"back.out(1.5)"},Z.agre);
tl.to("#mas2",{opacity:0,duration:.1},Z.baja); tl.to("#a1,#a2",{scale:.3,opacity:0,y:-40,duration:.14,ease:"power2.in"},Z.baja); [["#a1",-215],["#a2",-445]].forEach(([e,x],i)=>F(e,{x,y:990,scale:.3,rotation:0,opacity:0},{x,y:868,scale:.56,opacity:1,duration:.22,ease:"back.out(1.8)"},Z.baja+.16+i*.07));
tl.to("#a1,#a2",{y:"-=170",opacity:0,duration:.22,ease:"power2.in"},Z.env2); tl.to("#p2",{autoAlpha:0,duration:.12},Z.tres-.1);
gsap.set("#rev .ba u",{scaleX:0});
// paso 3: revisar y pedir el cambio
numero("3",Z.tres,"#p3"); plano(Z.tres+.32,2.05,2.16,Z.rapido-Z.tres-.32);
F("#rev",{opacity:0,y:-40,scale:.94},{opacity:1,y:0,scale:1,duration:.26,ease:"back.out(1.6)"},Z.edi); F("#rev .ba u",{scaleX:0},{scaleX:.62,duration:Z.cam-Z.rv,ease:"power1.inOut"},Z.rv); F("#cab2",{x:0},{x:.62*900,duration:Z.cam-Z.rv,ease:"power1.inOut"},Z.rv);
F("#aro",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.2,ease:"back.out(2)"},Z.cam-.06); tl.to("#rev",{autoAlpha:0,y:-60,duration:.14},Z.rapido-.02);
F("#vel",{opacity:0,x:-500,skewX:-18},{opacity:1,x:0,skewX:-8,duration:.18,ease:"power3.out"},Z.rapido); F("#vel",{x:0},{x:26,duration:.9,ease:"none"},Z.rapido+.18); tl.to("#vel",{opacity:0,x:700,duration:.14,ease:"power2.in"},Z.com-.14); golpe(Z.rapido,2.5,2.2); plano(Z.rapido+.32,2.2,2.34,Z.com-Z.rapido-.32); F("#kick2",{x:0},{keyframes:{x:[0,-14,10,-6,0]},duration:.24,ease:"none"},Z.rapido);
document.querySelectorAll(".ln").forEach((e,i)=>{ for(let j=0;j<4;j++) F(e,{x:-500,opacity:.75},{x:1500,opacity:.75,duration:.2,ease:"none"},Z.rapido+j*.29+(i%5)*.05); px(e,{opacity:0},Z.com-.02); }); tl.to("#p3",{autoAlpha:0,duration:.1},Z.com-.1);
// comenta EDITOR
golpe(Z.com,2.4,2.05); F("#fla",{opacity:.6},{opacity:0,duration:.22},Z.com); px("#gde",{opacity:1},Z.com); F("#gde p",{opacity:0,y:40},{opacity:1,y:0,duration:.18,ease:"back.out(2)"},Z.com); F("#gde b",{opacity:0,scale:.3},{opacity:1,scale:1,duration:.28,ease:"back.out(2)"},Z.edw); F("#gde b",{scale:1},{scale:1.05,duration:.3,ease:"none"},Z.edw+.3); 
tl.to("#gde",{y:-420,scale:.3,opacity:0,duration:.22,ease:"power3.in"},Z.yte); F("#p4",{opacity:0,scale:.5},{opacity:1,scale:1,duration:.26,ease:"back.out(2.2)"},Z.yte+.2); plano(Z.com+.32,2.05,2.3,V-Z.com-.32);
F("#gui",{opacity:0,y:-60,rotation:-5,scale:.8},{opacity:1,y:0,rotation:-1,scale:1,duration:.32,ease:"back.out(1.7)"},Z.guia); document.querySelectorAll("#gui .s").forEach((e,i)=>F(e,{opacity:0,x:-60},{opacity:1,x:0,duration:.2,ease:"power3.out"},Z.guia+.4+i*.5)); F("#p4",{scale:1},{scale:1.14,duration:.18,yoyo:true,repeat:1},Z.fin); F("#p4",{scale:1},{scale:1.14,duration:.18,yoyo:true,repeat:1},Z.fin+.45);
// ===== fin =====
