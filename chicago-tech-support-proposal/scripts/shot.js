const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [w,h,n] of [[1280,900,'desk'],[390,844,'phone']]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));
 await p.goto('file:///home/user/Veth/chicago-tech-support-proposal/index.html');await p.waitForTimeout(1500);
 await p.screenshot({path:`${n}.png`,fullPage:true});
 const ov=await p.evaluate(()=>document.documentElement.scrollWidth);console.log(n,'scrollWidth',ov);
 
 await p.click('.segs button[data-s=np]');await p.locator('#list').screenshot({path:`${n}-list.png`});
}
console.log('errors',errs);await b.close()})();
