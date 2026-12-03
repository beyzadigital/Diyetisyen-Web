const { chromium } = require('playwright');
(async()=>{
  const b = await chromium.launch();
  const p = await b.newPage({viewport:{width:1080,height:1920}});
  await p.goto('file:///home/user/Diyetisyen-Web/hikaye/overlay.html');
  await p.screenshot({path:'/home/user/Diyetisyen-Web/hikaye/overlay.png',omitBackground:true});
  await b.close();
})();
