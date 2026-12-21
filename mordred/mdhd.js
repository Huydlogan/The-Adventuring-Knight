/* ================= MORDRED HD (thử): sprite mới của kị sĩ hắc ám Mordred (ảnh ChatGPT) ================= */
/* Có sheet mới: idle, run(16), jump, jtr, fall, dash, atk1-3. Động tác khác (đỡ, trúng đòn, chết…) tạm vẽ bằng sprite cũ 'md'. */
(()=>{const D=__MDHD__;
for(const k in D.img){const im=new Image();im.src=D.img[k];A['mordredhd_'+k]=im}
HSPR.mordredhd={fw:D.fw,fh:D.fh,ax:D.ax,ay:D.ay,sc:D.sc,n:D.n};
const ALIAS={walk:'run'};
const _dks=drawKnightSprite;drawKnightSprite=function(key,i,cx,feet,face,skin,sc,hero,sid){const hk=hero||S.hero;
 if(curSpr(hk,sid)!=='md')return _dks.apply(this,arguments);   /* trang phục khác vẫn dùng sprite riêng */
 const hs=HSPR.mordredhd;let a=key.slice(2);a=ALIAS[a]||a;if(!hs.n[a])return _dks.apply(this,arguments);
 const n=hs.n[a],kn=KN[a]||n,j=Math.min(n-1,Math.floor(i*n/kn)),k='mordredhd_'+a,s=sh(k,hs.fw,hs.fh);
 if(s)drawSh(A[k],s,j,cx,feet,(sc||KS)/KS*hs.sc,face<0,hs.ax,hs.ay)};
const _ka=knightAnim;knightAnim=function(p){const r=_ka.apply(this,arguments);try{
  const hero=p.gh?p.gh.hero:S.hero;if(curSpr(hero,p.gh&&p.gh.sid)!=='md'||p.dead||p.knock>0||p.grab||p.wp)return r;const n=D.n;
  /* trả về chỉ số theo thang KN để heroFrame đổi đúng sang khung của sheet mới */
  const at=(a,j)=>['k_'+a,j*(KN[a]||n[a])/n[a]];
  if(p.dash>0&&r[0]==='k_run'&&r[1]===3)return at('dash',2+Math.floor(frame/4)%2);
  if(r[0]==='k_run'&&!p.atk)return at('run',Math.floor(p.anim*1.6)%n.run);
  if(r[0]==='k_jtr')return at('jtr',r[1]);
  if(r[0]==='k_fall')return at('fall',Math.floor(frame/5)%n.fall);
 }catch(e){}return r};
})();
