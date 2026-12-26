# suadap.py <thư mục repo>: đập đất trên không dùng khung "down" của bộ HD thay cho dáng chém xoay nghiêng cũ (chạy một lần)
import sys
for f in('index.html','mobile.html'):
    p=sys.argv[1]+'/'+f;s=open(p,encoding='utf-8',newline='').read()
    for a,b in((" if(p.plunge){ctx.save();ctx.translate(cx,p.y+p.h/2);"," if(p.plunge&&!hdDown(p)){ctx.save();ctx.translate(cx,p.y+p.h/2);"),
               (" if(p.plunge){ctx.fillStyle='rgba(255,232,204,.35)'"," if(p.plunge&&!hdDown(p)){ctx.fillStyle='rgba(255,232,204,.35)'"),
               ("function drawPlayerPose(p,draw){","/* bộ HD có khung đập đất riêng (k_down): không xoay nghiêng dáng chém cũ, không phủ vệt sáng lên người */\nfunction hdDown(p){const g=p.gh,hs=HSPR[curSpr(g?g.hero:S.hero,g&&g.sid)];return !!(hs&&hs.n&&(p.wp?hs.n['fall'+p.wp.k]:hs.n.down))}\nfunction drawPlayerPose(p,draw){"),
               ("return['k_down',t<8?(t<4?0:1):2+Math.floor(frame/4)%2]}",
                "return['k_down',t<8?(t<4?0:1):k==='bjornhd'||k==='mordredhd'?2:2+Math.floor(frame/4)%2]}   /* Bjorn, Mordred: khung 3 đã là chạm đất, đang rơi chỉ giữ khung 2 */")):
        assert s.count(a)==1,(f,s.count(a),a);s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='').write(s);print(f,'ok')
