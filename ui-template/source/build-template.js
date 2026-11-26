// Execute in Figma MCP's use_figma environment; $fig and figma are provided.
// The source intentionally retains the resolved asset/token IDs for this file.
const C = Object.fromEntries(Object.entries({ink:'3:3',muted:'3:4',mint:'3:5',mintSoft:'3:6',lilac:'3:7',lilacSoft:'3:8',line:'3:9',paper:'3:10',white:'3:11',orange:'3:12'}).map(([k,v])=>[k,$fig.getVar('VariableID:'+v)]));
const radius=$fig.getVar('VariableID:3:13');
const gap=$fig.getVar('VariableID:3:14');
const blur=$fig.getStyle('563408d5cd1bfeaf2b5a1ca2d2e0b0b2a311d622');
const paint=v=>[{type:'SOLID',color:v}];
const solid=v=>[figma.util.solidPaint(v)];
const rgba=figma.util.rgba;
const gradient=(a,b)=>[{type:'GRADIENT_LINEAR',gradientTransform:[[0.75,0.7,-0.15],[-0.7,0.75,0.35]],gradientStops:[{position:0,color:rgba(a)},{position:1,color:rgba(b)}]}];
const shadow={type:'DROP_SHADOW',visible:true,color:rgba('#33594D14'),offset:{x:0,y:10},radius:26,spread:0,blendMode:'NORMAL'};
const glass=[{type:'GLASS',visible:true,lightIntensity:0.65,lightAngle:45,refraction:0.12,depth:10,dispersion:0.08,radius:10},shadow,{type:'INNER_SHADOW',visible:true,color:rgba('#FFFFFFCC'),offset:{x:0,y:1},radius:2,spread:0,blendMode:'NORMAL'}];
const T=(s,size=16,weight='Regular',color=C.ink,opts={})=>$fig.text({name:s.slice(0,45),characters:s,fontName:{family:'DM Sans',style:weight},fontSize:size,lineHeight:{unit:'PERCENT',value:135},fills:paint(color),...opts});
const H=(s,size=28,opts={})=>$fig.text({name:s.slice(0,45),characters:s,fontName:{family:'Nunito',style:'ExtraBold'},fontSize:size,lineHeight:{unit:'PERCENT',value:114},fills:paint(C.ink),...opts});
const row=(name,children,opts={})=>$fig.autoLayout({name,layoutMode:'HORIZONTAL',itemSpacing:12,counterAxisAlignItems:'CENTER',fills:[],...opts},children);
const col=(name,children,opts={})=>$fig.autoLayout({name,layoutMode:'VERTICAL',itemSpacing:12,fills:[],...opts},children);
const card=(name,children,opts={})=>col(name,children,{paddingTop:24,paddingBottom:24,paddingLeft:24,paddingRight:24,cornerRadius:radius,fills:solid('#FFFFFF99'),strokes:solid('#FFFFFFE6'),strokeWeight:1,effects:blur,...opts});
const paths={
 code:'<path d="m8 7-5 5 5 5m8-10 5 5-5 5m-3-13-2 20"/>',
 book:'<path d="M4 4h6a3 3 0 0 1 3 3v14a4 4 0 0 0-4-2H4V4Zm16 0h-4a3 3 0 0 0-3 3v14a4 4 0 0 1 4-2h3V4Z"/>',
 bolt:'<path d="m13 2-9 12h7l-1 8 10-12h-7l1-8Z"/>',
 trophy:'<path d="M8 3h8v6a4 4 0 0 1-8 0V3Zm4 10v5m-4 3h8m-7-3h6M8 5H4v2a4 4 0 0 0 4 4m8-6h4v2a4 4 0 0 1-4 4"/>',
 heart:'<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1.1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21l8.8-8.6a5.5 5.5 0 0 0 0-7.8Z"/>',
 flame:'<path d="M12 2c2 5-1 6 2 9 1-2 2-3 3-3 4 5 4 12-2 14C3 25 1 13 7 8c0 3 1 4 2 5 4-4 0-7 3-11Z"/>',
 gem:'<path d="m6 3-4 6 10 13L22 9l-4-6H6Zm-4 6h20M6 3l6 19L18 3"/>',
 check:'<path d="m5 12 4 4L19 6"/>',
 play:'<path d="m9 5 10 7-10 7V5Z"/>',
 lock:'<rect x="5" y="10" width="14" height="11" rx="3"/><path d="M8 10V6a4 4 0 0 1 8 0v4m-4 5v2"/>',
 chevron:'<path d="m9 5 7 7-7 7"/>',
 down:'<path d="m6 9 6 6 6-6"/>',
 close:'<path d="m6 6 12 12M6 18 18 6"/>',
 settings:'<path d="m9 3 1-1h4l1 1 1 3 3 1 2 3v4l-2 3-3 1-1 3h-6l-1-3-3-1-2-3v-4l2-3 3-1 1-3Z"/><circle cx="12" cy="12" r="3"/>',
 user:'<circle cx="12" cy="8" r="4"/><path d="M4 21v-2a8 8 0 0 1 16 0v2"/>',
 clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 star:'<path d="m12 2 3 6.3 7 .9-5 4.9 1.2 6.9-6.2-3.3L5.8 21 7 14.1 2 9.2l7-.9L12 2Z"/>',
 target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 volume:'<path d="m11 4-6 5H2v6h3l6 5V4Zm4 4a6 6 0 0 1 0 8m3-11a10 10 0 0 1 0 14"/>'
};
const icons={};
Object.entries(paths).forEach(([name,path],i)=>{const color={flame:'#C77B3A',gem:'#8B71C7',heart:'#D67783'}[name]||'#365D51'; icons[name]=$fig.svgComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="${color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${path}</svg>`,{name:'Icon / '+name,x:3200+(i%8)*60,y:720+Math.floor(i/8)*60});});
$fig.get('3:16').set({constraints:{horizontal:'SCALE',vertical:'SCALE'}});
await $fig.done();
const icon=(name,size=24,opts={})=>$fig.instance(icons[name].node.id,{name:'icon/'+name,width:size,height:size,...opts});
const Nubi=(size,opts={})=>$fig.instance('3:15',{name:'Nubi / approved mascot',width:size,height:size,...opts});
const button=$fig.component({name:'Button / Primary',x:3200,y:980,layoutMode:'HORIZONTAL',width:342,height:56,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER',counterAxisAlignItems:'CENTER',itemSpacing:10,cornerRadius:28,fills:paint(C.mint),effects:[{...shadow,offset:{x:0,y:5},radius:12,color:rgba('#24664B24')}]},[T('Continue',16,'Bold',C.white).textProp('Label')]);
const secondary=$fig.component({name:'Button / Glass',x:3570,y:980,layoutMode:'HORIZONTAL',width:170,height:48,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER',counterAxisAlignItems:'CENTER',itemSpacing:10,cornerRadius:24,fills:solid('#FFFFFF99'),strokes:solid('#FFFFFF'),effects:glass},[T('View guide',14,'Bold').textProp('Label'),icon('chevron',16)]);
const chip=$fig.component({name:'Chip / Glass statistic',x:3200,y:1060,layoutMode:'HORIZONTAL',itemSpacing:8,counterAxisAlignItems:'CENTER',layoutSizingHorizontal:'HUG',layoutSizingVertical:'HUG',paddingLeft:15,paddingRight:15,paddingTop:11,paddingBottom:11,cornerRadius:24,fills:solid('#FFFFFF99'),strokes:solid('#FFFFFF'),effects:glass},[icon('flame',22).instanceSwapProp('Icon'),T('12',15,'Bold').textProp('Label')]);
const nav={};
['Active','Rest'].forEach((state,i)=>{nav[state]=$fig.component({name:'Navigation / '+state,x:3200+i*220,y:1150,layoutMode:'HORIZONTAL',width:184,height:52,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',paddingLeft:16,paddingRight:16,itemSpacing:14,counterAxisAlignItems:'CENTER',cornerRadius:18,fills:state==='Active'?solid('#D5EFDFC9'):[],strokes:state==='Active'?solid('#FFFFFFD9'):[]},[icon('book').instanceSwapProp('Icon'),T('Learn',16,state==='Active'?'Bold':'Medium').textProp('Label')]);});
const nodes={};
['Done','Current','Locked','Reward'].forEach((state,i)=>{const top=state==='Done'?'#BDE7CB':state==='Current'?'#D5C6F5':state==='Reward'?'#F6D99E':'#EDF1EE'; const bottom=state==='Done'?'#79B98F':state==='Current'?'#A58BCC':state==='Reward'?'#D9B26B':'#D4DED8'; nodes[state]=$fig.component({name:'Path node / '+state,x:3200+i*105,y:1260,width:84,height:88,fills:[]},[$fig.ellipse({name:'Raised base',x:4,y:14,width:76,height:68,fills:solid(bottom)}),$fig.ellipse({name:'Glass face',x:4,y:6,width:76,height:68,fills:gradient('#FFFFFFBD',top),strokes:solid('#FFFFFF'),strokeWeight:2,effects:[shadow]}),icon(state==='Done'?'check':state==='Current'?'play':state==='Reward'?'star':'lock',30,{x:27,y:25})]);});
const options={};
['Default','Selected'].forEach((state,i)=>{options[state]=$fig.component({name:'Answer / '+state,x:3200,y:1410+i*86,layoutMode:'HORIZONTAL',width:342,height:64,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',paddingLeft:16,paddingRight:16,itemSpacing:16,counterAxisAlignItems:'CENTER',cornerRadius:20,fills:state==='Selected'?paint(C.lilacSoft):solid('#FFFFFFA6'),strokes:state==='Selected'?paint(C.lilac):solid('#FFFFFF'),strokeWeight:state==='Selected'?2:1},[row('Key',[T('1',13,'Bold',C.muted).textProp('Key')],{width:30,height:30,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER',cornerRadius:10,fills:solid('#FFFFFFB3')}),T('Answer',15,'Medium',C.ink,{fontName:{family:'Roboto Mono',style:'Medium'}}).textProp('Label')]);});
const metric=$fig.component({name:'Metric / Lesson result',x:3200,y:1620,layoutMode:'VERTICAL',width:106,height:106,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER',counterAxisAlignItems:'CENTER',itemSpacing:6,cornerRadius:22,fills:solid('#FFFFFFA6'),strokes:solid('#FFFFFF'),effects:blur},[T('35',26,'Bold').textProp('Value'),T('XP earned',12,'Medium',C.muted).textProp('Label')]);
const days={};
['Done','Today','Future'].forEach((state,i)=>{days[state]=$fig.component({name:'Streak day / '+state,x:3200+i*70,y:1790,layoutMode:'VERTICAL',width:28,height:56,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',itemSpacing:8,counterAxisAlignItems:'CENTER'},[T('M',11,'Medium',C.muted).textProp('Label'),row('Day mark',[state==='Future'?T('·',14,'Bold',C.muted):icon('check',14)],{width:28,height:28,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER',cornerRadius:14,fills:state==='Today'?paint(C.mintSoft):state==='Done'?solid('#F2DEBD'):solid('#E7EEEA'),strokes:state==='Today'?paint(C.mint):[]})]);});
await $fig.done();
const B=(label,opts={})=>$fig.instance(button.node.id,{props:{Label:label},...opts});
const S=(label,opts={})=>$fig.instance(secondary.node.id,{props:{Label:label},...opts});
const stat=(name,label,opts={})=>$fig.instance(chip.node.id,{props:{Label:label,Icon:icons[name].node.id},...opts});
const Nav=(name,label,active=false)=>$fig.instance(nav[active?'Active':'Rest'].node.id,{props:{Label:label,Icon:icons[name].node.id}});
const node=(state,x,y,opts={})=>$fig.instance(nodes[state].node.id,{x,y,...opts});
const progress=(width,value,color=C.mint)=>$fig.frame({name:'Progress track',width,height:7,cornerRadius:4,fills:solid('#DCE7DF')},[$fig.rectangle({name:'Progress value',width:width*value,height:7,cornerRadius:4,fills:paint(color)})]);
const unit=(width,mobile=false)=>card('Unit 1 / First program and values',[row('Unit heading',[col('Unit title',[T('PYTHON · UNIT 1',11,'Bold',C.mint,{letterSpacing:{unit:'PERCENT',value:9}}),H(mobile?'First program\n& values':'First program & values',mobile?23:25)],{itemSpacing:6}),row('Unit guide',[icon('book',21)],{width:44,height:44,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER',cornerRadius:22,fills:solid('#FFFFFF9C'),strokes:solid('#FFFFFF')})],{layoutSizingHorizontal:'FILL',primaryAxisAlignItems:'SPACE_BETWEEN'}),...(!mobile?[T('Learn the little things that make great things.',13,'Regular',C.muted)]:[])],{width,layoutSizingHorizontal:'FIXED',paddingTop:20,paddingBottom:20,paddingLeft:24,paddingRight:24,fills:gradient('#E6F5EBC9','#CFE8DBCC'),itemSpacing:8});
const tabbar=()=>row('Floating liquid glass navigation',[col('Learn',[icon('book',23),T('Learn',10,'Bold')],{itemSpacing:4,counterAxisAlignItems:'CENTER',width:76,height:52,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER',cornerRadius:24,fills:solid('#D7ECDEBF')}),...['bolt','trophy','user'].map(n=>col('Tab / '+n,[icon(n,23),T({bolt:'Practice',trophy:'League',user:'You'}[n],10,'Medium',C.muted)],{itemSpacing:4,counterAxisAlignItems:'CENTER',width:72,height:52,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER'}))],{x:16,y:746,width:358,height:72,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'SPACE_BETWEEN',paddingLeft:10,paddingRight:10,itemSpacing:0,cornerRadius:36,fills:solid('#FFFFFF80'),strokes:solid('#FFFFFFEB'),strokeWeight:1.5,effects:glass});
const bg=(w,h)=>[$fig.ellipse({name:'Mint atmosphere',x:w*.4,y:-h*.25,width:w*.8,height:h*.8,fills:solid('#C6EDD66B'),effects:[{type:'LAYER_BLUR',visible:true,radius:80}]}),$fig.ellipse({name:'Lilac atmosphere',x:-w*.25,y:h*.4,width:w*.7,height:h*.65,fills:solid('#D8CBF273'),effects:[{type:'LAYER_BLUR',visible:true,radius:75}]})];
const curve=(d,w,h)=>$fig.svg(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><path d="${d}" fill="none" stroke="#C9D9CF" stroke-width="3" stroke-linecap="round" stroke-dasharray="5 10"/></svg>`,{name:'Winding learning path',x:0,y:0});
const desktop=$fig.frame({name:'01 · Desktop learning dashboard',x:0,y:100,width:1440,height:1024,cornerRadius:32,clipsContent:true,fills:gradient('#F3F7F0','#E8EFF0')},bg(1440,1024));
const sidebar=col('Glass sidebar',[
 row('FluffyCode identity',[row('Brand badge',[icon('code',25)],{width:42,height:42,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER',cornerRadius:15,fills:solid('#D4EBDD')}),H('fluffycode',25)],{itemSpacing:9,paddingLeft:2,paddingBottom:35}),
 Nav('book','Learn',true),Nav('bolt','Practice'),Nav('trophy','Leaderboard'),Nav('target','Quests'),Nav('user','Profile'),
 card('Tiny habit',[icon('star',28),H('Big dreams.\nTiny lessons.',21),T('Your future self\nwill thank you.',13,'Regular',C.muted)],{width:184,layoutSizingHorizontal:'FIXED',paddingTop:22,paddingBottom:22,paddingLeft:18,paddingRight:18,itemSpacing:12,fills:solid('#FFFFFF66')}),
 Nav('settings','Settings'),
 row('Learner account',[row('Avatar',[T('A',14,'Bold',C.mint)],{width:38,height:38,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER',cornerRadius:19,fills:paint(C.mintSoft)}),col('Learner',[T('Alex Morgan',14,'Bold'),T('Curious human',11,'Regular',C.muted)],{itemSpacing:0})],{paddingTop:12})
],{x:24,y:24,width:224,height:976,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',paddingTop:28,paddingBottom:24,paddingLeft:20,paddingRight:20,itemSpacing:10,cornerRadius:32,fills:solid('#FFFFFF6B'),strokes:solid('#FFFFFFCC'),strokeWeight:1,effects:glass});
desktop.append(sidebar);
desktop.append(row('Dashboard header',[col('Greeting',[T('GOOD TO SEE YOU, ALEX',11,'Bold',C.muted,{letterSpacing:{unit:'PERCENT',value:12}}),H('Your next little leap.',32)],{itemSpacing:6}),row('Learning status',[stat('flame','12'),stat('gem','480'),stat('heart','5'),row('Avatar',[T('A',15,'Bold',C.mint)],{width:44,height:44,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER',cornerRadius:22,fills:paint(C.mintSoft),strokes:solid('#FFFFFF')})],{itemSpacing:10})],{x:280,y:35,width:1136,layoutSizingHorizontal:'FIXED',primaryAxisAlignItems:'SPACE_BETWEEN'}));
const main=col('Learning content',[
 card('Welcome / Small steps',[
  row('Hero content',[col('Hero copy',[row('Course badge',[icon('code',16),T('YOUR PYTHON ERA',10,'Bold',C.mint,{letterSpacing:{unit:'PERCENT',value:8}})],{itemSpacing:8}),H('Small steps. Real code.',34),T('Five minutes today. A new possibility tomorrow.',14,'Regular',C.muted),S('Explore courses',{width:160})],{itemSpacing:12}),$fig.frame({name:'Nubi welcome',width:194,height:180,fills:[]},[Nubi(208,{x:-7,y:-15})])],{layoutSizingHorizontal:'FILL',primaryAxisAlignItems:'SPACE_BETWEEN'})
 ],{width:808,layoutSizingHorizontal:'FIXED',paddingTop:20,paddingBottom:20,paddingLeft:28,paddingRight:16,fills:gradient('#EBE6F7BA','#DAF0E2BA')}),
 row('Learning path section title',[H('Your learning path',23),T('2 of 5 lessons complete',12,'Medium',C.muted)],{layoutSizingHorizontal:'FILL',primaryAxisAlignItems:'SPACE_BETWEEN',paddingTop:10}),
 unit(808),
 $fig.frame({name:'Lesson path / First program',width:808,height:444,fills:[]},[
  curve('M258 40 C140 45 145 135 249 145 S413 245 284 255 S165 350 277 376',808,444),
  node('Done',216,0),T('Run your first line',12,'Medium',C.muted,{x:322,y:32}),
  node('Done',132,101),T('Values & types',12,'Medium',C.muted,{x:24,y:134}),
  $fig.ellipse({name:'Current node halo',x:231,y:201,width:106,height:100,fills:solid('#DCD0F04D'),strokes:solid('#C3B0E4A6'),strokeWeight:1}),
  node('Current',242,206,{name:'Start current lesson'}),
  card('Current lesson callout',[T('UP NEXT',10,'Bold',C.lilac,{letterSpacing:{unit:'PERCENT',value:8}}),H('Give values a name',20),T('Named values & formatted output',11,'Regular',C.muted),B('Start lesson · +15 XP',{width:225,height:44})],{x:362,y:185,width:273,layoutSizingHorizontal:'FIXED',paddingTop:18,paddingBottom:18,paddingLeft:24,paddingRight:24,itemSpacing:8,fills:solid('#FFFFFFBA'),effects:glass}),
  node('Locked',144,310),T('Practice your skills',12,'Medium',C.muted,{x:12,y:346}),
  node('Reward',302,355),T('Unit challenge',12,'Medium',C.muted,{x:412,y:393}),
  col('Path encouragement',[icon('star',25),T('Every expert started\nwith a first line.',13,'Medium',C.muted)],{x:572,y:45,itemSpacing:10,width:180,layoutSizingHorizontal:'FIXED'})
 ])
],{x:280,y:132,width:808,layoutSizingHorizontal:'FIXED',itemSpacing:18});
desktop.append(main);
const quest=(name,description,value,amount)=>col(name,[row(name+' heading',[T(description,13,'Medium'),T(amount,12,'Bold',C.muted)],{layoutSizingHorizontal:'FILL',primaryAxisAlignItems:'SPACE_BETWEEN'}),progress(256,value)],{layoutSizingHorizontal:'FILL',itemSpacing:10});
desktop.append(col('Progress rail',[
 card('Streak card',[row('Streak heading',[icon('flame',30),T('KEEP THE SPARK',10,'Bold',C.orange,{letterSpacing:{unit:'PERCENT',value:8}})],{itemSpacing:10}),H('12 day streak',29),T('A little consistency goes a long way.',12,'Regular',C.muted),row('This week',['M','T','W','T','F','S','S'].map((d,i)=>$fig.instance(days[i<4?'Done':i===4?'Today':'Future'].node.id,{props:{Label:d}})),{itemSpacing:10})],{width:304,layoutSizingHorizontal:'FIXED',itemSpacing:14,fills:gradient('#FFF7E7BA','#FFFFFF8C')}),
 card('Daily quests',[row('Quest heading',[H('Daily quests',20),T('View all',12,'Bold',C.mint)],{layoutSizingHorizontal:'FILL',primaryAxisAlignItems:'SPACE_BETWEEN'}),quest('Quest / XP','Earn 30 XP',.67,'20 / 30'),quest('Quest / Lessons','Complete 3 lessons',.67,'2 / 3'),quest('Quest / Accuracy','Get 5 in a row',.6,'3 / 5'),row('Reward',[icon('gem',18),T('A little effort. 20 gems.',11,'Medium',C.muted)],{paddingTop:4,itemSpacing:7})],{width:304,layoutSizingHorizontal:'FIXED',itemSpacing:24}),
 card('League card',[row('League title',[row('Trophy emblem',[icon('trophy',28)],{width:54,height:54,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER',cornerRadius:20,fills:paint(C.lilacSoft)}),col('League name',[H('Pearl league',20),T('3 days left this week',11,'Regular',C.muted)],{itemSpacing:4})],{itemSpacing:12}),row('Rank',[H('#4',29),col('Rank detail',[T('You’re moving up!',13,'Bold'),T('60 XP to the top three',11,'Regular',C.muted)],{itemSpacing:3})],{itemSpacing:16}),S('View leaderboard',{width:256})],{width:304,layoutSizingHorizontal:'FIXED',itemSpacing:20}),
 T('A small step is still a step.',12,'Medium',C.muted,{textAlignHorizontal:'CENTER',width:304})
],{x:1112,y:132,width:304,layoutSizingHorizontal:'FIXED',itemSpacing:20}));

// Mobile screens are top-level frames, usable directly in Present mode.
const mobile=(name,x)=>$fig.frame({name,x,y:1300,width:390,height:844,cornerRadius:36,clipsContent:true,fills:gradient('#F3F7F0','#E9EEF2')},bg(390,844));
const status=()=>row('System status',[T('9:41',14,'Bold'),row('Signal and battery',[T('•••',13,'Bold'),$fig.svg('<svg xmlns="http://www.w3.org/2000/svg" width="27" height="14" viewBox="0 0 27 14"><rect x="1" y="2" width="22" height="10" rx="3" fill="none" stroke="#203C36"/><rect x="3" y="4" width="18" height="6" rx="1" fill="#203C36"/><path d="M25 5v4" stroke="#203C36" stroke-width="2"/></svg>')],{itemSpacing:7})],{x:28,y:15,width:334,layoutSizingHorizontal:'FIXED',primaryAxisAlignItems:'SPACE_BETWEEN'});
const learn=mobile('02 · Mobile / Learn',0);
learn.append(status());
learn.append(row('Course and streak',[S('Python',{width:125,height:42}),stat('flame','12'),stat('gem','480')],{x:24,y:60,width:342,layoutSizingHorizontal:'FIXED',primaryAxisAlignItems:'SPACE_BETWEEN',itemSpacing:8}));
learn.append(col('Mobile learning header',[H('Your next little leap.',27),T('Little lessons. Limitless possibilities.',13,'Regular',C.muted),unit(342,true)],{x:24,y:126,width:342,layoutSizingHorizontal:'FIXED',itemSpacing:12}));
const mobileStart=node('Current',181,151,{name:'Start lesson / mobile'});
learn.append($fig.frame({name:'Mobile winding learning path',x:24,y:314,width:342,height:410,fills:[]},[
 curve('M170 30 C245 45 271 92 200 124 S98 193 190 236 S257 317 156 360',342,410),
 node('Done',129,0),T('Values & types',11,'Medium',C.muted,{x:17,y:31}),
 row('Start badge',[T('LET’S CODE',10,'Bold',C.lilac,{letterSpacing:{unit:'PERCENT',value:5}})],{x:174,y:104,paddingLeft:13,paddingRight:13,paddingTop:7,paddingBottom:7,cornerRadius:13,fills:solid('#FFFFFFC9'),strokes:solid('#FFFFFF'),effects:[shadow]}),
 mobileStart,
 col('Current lesson label',[H('Give values\na name',19),T('3 min · +15 XP',11,'Medium',C.muted)],{x:12,y:159,itemSpacing:8}),
 node('Locked',88,264),Nubi(155,{x:204,y:252}),
 T('Practice makes progress',11,'Medium',C.muted,{x:12,y:364})
]));
learn.append(tabbar());
learn.append($fig.rectangle({name:'Home indicator',x:130,y:830,width:130,height:4,cornerRadius:2,fills:solid('#294339')}));
const lesson=mobile('03 · Mobile / Python lesson',440);
lesson.append(status());
const close=row('Exit lesson',[icon('close',22)],{width:40,height:40,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER',cornerRadius:20,fills:solid('#FFFFFF8C'),strokes:solid('#FFFFFF')});
lesson.append(row('Lesson progress',[close,progress(204,.6),row('Hearts',[icon('heart',22),T('5',14,'Bold')],{itemSpacing:5})],{x:24,y:60,width:342,layoutSizingHorizontal:'FIXED',primaryAxisAlignItems:'SPACE_BETWEEN'}));
lesson.append(col('Exercise',[
 row('Exercise metadata',[T('UNIT 1 · LESSON 3',10,'Bold',C.mint,{letterSpacing:{unit:'PERCENT',value:8}}),T('3 / 5',12,'Medium',C.muted)],{layoutSizingHorizontal:'FILL',primaryAxisAlignItems:'SPACE_BETWEEN'}),
 H('Say hello to\nformatted strings.',29),
 T('What will this code print?',15,'Medium',C.muted),
 col('Code sample',[row('Code language',[T('PYTHON',10,'Bold',C.muted,{letterSpacing:{unit:'PERCENT',value:8}}),icon('code',18)],{layoutSizingHorizontal:'FILL',primaryAxisAlignItems:'SPACE_BETWEEN'}),T('name = "Nubi"',16,'Medium',C.ink,{fontName:{family:'Roboto Mono',style:'Medium'}}),T('print(f"Hi, {name}!")',16,'Medium',C.mint,{fontName:{family:'Roboto Mono',style:'Medium'}})],{width:342,layoutSizingHorizontal:'FIXED',paddingTop:20,paddingBottom:24,paddingLeft:20,paddingRight:20,itemSpacing:12,cornerRadius:24,fills:solid('#FFFFFFB3'),strokes:solid('#FFFFFF'),effects:blur}),
 col('Answer options',[
  $fig.instance(options.Default.node.id,{props:{Key:'1',Label:'Hi, name!'}}),
  $fig.instance(options.Selected.node.id,{props:{Key:'2',Label:'Hi, Nubi!'}}),
  $fig.instance(options.Default.node.id,{props:{Key:'3',Label:'Hi, {name}!'}})
 ],{itemSpacing:12}),
 row('Hint',[row('Hint spark',[icon('star',20)],{width:34,height:34,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER',cornerRadius:12,fills:paint(C.lilacSoft)}),T('Look inside the curly braces.',12,'Medium',C.muted)],{itemSpacing:10,paddingTop:3})
],{x:24,y:128,width:342,layoutSizingHorizontal:'FIXED',itemSpacing:18}));
const checkButton=B('Check answer',{x:24,y:740,width:342});
lesson.append(checkButton);
lesson.append(T('Take your time. You’re learning.',11,'Regular',C.muted,{x:24,y:809,width:342,textAlignHorizontal:'CENTER'}));
lesson.append($fig.rectangle({name:'Home indicator',x:130,y:835,width:130,height:4,cornerRadius:2,fills:solid('#294339')}));
const success=mobile('04 · Mobile / Lesson complete',880);
success.append(status());
success.append(row('Completion header',[icon('close',22),T('A LITTLE WIN',11,'Bold',C.muted,{letterSpacing:{unit:'PERCENT',value:10}}),icon('volume',22)],{x:28,y:65,width:334,layoutSizingHorizontal:'FIXED',primaryAxisAlignItems:'SPACE_BETWEEN'}));
success.append($fig.ellipse({name:'Celebration halo',x:66,y:143,width:258,height:258,fills:gradient('#E6DAF780','#C8EBD666'),strokes:solid('#FFFFFFCC'),strokeWeight:2}));
success.append(Nubi(310,{x:40,y:101}));
success.append(icon('star',24,{x:66,y:184}));success.append(icon('star',18,{x:308,y:273}));success.append(icon('gem',20,{x:303,y:162}));
success.append(col('Success story',[T('LESSON COMPLETE',11,'Bold',C.mint,{letterSpacing:{unit:'PERCENT',value:12}}),H('Look at you grow.',31),T('You gave values a name.\nThat’s one more thing you can do.',14,'Regular',C.muted,{textAlignHorizontal:'CENTER',width:342}),row('Lesson results',[
 $fig.instance(metric.node.id,{props:{Value:'+15',Label:'XP earned'}}),$fig.instance(metric.node.id,{props:{Value:'100%',Label:'Accuracy'}}),$fig.instance(metric.node.id,{props:{Value:'2:48',Label:'Minutes'}})
],{itemSpacing:12}),card('Streak celebration',[row('Streak message',[icon('flame',29),col('Streak copy',[H('13 days of showing up.',18),T('Your streak is looking good.',12,'Regular',C.muted)],{itemSpacing:3})],{itemSpacing:12})],{width:342,layoutSizingHorizontal:'FIXED',paddingTop:18,paddingBottom:18,paddingLeft:18,paddingRight:18,fills:gradient('#FBEDD5A6','#FFFFFF8C')})],{x:24,y:402,width:342,layoutSizingHorizontal:'FIXED',itemSpacing:13,counterAxisAlignItems:'CENTER'}));
const continueButton=B('Keep the momentum',{x:24,y:740,width:342});
success.append(continueButton);success.append(T('Back to your path',12,'Bold',C.mint,{x:24,y:808,width:342,textAlignHorizontal:'CENTER'}));
success.append($fig.rectangle({name:'Home indicator',x:130,y:835,width:130,height:4,cornerRadius:2,fills:solid('#294339')}));

// Presentation labels are outside application frames.
$fig.autoLayout({name:'Desktop presentation heading',x:0,y:0,layoutMode:'VERTICAL',itemSpacing:8},[H('fluffycode / a softer way to learn.',34),T('01  LEARNING DASHBOARD    ·    LIQUID GLASS EXPLORATION',12,'Medium',C.muted,{letterSpacing:{unit:'PERCENT',value:8}})]);
$fig.autoLayout({name:'Mobile presentation heading',x:0,y:1190,layoutMode:'VERTICAL',itemSpacing:8},[H('Small lessons. A lovely little ritual.',30),T('02  LEARN    →    03  TRY IT    →    04  CELEBRATE',12,'Medium',C.muted,{letterSpacing:{unit:'PERCENT',value:8}})]);
await $fig.done();
// Prototype links are a raw API fallback because $fig does not author reactions.
const link=async(from,to)=>{await from.setReactionsAsync([{trigger:{type:'ON_CLICK'},actions:[{type:'NODE',destinationId:to.id,navigation:'NAVIGATE',transition:{type:'DISSOLVE',easing:{type:'EASE_OUT'},duration:.25},preserveScrollPosition:false}]}]);};
await link(mobileStart.node,lesson.node);await link(checkButton.node,success.node);await link(continueButton.node,learn.node);await link(close.node,learn.node);
const desktopStart=desktop.node.query('INSTANCE[name="Start current lesson"]').first();if(desktopStart)await link(desktopStart,lesson.node);
const desktopCTA=desktop.node.query('FRAME[name="Current lesson callout"]').first().query('INSTANCE').first();await link(desktopCTA,lesson.node);
const screens=[desktop.node,learn.node,lesson.node,success.node];
return {screens:screens.map(n=>({id:n.id,name:n.name,width:n.width,height:n.height})),components:{button:button.node.id,secondary:secondary.node.id,chip:chip.node.id},prototype:'Mobile lesson node → selected answer → lesson complete → learning path',fonts:['Nunito','DM Sans','Roboto Mono'],glassStyle:blur.id};
