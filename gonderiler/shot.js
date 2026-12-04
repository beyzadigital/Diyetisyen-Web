const { chromium } = require('playwright');
(async()=>{
  const b = await chromium.launch();
  const p = await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
  await p.goto('file:///home/user/Diyetisyen-Web/gonderiler/slides.html');
  await p.waitForTimeout(500);
  const ids=[1,2,3,4,5,7,8];
  for (let k=0;k<ids.length;k++){
    await p.locator('#s'+ids[k]).screenshot({path:`/home/user/Diyetisyen-Web/gonderiler/slayt-${k+1}.png`});
  }
  await b.close();
})();
