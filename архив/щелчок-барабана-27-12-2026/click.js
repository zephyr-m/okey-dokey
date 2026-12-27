// Храповик: собачка пробегает мелкие зубья (тики) и падает в паз (щелчок). Тот же код пойдёт на сайт.
const V={
 suhoy:{t:[0,.045,.095],tm:[[2100,.007,1],[3400,.005,.7],[5200,.003,.5]],cl:.15,cm:[[900,.016,1],[1700,.011,.8],[2900,.007,.6]],n:.5},
 tyazh:{t:[0,.05,.105],tm:[[1250,.010,1],[2300,.007,.6],[3900,.004,.3]],cl:.165,cm:[[190,.045,1.1],[430,.030,1],[980,.018,.7],[2100,.008,.4]],n:.45},
 chasy:{t:[0,.032,.066,.104],tm:[[4200,.008,1],[6100,.006,.7],[8300,.004,.4]],cl:.146,cm:[[2350,.018,1],[3700,.013,.8],[5600,.008,.6],[1100,.010,.5]],n:.35}};
function snd(R,v){const L=Math.round(R*.4),b=new Float32Array(L);let s=7;const rnd=()=>(s=(s*16807)%2147483647)/1073741823.5-1;
 const hit=(at,m,g,n)=>{const o=Math.round(at*R);let p=0;for(let i=0;o+i<L&&i<R*.25;i++){const t=i/R,a=Math.min(1,t/.0003);let x=0;for(const[f,d,k]of m)x+=k*Math.exp(-t/d)*Math.sin(6.28318*f*t);const w=rnd();x+=(w-p)*n*Math.exp(-t/.0016);p=w;b[o+i]+=x*g*a}};
 v.t.forEach((t,i)=>hit(t,v.tm,.16+.05*i,v.n));hit(v.cl,v.cm,.5,v.n);let m=0;for(const x of b)m=Math.max(m,Math.abs(x));for(let i=0;i<L;i++)b[i]*=.8/m;return b}
if(typeof module!=='undefined')module.exports={V,snd};
