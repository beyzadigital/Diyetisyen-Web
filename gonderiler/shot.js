const { chromium } = require('playwright');
(async()=>{
  const b = await chromium.launch();
  const p = await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
  await p.goto('file:///home/user/Diyetisyen-Web/gonderiler/slides.html');
  await p.waitForTimeout(500);
  for (let i=1;i<=9;i++){
    await p.locator('#s'+i).screenshot({path:`/home/user/Diyetisyen-Web/gonderiler/slayt-${i}.png`});
  }
  await b.close();
})();
