// Revision 2: simplify the existing editable Figma file toward Duolingo.
// Run after build-template.js in the same file. No new library or raster assets.
const V = name => $fig.getVar('VariableID:3:' + ({ink:3,muted:4,mint:5,mintSoft:6,lilac:7,lilacSoft:8,line:9,paper:10,white:11,orange:12}[name]));
const changes={ink:'#4B4B4B',muted:'#777777',mint:'#58CC02',mintSoft:'#DFF4D2',lilac:'#1899D6',lilacSoft:'#DDF4FF',line:'#E5E5E5',paper:'#FFFFFF',white:'#FFFFFF',orange:'#E58200'};
for(const [name,value] of Object.entries(changes))V(name).value('Light',value);
$fig.getVar('VariableID:3:13').value('Light',16);
const C=Object.fromEntries(Object.keys(changes).map(k=>[k,V(k)]));
const p=v=>[{type:'SOLID',color:v}];
const s=v=>[figma.util.solidPaint(v)];
const rgb=figma.util.rgb;
const t=(text,size=16,weight='Bold',color=C.ink,opts={})=>$fig.text({name:text.slice(0,45),characters:text,fontName:{family:'Nunito',style:weight},fontSize:size,lineHeight:{unit:'PERCENT',value:130},fills:p(color),...opts});
const row=(name,children,opts={})=>$fig.autoLayout({name,layoutMode:'HORIZONTAL',counterAxisAlignItems:'CENTER',itemSpacing:12,fills:[],...opts},children);
const col=(name,children,opts={})=>$fig.autoLayout({name,layoutMode:'VERTICAL',itemSpacing:12,fills:[],...opts},children);
const IDs={code:'4:7',book:'4:10',bolt:'4:13',trophy:'4:16',heart:'4:19',flame:'4:22',gem:'4:25',check:'4:28',play:'4:31',lock:'4:35',chevron:'4:38',down:'4:41',close:'4:44',settings:'4:48',user:'4:52',clock:'4:56',star:'4:59',target:'4:64',volume:'4:67'};
const ic=(name,size=24,opts={})=>$fig.instance(IDs[name],{name:'icon/'+name,width:size,height:size,...opts});
const mascot=(size,opts={})=>$fig.instance('3:15',{name:'Nubi / approved mascot',width:size,height:size,...opts});
// Preserve main component IDs and restyle their children as one coherent system.
const page=figma.currentPage;
for(const [name,id] of Object.entries(IDs)){
 const n=await figma.getNodeByIdAsync(id);
 const color={code:'#58CC02',flame:'#FF9600',gem:'#1CB0F6',heart:'#FF4B4B',trophy:'#E5A600'}[name]||'#777777';
 n.query('VECTOR').forEach(v=>{
  if(Array.isArray(v.strokes)&&v.strokes.length)$fig.get(v.id).set({strokes:s(color),strokeWeight:2.2});
 });
}
const primary=await figma.getNodeByIdAsync('4:68');
$fig.get(primary.id).set({name:'Button / Primary',cornerRadius:14,fills:s('#46A302'),effects:[{type:'DROP_SHADOW',visible:true,color:figma.util.rgba('#348000'),offset:{x:0,y:4},radius:0,spread:0,blendMode:'NORMAL'}]});
primary.query('TEXT').forEach(n=>$fig.get(n.id).set({fontName:{family:'Nunito',style:'ExtraBold'},fontSize:19,letterSpacing:{unit:'PERCENT',value:4},fills:p(C.white)}));
const secondary=await figma.getNodeByIdAsync('4:70');
$fig.get(secondary.id).set({name:'Button / Outline',cornerRadius:14,fills:p(C.white),strokes:p(C.line),strokeWeight:2,effects:[]});
secondary.query('TEXT').forEach(n=>$fig.get(n.id).set({fontName:{family:'Nunito',style:'ExtraBold'},fontSize:14,fills:p(C.ink)}));
const chip=await figma.getNodeByIdAsync('4:74');
$fig.get(chip.id).set({name:'Statistic / Inline',fills:[],strokes:[],effects:[],cornerRadius:0,paddingLeft:0,paddingRight:0,paddingTop:0,paddingBottom:0,itemSpacing:7});
chip.query('TEXT').forEach(n=>$fig.get(n.id).set({fontName:{family:'Nunito',style:'ExtraBold'},fontSize:17}));
for(const [state,id] of [['Active','4:78'],['Rest','4:82']]){
 const n=await figma.getNodeByIdAsync(id);
 $fig.get(id).set({name:'Navigation / '+state,width:208,height:56,cornerRadius:12,fills:state==='Active'?p(C.mintSoft):[],strokes:state==='Active'?s('#A5DF83'):[],strokeWeight:2,effects:[],paddingLeft:18,paddingRight:18,itemSpacing:16});
 n.query('TEXT').forEach(v=>$fig.get(v.id).set({fontName:{family:'Nunito',style:'ExtraBold'},fontSize:15,letterSpacing:{unit:'PERCENT',value:4}}));
}
for(const [state,id] of [['Done','4:86'],['Current','4:91'],['Locked','4:96'],['Reward','4:102']]){
 const n=await figma.getNodeByIdAsync(id);
 $fig.get(id).set({name:'Lesson node / '+state,fills:[],effects:[]});
 const base=n.query('ELLIPSE[name="Raised base"]').first();
 const face=n.query('ELLIPSE[name="Glass face"]').first();
 $fig.get(base.id).set({name:'Raised base',fills:s(state==='Done'||state==='Current'?'#46A302':'#CECECE'),effects:[],strokes:[]});
 $fig.get(face.id).set({name:'Solid face',fills:state==='Done'||state==='Current'?p(C.mint):s('#E5E5E5'),strokes:[],effects:[]});
 const slot=n.query('INSTANCE').first();
 $fig.get(slot.id).set({width:30,height:30,x:27,y:25});
}
for(const [state,id] of [['Default','4:107'],['Selected','4:111']]){
 const n=await figma.getNodeByIdAsync(id);
 $fig.get(id).set({name:'Answer / '+state,cornerRadius:12,fills:state==='Selected'?p(C.lilacSoft):p(C.white),strokes:state==='Selected'?s('#84D8FF'):p(C.line),strokeWeight:2,effects:[]});
 n.query('FRAME').forEach(v=>$fig.get(v.id).set({fills:[],strokes:p(C.line),strokeWeight:1,cornerRadius:8}));
 n.query('TEXT').forEach(v=>$fig.get(v.id).set({fills:p(C.ink)}));
}
const metric=await figma.getNodeByIdAsync('4:115');
$fig.get(metric.id).set({name:'Metric / Lesson result',cornerRadius:14,fills:p(C.white),strokes:p(C.line),strokeWeight:2,effects:[],itemSpacing:6});
metric.query('TEXT').forEach(n=>$fig.get(n.id).set({fontName:{family:'Nunito',style:'ExtraBold'},fills:p(C.ink)}));
// New small reusable pieces belong to the screen, rather than detached copies.
const circleIcon=(name,path,color)=>$fig.svgComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="${color}">${path}</svg>`,{name:'Lesson icon / '+name,x:3800,y:1260});
const whiteStar=circleIcon('Star','<path d="m12 2 3 6.3 7 .9-5 4.9 1.2 6.9-6.2-3.3L5.8 21 7 14.1 2 9.2l7-.9L12 2Z"/>','#FFFFFF');
const grayStar=circleIcon('Locked star','<path d="m12 2 3 6.3 7 .9-5 4.9 1.2 6.9-6.2-3.3L5.8 21 7 14.1 2 9.2l7-.9L12 2Z"/>','#AFAFAF');
const whiteCheck=$fig.svgComponent('<svg xmlns="http://www.w3.org/2000/svg" width="30" height="30" viewBox="0 0 24 24" fill="none"><path d="m5 12 4 4L19 6" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',{name:'Lesson icon / Completed',x:3860,y:1260});
const whiteBook=$fig.svgComponent('<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#245900" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h6a3 3 0 0 1 3 3v14a4 4 0 0 0-4-2H4V4Zm16 0h-4a3 3 0 0 0-3 3v14a4 4 0 0 1 4-2h3V4Z"/></svg>',{name:'Unit / Guidebook icon',x:3920,y:1260});
await $fig.done();
for(const [id,ref] of [['4:86',whiteCheck.node.id],['4:91',whiteStar.node.id],['4:102',grayStar.node.id]]){
 const n=await figma.getNodeByIdAsync(id);const slot=n.query('INSTANCE').first();
 // A component swap is a raw API operation not exposed through the builder.
 slot.swapComponent(await figma.getNodeByIdAsync(ref));
}
const B=(label,opts={})=>$fig.instance('4:68',{props:{Label:label},...opts});
const S=(label,opts={})=>$fig.instance('4:70',{props:{Label:label},...opts});
const stat=(name,label,opts={})=>$fig.instance('4:74',{props:{Label:label,Icon:IDs[name]},...opts});
const Nav=(name,label,active=false)=>$fig.instance(active?'4:78':'4:82',{props:{Label:label,Icon:IDs[name]}});
const node=(state,x,y,opts={})=>$fig.instance({Done:'4:86',Current:'4:91',Locked:'4:96',Reward:'4:102'}[state],{name:'Lesson / '+state,x,y,...opts});
const progress=(width,value)=>$fig.frame({name:'Progress',width,height:14,cornerRadius:7,fills:p(C.line)},[$fig.rectangle({name:'Completed progress',width:width*value,height:14,cornerRadius:7,fills:p(C.mint)})]);
const panel=(name,children,opts={})=>col(name,children,{paddingTop:24,paddingBottom:24,paddingLeft:24,paddingRight:24,cornerRadius:16,fills:p(C.white),strokes:p(C.line),strokeWeight:2,itemSpacing:20,...opts});
const unit=(width,mobile=false)=>row('Unit header',[
 col('Unit title',[t('SECTION 1, UNIT 1',mobile?12:14,'ExtraBold',rgb('#245900')),t('First program & values',mobile?20:24,'ExtraBold',rgb('#245900'))],{itemSpacing:6}),
 row('Guidebook',[$fig.instance(whiteBook.node.id,{width:24,height:24}),...(mobile?[]:[t('GUIDEBOOK',13,'ExtraBold',rgb('#245900'))])],{paddingLeft:mobile?12:16,paddingRight:mobile?12:16,paddingTop:12,paddingBottom:12,cornerRadius:12,strokes:s('#46A302'),strokeWeight:2})
],{width,height:mobile?100:104,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'SPACE_BETWEEN',paddingLeft:mobile?18:24,paddingRight:mobile?16:24,cornerRadius:14,fills:p(C.mint),itemSpacing:8});
const start=(x,y)=>row('Start lesson callout',[t('START',15,'ExtraBold',rgb('#3A8500'))],{x,y,width:94,height:42,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER',cornerRadius:12,fills:p(C.white),strokes:p(C.line),strokeWeight:2});
const ring=(x,y)=>$fig.ellipse({name:'Current lesson progress ring',x,y,width:102,height:102,fills:[],strokes:p(C.line),strokeWeight:7});
const status=()=>row('System status',[t('9:41',14,'ExtraBold'),row('Connectivity',[t('•••',13,'ExtraBold'),$fig.svg('<svg xmlns="http://www.w3.org/2000/svg" width="27" height="14" viewBox="0 0 27 14"><rect x="1" y="2" width="22" height="10" rx="3" fill="none" stroke="#4B4B4B"/><rect x="3" y="4" width="18" height="6" rx="1" fill="#4B4B4B"/><path d="M25 5v4" stroke="#4B4B4B" stroke-width="2"/></svg>')],{itemSpacing:7})],{x:24,y:14,width:342,layoutSizingHorizontal:'FIXED',primaryAxisAlignItems:'SPACE_BETWEEN'});
const home=()=> $fig.rectangle({name:'Home indicator',x:130,y:832,width:130,height:4,cornerRadius:2,fills:s('#4B4B4B')});
const screens={};
for(const id of ['4:132','4:354','4:436','4:492']){
 const n=await figma.getNodeByIdAsync(id);screens[id]=n;
 n.children.forEach(c=>$fig.get(c.id).remove());
 $fig.get(id).set({fills:p(C.white),cornerRadius:0,strokes:[],effects:[]});
}
const desktop=$fig.get('4:132');
desktop.append($fig.rectangle({name:'Navigation divider',x:239,y:0,width:2,height:1024,fills:p(C.line)}));
desktop.append(col('Fixed navigation',[
 t('fluffycode',30,'ExtraBold',rgb('#46A302'),{name:'FluffyCode identity'}),
 col('Navigation',[Nav('book','LEARN',true),Nav('bolt','PRACTICE'),Nav('trophy','LEADERBOARDS'),Nav('target','QUESTS'),Nav('user','PROFILE'),Nav('settings','SETTINGS')],{itemSpacing:12,paddingTop:32})
],{x:16,y:32,width:208,layoutSizingHorizontal:'FIXED',itemSpacing:16,paddingTop:0,paddingLeft:0}));
desktop.append(unit(700).set({x:300,y:32}));
const desktopCurrent=node('Current',176,228,{name:'Start lesson / desktop'});
desktop.append($fig.frame({name:'Learning path',x:300,y:180,width:700,height:770,fills:[]},[
 node('Done',306,0),node('Done',234,108),ring(167,217),start(171,165),desktopCurrent,
 mascot(205,{x:365,y:210}),
 node('Locked',234,348),node('Reward',306,464),node('Locked',378,580),
 row('Next unit divider',[$fig.rectangle({width:130,height:2,fills:p(C.line)}),t('Unit 2 · Decisions & loops',15,'Bold',C.muted),$fig.rectangle({width:130,height:2,fills:p(C.line)})],{x:68,y:727,itemSpacing:20})
]));
desktop.append(row('Learning stats',[stat('code','Python'),stat('flame','12'),stat('gem','480'),stat('heart','5')],{x:1060,y:50,width:326,layoutSizingHorizontal:'FIXED',primaryAxisAlignItems:'SPACE_BETWEEN',itemSpacing:12}));
const quest=(name,value,text)=>col('Quest / '+name,[row('Quest label',[t(name,16,'Bold'),t(text,13,'Bold',C.muted)],{layoutSizingHorizontal:'FILL',primaryAxisAlignItems:'SPACE_BETWEEN'}),progress(276,value)],{itemSpacing:10,layoutSizingHorizontal:'FILL'});
desktop.append(col('Progress panels',[
 panel('League',[row('League heading',[t('Pearl League',22,'ExtraBold'),ic('trophy',28)],{width:276,layoutSizingHorizontal:'FIXED',primaryAxisAlignItems:'SPACE_BETWEEN'}),row('League position',[t('#4',36,'ExtraBold'),col('League detail',[t('You’re in the top five',15,'ExtraBold'),t('60 XP to promotion',14,'Bold',C.muted)],{itemSpacing:4})],{itemSpacing:16}),S('VIEW LEAGUE',{width:276})],{width:324,layoutSizingHorizontal:'FIXED'}),
 panel('Daily quests',[row('Daily quest heading',[t('Daily quests',22,'ExtraBold'),t('VIEW ALL',12,'ExtraBold',rgb('#1899D6'))],{width:276,layoutSizingHorizontal:'FIXED',primaryAxisAlignItems:'SPACE_BETWEEN'}),quest('Earn 30 XP',.67,'20 / 30'),quest('Complete 3 lessons',.67,'2 / 3'),quest('Get 5 in a row',.6,'3 / 5')],{width:324,layoutSizingHorizontal:'FIXED',itemSpacing:24})
],{x:1060,y:112,width:324,layoutSizingHorizontal:'FIXED',itemSpacing:24}));

const learn=$fig.get('4:354');learn.append(status());
learn.append(row('Course and stats',[row('Course selector',[ic('code',25),ic('down',16)],{itemSpacing:5}),stat('flame','12'),stat('gem','480'),stat('heart','5')],{x:24,y:57,width:342,layoutSizingHorizontal:'FIXED',primaryAxisAlignItems:'SPACE_BETWEEN',itemSpacing:12}));
learn.append(unit(358,true).set({x:16,y:110}));
const mobileCurrent=node('Current',74,212,{name:'Start lesson / mobile'});
learn.append($fig.frame({name:'Learning path',x:16,y:234,width:358,height:504,fills:[]},[
 node('Done',146,0),node('Done',90,100),ring(65,201),start(69,154),mobileCurrent,
 mascot(155,{x:201,y:176}),node('Locked',138,320),node('Reward',202,420)
]));
learn.append(row('Bottom navigation',[
 row('Learn tab',[ic('book',27)],{width:64,height:48,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER',cornerRadius:12,fills:p(C.mintSoft),strokes:s('#A5DF83'),strokeWeight:2}),
 ...['bolt','trophy','user'].map(name=>row('Tab / '+name,[ic(name,27)],{width:64,height:48,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER'}))
],{x:0,y:752,width:390,height:70,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'SPACE_BETWEEN',paddingLeft:24,paddingRight:24,fills:p(C.white)}));
learn.append($fig.rectangle({name:'Bottom navigation divider',x:0,y:750,width:390,height:2,fills:p(C.line)}));learn.append(home());

const lesson=$fig.get('4:436');lesson.append(status());
const exit=row('Exit lesson',[ic('close',25)],{width:36,height:40,layoutSizingHorizontal:'FIXED',layoutSizingVertical:'FIXED',primaryAxisAlignItems:'CENTER'});
lesson.append(row('Lesson progress',[exit,progress(218,.6),row('Lives',[ic('heart',23),t('5',16,'ExtraBold')],{itemSpacing:6})],{x:20,y:57,width:350,layoutSizingHorizontal:'FIXED',primaryAxisAlignItems:'SPACE_BETWEEN',itemSpacing:12}));
lesson.append(col('Question',[
 t('What does this code print?',26,'ExtraBold',C.ink,{width:342}),
 col('Python code',[t('Python',13,'ExtraBold',C.muted),t('name = "Nubi"',16,'Medium',C.ink,{fontName:{family:'Roboto Mono',style:'Medium'}}),t('print(f"Hi, {name}!")',16,'Medium',C.ink,{fontName:{family:'Roboto Mono',style:'Medium'}})],{width:342,layoutSizingHorizontal:'FIXED',paddingTop:20,paddingBottom:24,paddingLeft:20,paddingRight:20,itemSpacing:14,cornerRadius:12,fills:s('#F7F7F7'),strokes:p(C.line),strokeWeight:2}),
 col('Answer options',[
  $fig.instance('4:107',{props:{Key:'1',Label:'Hi, name!'}}),
  $fig.instance('4:111',{props:{Key:'2',Label:'Hi, Nubi!'}}),
  $fig.instance('4:107',{props:{Key:'3',Label:'Hi, {name}!'}})
 ],{itemSpacing:12})
],{x:24,y:143,width:342,layoutSizingHorizontal:'FIXED',itemSpacing:28}));
lesson.append($fig.rectangle({name:'Footer divider',x:0,y:716,width:390,height:2,fills:p(C.line)}));
const check=B('CHECK',{x:24,y:742,width:342});lesson.append(check);lesson.append(home());

const success=$fig.get('4:492');success.append(status());
success.append(mascot(260,{x:65,y:135}));
success.append(col('Lesson complete',[
 t('Lesson complete!',30,'ExtraBold',rgb('#3A8500'),{width:342,textAlignHorizontal:'CENTER'}),
 t('You earned 15 XP.',17,'Bold',C.muted,{width:342,textAlignHorizontal:'CENTER'}),
 row('Results',[
  $fig.instance('4:115',{props:{Value:'+15',Label:'TOTAL XP'}}),
  $fig.instance('4:115',{props:{Value:'100%',Label:'ACCURACY'}}),
  $fig.instance('4:115',{props:{Value:'2:48',Label:'TIME'}})
 ],{itemSpacing:12,paddingTop:20})
],{x:24,y:405,width:342,layoutSizingHorizontal:'FIXED',itemSpacing:12,counterAxisAlignItems:'CENTER'}));
success.append($fig.rectangle({name:'Footer divider',x:0,y:716,width:390,height:2,fills:p(C.line)}));
const keep=B('CONTINUE',{x:24,y:742,width:342});success.append(keep);success.append(home());
// Clear presentation slogans outside the product and rename the current direction.
page.query('FRAME[name="Desktop presentation heading"]').forEach(n=>$fig.get(n.id).remove());
page.query('FRAME[name="Mobile presentation heading"]').forEach(n=>$fig.get(n.id).remove());
$fig.get('0:1').set({name:'FluffyCode · Learning UI'});
await $fig.done();
const link=async(from,to)=>from.setReactionsAsync([{trigger:{type:'ON_CLICK'},actions:[{type:'NODE',destinationId:to,navigation:'NAVIGATE',transition:{type:'DISSOLVE',easing:{type:'EASE_OUT'},duration:.2},preserveScrollPosition:false}]}]);
await link(desktopCurrent.node,'4:436');await link(mobileCurrent.node,'4:436');await link(check.node,'4:492');await link(keep.node,'4:354');await link(exit.node,'4:354');
return {screens:Object.values(screens).map(n=>({id:n.id,name:n.name,width:n.width,height:n.height,children:n.children.length})),style:'White surfaces, neutral text, green lessons and actions, functional status colors',prototype:'Start → Python question → Lesson complete → Learn'};
