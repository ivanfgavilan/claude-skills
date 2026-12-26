// Mueve piezas de la escena SIN tocar plano.js: envuelve en grupos partes de lo que devuelve escenaAvatar()
(function(g){
const pon=(s,a,b)=>{ if(!s.includes(a)) throw new Error('capa no encontrada: '+a.slice(0,50)); return s.replace(a,()=>b); };
g.escenaViva=(o,t)=>{ let s=escenaAvatar(o); const S=Math.sin, r=S(t*1.9)*2.2;
 s=pon(s,'<g fill="#fff" opacity=".9"><path d="M200 210',`<g transform="translate(${(t*3.2-14).toFixed(2)} 0)" fill="#fff" opacity=".9"><path d="M200 210`);
 s=pon(s,'<path d="M190 556',`<path transform="translate(${(S(t*1.1)*9).toFixed(2)} ${(S(t*1.7)*2).toFixed(2)})" d="M190 556`);
 s=pon(s,'<path d="M52 42',`<g transform="translate(0 42) skewX(${(S(t*.9)*.55-.3).toFixed(3)}) translate(0 -42)"><path d="M52 42`);
 s=pon(s,'<path d="M1028 42',`</g><g transform="translate(0 42) skewX(${(S(t*.9+1)*.55+.3).toFixed(3)}) translate(0 -42)"><path d="M1028 42`);
 s=pon(s,'<rect x="372" y="560" width="350" height="330" rx="80" fill="#2B8FA3"/>','</g><rect x="372" y="560" width="350" height="330" rx="80" fill="#2B8FA3"/>');
 s=pon(s,'<path d="M392 900',`<g transform="translate(0 ${(r*.6).toFixed(2)})"><path d="M392 900`);
 s=pon(s,'<g transform="rotate(',`</g><g transform="translate(0 ${r.toFixed(2)}) rotate(`);
 return s; };
})(window);
