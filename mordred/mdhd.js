/* ================= MORDRED HD (thử): sprite mới của kị sĩ hắc ám Mordred (ảnh ChatGPT) ================= */
/* Bản HD thay sprite gốc 'md' (trang phục khác vẫn dùng sprite riêng). Động tác chưa có sheet thì lấy khung gần nhất (HFB). */
(()=>{const D=__MDHD__;
for(const k in D.img){const im=new Image();im.src=D.img[k];A['mordredhd_'+k]=im}
HSPR.mordredhd={fw:D.fw,fh:D.fh,ax:D.ax,ay:D.ay,sc:D.sc,n:D.n};
const _cs=curSpr;curSpr=function(h,sid){const r=_cs(h,sid);return r==='md'?'mordredhd':r};
const _ka=knightAnim;knightAnim=function(p){const r=_ka.apply(this,arguments);try{
  const hero=p.gh?p.gh.hero:S.hero;if(curSpr(hero,p.gh&&p.gh.sid)!=='mordredhd'||p.dead||p.knock>0||p.grab)return r;const n=D.n;
  /* trả về chỉ số theo thang KN để heroFrame đổi đúng sang khung của sheet mới */
  const at=(a,j)=>['k_'+a,j*(KN[a]||n[a])/n[a]];
  if(p.wp){const w=p.wp.k;
   if(p.atk&&p.atk.wpa&&n['wp'+p.atk.wpa]){const a=p.atk,m=n['wp'+a.wpa],f=a.t/a.dur,[ft,kh]={axe:[.38,5],spear:[.22,3],xbow:[.26,3]}[a.wpa];   /* khung đánh trúng (kh) hiện đúng lúc wpTick gây sát thương / bắn tên (ft) */
    return['k_wp'+a.wpa,Math.min(m-1,Math.floor(f<ft?f/ft*kh:kh+(f-ft)/(1-ft)*(m-kh)))]}
   if(!p.atk&&(r[0]==='k_idle'||r[0]==='k_run'||r[0]==='k_walk')){const a=(r[0]==='k_idle'?'idle':'run')+w,m=n[a];if(m)return['k_'+a,r[0]==='k_idle'?Math.floor(frame/8)%m:Math.floor(p.anim*1.6)%m]}
   if(!p.atk&&(r[0]==='k_jump'||r[0]==='k_jtr'||r[0]==='k_fall')){const b=r[0].slice(2),m=n[b+w];if(m)return['k_'+b+w,Math.min(m-1,Math.round(r[1]*m/(KN[b]||m)))]}
   return r}
  /* Q Hắc Viêm Trảm / E Xiềng Xích (cả hai đặt p.cast=16; E có xích) */
  if(p.cast>0&&n.q&&!p.atk){const j=Math.min(5,Math.floor((16-p.cast)/16*6));return[p.chain&&n.e?'k_e':'k_q',j]}
  /* R Hắc Ma Hóa: hoạt ảnh kích hoạt ngắn */
  if(n.r&&p.ult>0&&p.ultMax&&p.ultMax-p.ult<24&&!p.atk&&!(p.cast>0)&&p.onGround)return['k_r',Math.min(7,Math.floor((p.ultMax-p.ult)/3))];
  if(p.dash>0&&r[0]==='k_run'&&r[1]===3)return at('dash',2+Math.floor(frame/4)%2);
  if(r[0]==='k_run'&&!p.atk)return at('run',Math.floor(p.anim*1.6)%n.run);
  if(r[0]==='k_jtr')return at('jtr',r[1]);
  if(r[0]==='k_fall')return at('fall',Math.floor(frame/5)%n.fall);
 }catch(e){}return r};
/* Hội thoại và màn đấu tay đôi (duel_*) cũng dùng sprite HD, của mọi chiến binh đã làm lại (sprite HD đều quay mặt sang phải nên left=0) */
for(const h of['sylva','kaito','ignis','bjorn','mordred']){const k=h+'hd',{fw,fh,ax,ay,sc}=HSPR[k],P_={fw,fh,ax,ay,sc,left:0,idle:k+'_idle'},d=ESPR['duel_'+h];
 Object.assign(SPK[h],P_);if(d)Object.assign(d,P_,{move:k+'_walk',atk:k+'_atk1',hit:k+'_hurt',death:k+'_death'})}
})();
