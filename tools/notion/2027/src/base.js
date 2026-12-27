const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const now=()=>new Date();const P2=n=>String(n).padStart(2,'0');
const key=d=>d.getFullYear()+'-'+P2(d.getMonth()+1)+'-'+P2(d.getDate());
const add=(d,n)=>new Date(d.getFullYear(),d.getMonth(),d.getDate()+n);
let mem={};const load=(k,v)=>{try{const t=localStorage.getItem(k);return t?JSON.parse(t):v}catch(e){return mem[k]??v}};
const save=(k,v)=>{mem[k]=v;try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let AC;const audio=()=>{try{AC=AC||new (window.AudioContext||window.webkitAudioContext)();AC.resume()}catch(e){}};
function strike(f=196,g=.5,n=1){if(!AC)return;for(let k=0;k<n;k++)[1,2.01,2.99,4.2].forEach((m,i)=>{const o=AC.createOscillator(),a=AC.createGain(),t=AC.currentTime+k*.7;o.frequency.value=f*m;a.gain.setValueAtTime(0,t);a.gain.linearRampToValueAtTime(g/(i+1.5),t+.005);a.gain.exponentialRampToValueAtTime(.0008,t+2.4/(i+1));o.connect(a).connect(AC.destination);o.start(t);o.stop(t+2.6)})}
const pol=(cx,cy,r,a)=>[(cx+r*Math.sin(a)).toFixed(2),(cy-r*Math.cos(a)).toFixed(2)];
