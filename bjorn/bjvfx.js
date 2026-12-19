/* ================= BJORN VFX MỚI (ảnh ChatGPT, nền đen): Q Lốc Rìu, E Nện Đất, R Cuồng Nộ, Gồng Mình =================
   Hiệu ứng không che kín nhân vật: Q chia nửa sau/nửa trước vòng xoáy, R hào quang hai bên, Gồng là vòng sáng dưới chân. */
(()=>{const V=__BJVFX__,IM={};for(const k in V.img){const im=new Image();im.src=V.img[k];IM[k]=im}
const ok=k=>IM[k]&&IM[k].complete&&IM[k].naturalWidth;
try{for(const k of['bjorn_q','bjorn_e','bjorn_r'])if(window.VFXI)delete VFXI[k]}catch(e){}
/* vẽ khung fi của dải k; ay = điểm neo dọc (0..1); part 1 = nửa trên tới hàng sp, 2 = phần dưới */
function DR(k,fi,x,y,sc,ay,a,part,sp,lit){if(!ok(k))return;const m=V.m[k],im=IM[k],fw=m.fw,fh=m.fh;fi=((Math.floor(fi)%m.n)+m.n)%m.n;
 let sy=0,sh=fh;if(part===1)sh=Math.round(fh*sp);else if(part===2){sy=Math.round(fh*sp);sh=fh-sy}
 ctx.save();ctx.globalAlpha=Math.max(0,Math.min(1,a));if(lit)ctx.globalCompositeOperation='lighter';
 sc*=V.s;ctx.drawImage(im,fi*fw,sy,fw,sh,x-fw*sc/2,y-fh*sc*ay+sy*sc,fw*sc,sh*sc);ctx.restore()}
const isB=p=>p===P&&S.hero==='bjorn'&&!p.dead&&!(window.GH&&GH.in&&p!==P);
/* Q: nhân vật tự xoay theo sprite HD, bỏ lốc vẽ tay và bóng xoay giả */
const _dpp=drawPlayerPose;drawPlayerPose=function(p,draw){if(p===P&&S.hero==='bjorn'&&p.whirl>0&&!p.dead&&ok('q0')){const[k,i]=knightAnim(p);draw(k,i);return true}return _dpp.apply(this,arguments)};
/* Gồng: bỏ quả cầu đỏ và lớp đỏ phủ người */
const _sh=window.shSpr;window.shSpr=function(p,h,k){if(h==='bjorn'&&ok('block0'))return true;return _sh?_sh.apply(this,arguments):false};
try{const _gt=gongTint;gongTint=function(p){if(S.hero==='bjorn'&&ok('block0'))return;return _gt.apply(this,arguments)}}catch(e){}
const EL=[],HL=[];let lf=-1,g0=0,ut0=0;
function tick(p){
 try{for(const h of hRings)if(!h._bjv&&h.col==='#c9a26b'&&h.r===120){h._bjv=1;EL.push({x:h.x,y:h.y,t:0});h.t=1}}catch(e){}
 for(const o of EL)o.t++;for(let i=EL.length-1;i>=0;i--)if(EL[i].t>=30)EL.splice(i,1);
 for(const o of HL)o.t++;for(let i=HL.length-1;i>=0;i--)if(HL[i].t>=14)HL.splice(i,1);
 const g=p.block?(p.gong||0):0;if(g>g0+.5)HL.push({t:0});g0=g}
const _dp=drawPlayer;drawPlayer=function(p){const me=p===P&&S.hero==='bjorn';
 if(me&&lf!==frame){lf=frame;try{tick(p)}catch(e){}}
 const cx=p?p.x+p.w/2:0,fy=p?p.y+p.h:0,f=p&&p.face<0?-1:1;
 try{if(me&&!p.dead){
  if(p.whirl>0)DR('q0',frame/2,cx,fy-26,.31,.42,Math.min(1,p.whirl/10),1,.42,1);
  if(p.ult>0){const st=(p.ultMax||0)-p.ult;if(st>=10)DR('r1',frame/4,cx,fy+3,.37,.95,Math.min(1,(st-10)/8)*(p.ult<20?p.ult/20:1)*.95,0,0,1)}
 }}catch(e){}
 const r=_dp.apply(this,arguments);
 try{if(me&&!p.dead){
  if(p.whirl>0)DR('q0',frame/2,cx,fy-26,.31,.42,Math.min(1,p.whirl/10),2,.42,1);
  if(p.ult>0){const st=(p.ultMax||0)-p.ult;if(st<16)DR('r0',st/4,cx,fy+3,.38,.8,st>11?(16-st)/5:1,0,0,1)}
  if(p.block){const k=Math.min(1,(p.gong||0)/(p.maxhp*.4));DR('block0',frame/5,cx,fy+3,.27,.95,.55+.35*k,0,0,1)}
  for(const o of HL){ctx.save();ctx.translate(cx,0);ctx.scale(f,1);DR('block1',o.t/3.5,0,fy+3,.3,.95,o.t>10?(14-o.t)/4:1,0,0,1);ctx.restore()}
 }
 if(me)for(const o of EL)DR('e0',o.t/30*8,o.x,o.y+6,.62,.82,o.t>24?(30-o.t)/6:1,0,0,0);
 }catch(e){}
 return r};
/* bỏ hiệu ứng vẽ tay cũ che người: vòng/cột sáng khi Nện Đất, cột sáng + vòng trắng khi bật R, lửa hạt R */
try{if(window.FWX&&typeof updateFx==='function'){const _uf=updateFx;updateFx=function(){const p=P,on=p&&S.hero==='bjorn'&&ok('r1'),pv=FWX.getPv(),n0=FWX.FW.length;
 if(on&&p.ult>0)pv.ult=1;const r=_uf.apply(this,arguments);
 if(on){pv.slam=0;if(p.ult>0){const F=FWX.FW;for(let i=F.length-1;i>=n0;i--){const f=F[i];if(f&&(f.t==='flame'||(f.t==='ring'&&f.back)||f.t==='pillar'))F.splice(i,1)}}}
 return r}}}catch(e){}
window.BJVFX=1;
})();
