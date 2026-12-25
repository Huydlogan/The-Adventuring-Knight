// Dán cả file vào trang ChatGPT (chat Mordred). window.__go('idleaxe') dán prompt; __send() gửi; __dl('Mordred_IdleAxe') tải.
window.__thang=' Vũ khí luôn thẳng, cùng hình dạng và cùng độ dài ở mọi khung.';
window.__W={axe:'Vũ khí: đúng MỘT cây Rìu Chiến giống HỆT ảnh 3 (ảnh vũ khí trong game): hai lưỡi bán nguyệt thép bạc đối xứng viền vàng, hoa văn vàng, đá đỏ ở giữa, mũi nhọn vàng trên đỉnh, cán gỗ nâu quấn da có đai vàng, đuôi cán bọc vàng nhọn. Cả cây rìu dài khoảng 1/2 chiều cao cơ thể, dài bằng nhau ở mọi khung. Cầm bằng MỘT tay phải (tay gần người xem); tay trái để trống.',spear:'Vũ khí: đúng MỘT cây Giáo giống HỆT ảnh 3 (ảnh vũ khí trong game): mũi giáo thép bạc hình lá có ngạnh nhỏ, cổ giáo vàng, dải lụa đỏ viền vàng buộc dưới mũi, cán gỗ nâu dài THẲNG, đuôi bọc vàng nhọn. Giáo dài hơn chiều cao cơ thể một chút, dài bằng nhau ở mọi khung. Cầm bằng hai tay.',xbow:'Vũ khí: đúng MỘT cây Nỏ Liên Châu giống HỆT ảnh 3 (ảnh vũ khí trong game): báng gỗ nâu đỏ hoa văn vàng, cánh nỏ cong thép đen viền bạc, dây nỏ, hộp tên trên thân, LUÔN có đúng 3 mũi tên lắp sẵn song song. Cỡ nỏ bằng nhau ở mọi khung. Cầm bằng hai tay.'};
window.__mkw=(w,ten,luoi,dt)=>`Tạo sprite sheet ${ten} cho Mordred – Kị sĩ hắc ám, game đi cảnh 2D "Hiệp Sĩ Phiêu Lưu". Ảnh 1 là sheet Idle đã duyệt, ảnh 2 là cận đầu: đây là mẫu chuẩn DUY NHẤT cho người, trang phục, nét vẽ và cỡ nhân vật (bỏ thanh kiếm trong ảnh mẫu, thay bằng vũ khí ở ảnh 3). Giữ đúng từng chi tiết, không bám theo ảnh bạn vừa tạo trước đó.

${luoi}

ĐẶC ĐIỂM KHÓA của Mordred (giữ y hệt ở mọi khung hình):
- Nam, dáng cao rắn chắc. Tỉ lệ người trưởng thành, cao khoảng 7 đầu, KHÔNG chibi.
- Tóc trắng bạc ánh kem, ngắn, chải ngược, một chỏm mái nhọn chĩa ra trước. Không mũ, không sừng, không vương miện.
- Mặt người, da xám tro, gò má hóp, mắt đỏ phát sáng, quầng mắt tối. Không râu, không mặt nạ.
- Giáp tấm đen bó sát; giáp vai thép bạc tròn, trơn, to; găng, giáp gối và giày thép xám đậm; thắt lưng thép, vạt giáp ngắn ở hông.
- Khăn quàng đỏ tươi quấn quanh cổ; áo choàng dài tới gót, mặt ngoài đỏ tươi, mặt trong đỏ rượu sẫm, gấu lượn sóng (không rách).
- ${window.__W[w]} KHÔNG có đại kiếm, KHÔNG có vỏ kiếm, không có vũ khí thứ hai.

ĐỘNG TÁC: ${dt}${window.__thang}

QUY CÁCH ẢNH:
- Pixel art 16-bit chi tiết cao như ảnh mẫu, viền tối liền nét quanh nhân vật, nhìn ngang, nhân vật quay mặt sang PHẢI.
- Nền xám nhạt phẳng #D9D9D9, không bóng đổ, không mặt đất, không chữ, không số.
- Các ô bằng nhau, ngăn bằng đường xám mảnh. Nhân vật cùng kích thước và cùng vạch đất ở mọi ô.
- Cả người, áo choàng và toàn bộ vũ khí nằm trọn trong ô, cách mép ô ít nhất 5%. Nếu chật thì vẽ nhân vật nhỏ lại đều ở TẤT CẢ các ô, không cắt và không thu nhỏ riêng vũ khí.
- Chỉ vẽ nhân vật: không hào quang, không vệt chém, không vệt mờ, không lửa, không máu, không khói bụi (game tự vẽ hiệu ứng).`;
window.__co='Cỡ nhân vật trong ô BẰNG ĐÚNG sheet "Chém 1" (file Mordred_Slash_1.png, ô 664×664)';
window.__g8='Khổ ngang tỉ lệ 2:1, lưới 4 cột × 2 hàng = 8 khung, mỗi ô vuông. '+window.__co+', hông nhân vật ở gần giữa ô.';
window.__g6='Khổ ngang tỉ lệ 3:2, lưới 3 cột × 2 hàng = 6 khung, mỗi ô vuông. '+window.__co+', hai bàn chân ở gần giữa ô và đứng yên một chỗ.';
{
const NAME={axe:'Axe',spear:'Spear',xbow:'Crossbow'},VN={axe:'CẦM RÌU',spear:'CẦM GIÁO',xbow:'CẦM NỎ'};
const giu={
 axe:{idle:'đứng thế chiến, gối hơi trùng, tay phải buông thấp cầm rìu bên hông, đầu rìu ở phía trước chân bên PHẢI, thấp hơn gối, không chạm đất; tay trái nắm hờ',
      run:'Tay phải cầm rìu thấp ngang hông, đầu rìu chĩa ra SAU, chếch xuống về phía bên trái ô; góc rìu gần như không đổi ở cả 8 khung. Tay trái đánh theo nhịp chạy.',
      air:'tay phải cầm rìu ngang hông, đầu rìu chĩa ra sau'},
 spear:{idle:'đứng thế chiến, gối hơi trùng, hai tay cầm giáo ngang hông, mũi giáo chĩa ra trước bên PHẢI và hơi chếch lên khoảng 20 độ, đuôi giáo ở sau lưng',
      run:'Hai tay cầm giáo ngang hông, mũi giáo chĩa ra TRƯỚC bên phải, gần nằm ngang; góc giáo gần như không đổi ở cả 8 khung, hai tay không rời cán.',
      air:'hai tay cầm giáo ngang hông, mũi chĩa ra trước bên PHẢI'},
 xbow:{idle:'đứng thế chiến, gối hơi trùng, hai tay cầm nỏ ngang bụng, nỏ chĩa ra trước bên PHẢI hơi chúc xuống, báng nỏ sát hông',
      run:'Hai tay ôm nỏ trước bụng, nỏ chĩa ra TRƯỚC bên phải; góc nỏ gần như không đổi ở cả 8 khung, hai tay không rời nỏ.',
      air:'hai tay cầm nỏ trước ngực, nỏ chĩa ra trước bên PHẢI'}};
const danh={
 axe:['g8',`một cú BỔ RÌU nặng từ trên đầu xuống đất phía trước, bằng tay phải. Hai bàn chân gần như đứng yên.
Khung 1: đứng thế, rìu bên hông. Khung 2: xoay vai, kéo rìu ra sau lưng bên TRÁI. Khung 3: rìu giơ cao quá đầu, hơi ngả ra sau, ngực ưỡn. Khung 4: rìu ở đỉnh, bắt đầu bổ, chân trước dậm xuống. Khung 5: rìu bổ chéo xuống phía trước bên PHẢI, ngang tầm ngực. Khung 6 (trúng đòn): lưỡi rìu chạm vạch đất phía trước bên PHẢI, người khom, gối trước trùng sâu. Khung 7: giữ thế bổ, người nén thấp nhất. Khung 8: nhấc rìu lên, đứng dậy về thế.`],
 spear:['g6',`một cú ĐÂM GIÁO thẳng về phía trước bên PHẢI, bằng hai tay. Giáo luôn gần nằm ngang ở tầm ngực.
Khung 1: đứng thế, giáo ngang hông. Khung 2: kéo giáo hết ra sau, hạ thấp trọng tâm, dồn vào chân sau. Khung 3: chân trước bước tới, giáo lao ra. Khung 4 (trúng đòn): hai tay duỗi hết, giáo đâm xa nhất ra bên PHẢI, chân sau đạp thẳng. Khung 5: giữ thế đâm, áo choàng bay theo. Khung 6: thu giáo về thế đứng.`],
 xbow:['g6',`BẮN NỎ thẳng về phía trước bên PHẢI. Không vẽ mũi tên đã bay ra; 3 mũi tên vẫn nằm trên nỏ ở mọi khung.
Khung 1: đứng thế, nỏ ngang bụng. Khung 2: nâng nỏ lên ngang vai, báng tì vào vai phải. Khung 3: ngắm, nỏ nằm ngang hoàn toàn, mắt nhìn theo thân nỏ. Khung 4 (bóp cò): nỏ giật nhẹ ra sau, vai lùi lại. Khung 5: nỏ hơi nẩy lên khoảng 10 độ, áo choàng bay nhẹ. Khung 6: hạ nỏ về thế đứng.`]};
const c1='Khung 1: chân trái vươn ra trước, gót vừa chạm đất, chân phải duỗi sau. Khung 2: dồn trọng tâm lên chân trái, gối trùng, người thấp nhất. Khung 3: chân trái chống thẳng dưới thân, chân phải co lên đi ngang qua. Khung 4: chân trái đạp mạnh ra sau, gối phải nâng cao phía trước. Khung 5: rời đất, hai chân tách. Khung 6: bay cao nhất, chân phải vươn tới trước. Khung 7: bắt đầu hạ xuống, chân phải duỗi ra trước. Khung 8: ngay trước khi chân phải chạm đất.';
const swap=s=>s.replace(/trái|phải/g,m=>m==='trái'?'phải':'trái');
window.__P={};
for(const w of ['axe','spear','xbow']){const N=NAME[w],V=VN[w],G=giu[w];
 const f=n=>`\nTên file khi xuất: Mordred_${n}_${N}.png.`;
 __P['idle'+w]=[w,'ĐỨNG THỞ '+V,'g6',`${G.idle}. Mặt nhìn về bên PHẢI. Vòng lặp thở chậm 6 khung: khung 1 bình thường, khung 2–3 ngực nâng nhẹ, khung 4 cao nhất, khung 5–6 hạ dần về khung 1. Vai, tay và vũ khí chỉ nhích vài pixel, bàn chân đứng yên, gấu áo choàng đung đưa rất nhẹ.`+f('Idle')];
 __P['run'+w]=[w,'CHẠY '+V+' – PHẦN 1','g8',`nửa đầu của chu kỳ chạy, BƯỚC CHÂN TRÁI (chân xa người xem) đưa ra trước. Người chồm về trước khoảng 15 độ. ${G.run} Áo choàng bay ra sau, không che vũ khí.\n${c1} Thân người chỉ nhấp nhô nhẹ.`+f('Run1')];
 __P['run'+w+'2']=[w,'CHẠY '+V+' – PHẦN 2','g8',`nửa sau của chu kỳ chạy, nối tiếp ngay sau PHẦN 1, BƯỚC CHÂN PHẢI (chân gần người xem) đưa ra trước: chân gần người xem vẽ ở TRƯỚC chân kia. Người chồm về trước khoảng 15 độ. ${G.run} Áo choàng bay ra sau, không che vũ khí.\n${swap(c1)} Thân người chỉ nhấp nhô nhẹ.`+f('Run2')];
 __P['wp'+w]=[w,'TẤN CÔNG '+V,danh[w][0],danh[w][1]+f('Attack')];
 __P['jf'+w]=[w,'NHẢY VÀ RƠI '+V,'g8',`một cú nhảy, ${G.air} ở mọi khung. Vẽ tư thế tại chỗ, thân người luôn ở giữa ô (game tự di chuyển lên xuống), không vẽ mặt đất.\nKhung 1: khuỵu gối lấy đà. Khung 2: bật lên, hai chân duỗi, áo choàng ép xuống sau lưng. Khung 3: bay lên, gối trước co. Khung 4: gần đỉnh, hai gối co. Khung 5: ở đỉnh, người lơ lửng, áo choàng phồng ngang. Khung 6: qua đỉnh, áo choàng bắt đầu tung lên. Khung 7: rơi, chân duỗi xuống, áo choàng tung ngược lên trên. Khung 8: rơi nhanh, chân chuẩn bị chạm đất, áo choàng tung cao nhất.`+f('JumpFall')];
}
}
window.__paste=async(t)=>{const e=document.querySelector('#prompt-textarea')||document.querySelector('[contenteditable=true]');e.focus();const d=new DataTransfer();d.setData('text/plain',t);e.dispatchEvent(new ClipboardEvent('paste',{clipboardData:d,bubbles:true,cancelable:true}));await new Promise(r=>setTimeout(r,5000));return [t.length,e.innerText.length]};
window.__go=(k)=>{const p=window.__P[k];return window.__paste(window.__mkw(p[0],p[1],window['__'+p[2]],p[3]))};
window.__send=()=>{const b=[...document.querySelectorAll('form button')].find(x=>x.getAttribute('aria-label')==='Gửi');if(b&&!b.disabled){b.click();return 'sent'}return 'nobtn'};   // nút bị khoá khi ảnh còn đang tải lên
window.__pv=(n)=>[...document.querySelectorAll('main button')].filter(b=>(b.getAttribute('aria-label')||'').includes('xem trước của '+n)).pop();
window.__st=async(n,maxs=38)=>{const t=Date.now();let b;while(Date.now()-t<maxs*1000){b=window.__pv(n);if(b)break;await new Promise(r=>setTimeout(r,1500))}if(b)b.scrollIntoView({block:'center'});return [!!b,[...document.querySelectorAll('form button')].map(x=>x.getAttribute('aria-label')).slice(-1),document.querySelector('main').innerText.split('game tự vẽ hiệu ứng).').pop().slice(-700)]};
window.__dl=(n)=>{const p=window.__pv(n);if(!p)return 'nopreview';let c=p.parentElement;for(let i=0;i<5&&c&&!c.querySelector('button[aria-label="Tải xuống tệp"]');i++)c=c.parentElement;const d=c&&c.querySelector('button[aria-label="Tải xuống tệp"]');if(!d)return 'nodl';p.scrollIntoView({block:'center'});d.click();return 'clicked'};
/* ---- tự kiểm tra (bắt buộc từ 25/12) + hàng đợi tự gửi, tự tải ---- */
window.__kt=`

TỰ KIỂM TRA TRƯỚC KHI XUẤT FILE (bắt buộc): phóng to và soát TỪNG khung một:
1. Tay chân: đúng 2 tay, 2 chân, 2 bàn tay, 2 bàn chân; không thừa, thiếu, dính hay gãy khớp; tay chân trái và phải không đổi chỗ giữa các khung.
2. Kiểu dáng: tóc, mặt, giáp, khăn, áo choàng và màu sắc đúng sheet Idle; không chibi.
3. Hành động: đúng mô tả của từng khung, các khung nối nhau mượt.
4. Kích thước: đầu, thân và vũ khí cùng cỡ ở mọi khung; cùng vạch đất; không bị cắt mép ô.
5. Vũ khí: đúng một cây, nằm gọn trong tay, không xuyên qua người, không lơ lửng.
Nếu thấy bất kỳ lỗi nào thì SỬA LUÔN rồi soát lại từ đầu, chỉ xuất file khi không còn lỗi. Cuối câu trả lời ghi ngắn gọn: đã thấy lỗi gì, đã sửa thế nào, còn lỗi nào chưa sửa được.`;
{const m0=window.__mkw;window.__mkw=(...a)=>m0(...a)+window.__kt}
// danh sách chat chỉ vẽ phần đang nhìn thấy: phải cuộn xuống đáy thì nút xem trước mới có trong trang
window.__bot=()=>{[...document.querySelectorAll('main, main *')].filter(e=>e.scrollHeight>e.clientHeight+300&&/auto|scroll/.test(getComputedStyle(e).overflowY)).forEach(e=>e.scrollTop=e.scrollHeight)};
window.__wt=async(n,s=40)=>{const t=Date.now();while(Date.now()-t<s*1000&&!window.__pv(n)){window.__bot();await new Promise(r=>setTimeout(r,2000))}return [!!window.__pv(n),document.querySelector('main').innerText.replace(/Phản hồi mới nhất[^]*$/,'').slice(-160)]};
document.addEventListener('change',e=>{if(e.target.type==='file'&&e.target.files.length)window.__F=[...e.target.files]},true);   // nhớ ảnh mẫu vừa đính kèm để gắn lại cho sheet sau
window.__log=[];window.__stop=false;
window.__N={idle:'Idle',run:'Run1',run2:'Run2',wp:'Attack',jf:'JumpFall'};
window.__fn=k=>{const m=k.match(/^(idle|run|wp|jf)(axe|spear|xbow)(2?)$/);return 'Mordred_'+window.__N[m[1]+m[3]]+'_'+{axe:'Axe',spear:'Spear',xbow:'Crossbow'}[m[2]]};
// __q('idlexbow',['runxbow','runxbow2',...]): chờ sheet đang vẽ, tải về, gửi sheet kế; nhật ký ở __log; đặt __stop=true để dừng
{const z=ms=>new Promise(r=>setTimeout(r,ms));const L=(...a)=>window.__log.push(new Date().toLocaleTimeString()+' '+a.join(' '));
const nut=t=>[...document.querySelectorAll('form button')].some(x=>x.getAttribute('aria-label')===t);
// lỗi: tải về file Mordred_LOI.txt để script canh trên máy biết ngay, không phải chờ hết giờ
const bao=(n,t)=>{L('LOI',n,t);const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([n+' '+t],{type:'text/plain'}));a.download='Mordred_LOI.txt';a.click()};
// chờ file của sheet n: gửi hỏng thì tự bấm "Thử lại" (tối đa 3 lần); ChatGPT ngừng mà không có file, hoặc quá 25 phút, thì báo lỗi
window.__cho=async n=>{let thu=0,im=0;const t=Date.now();while(!window.__pv(n)){window.__bot();await z(4000);if(window.__stop)return false;if(Date.now()-t>25*60e3){bao(n,'qua 25 phut');return false}if(nut('Ngừng')){im=0;continue}const b=[...document.querySelectorAll('main button')].filter(x=>x.innerText.trim()==='Thử lại').pop();if(b&&thu<3){thu++;im=0;L('thu lai',n,thu);b.click();await z(15000);continue}if(++im>12){bao(n,document.querySelector('main').innerText.slice(-300));return false}}await z(4000);L('xong',n,window.__dl(n));return true};
const W=k=>window.__cho(window.__fn(k));
window.__q=async(cur,rest)=>{if(cur&&!await W(cur))return;for(const k of rest){await z(4000);const inp=document.querySelectorAll('input[type=file]')[2];const d=new DataTransfer();window.__F.forEach(f=>d.items.add(f));inp.files=d.files;inp.dispatchEvent(new Event('change',{bubbles:true}));await z(3000);L('dan',k,await window.__go(k));await z(6000);let s='nobtn';for(let i=0;i<120&&s!=='sent';i++){s=window.__send();if(s!=='sent')await z(2000)}L('gui',k,s);if(s!=='sent')return bao(k,'khong gui duoc');await z(8000);if(!await W(k))return}L('HET')}}
