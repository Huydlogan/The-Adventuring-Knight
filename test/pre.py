try:
  await pg.get_by_text('Chơi ngay (khách)').click(timeout=4000)
except Exception as e: print('noguest')
await pg.wait_for_timeout(1500)
await pg.evaluate("()=>{hideAll();S.hero='bjorn';S.heroUnl=S.heroUnl||{};S.heroUnl.bjorn=1;S.heroOwn=S.heroOwn||{};S.heroOwn.bjorn=1;startLevel(4,true)}")
await pg.wait_for_timeout(900)
for k in range(12):
  await pg.keyboard.press('Enter');await pg.wait_for_timeout(60)
await pg.evaluate("()=>{if(state!=='play')state='play'}")
await pg.wait_for_timeout(800)
