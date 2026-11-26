const paths={
code:'<path d="m8 7-5 5 5 5m8-10 5 5-5 5m-3-13-2 20"/>',book:'<path d="M4 4h6a3 3 0 0 1 3 3v14a4 4 0 0 0-4-2H4V4Zm16 0h-4a3 3 0 0 0-3 3v14a4 4 0 0 1 4-2h3V4Z"/>',chart:'<path d="M4 20h16M7 15v-4m5 4V5m5 10V8"/>',settings:'<path d="m9 3 1-1h4l1 1 1 3 3 1 2 3v4l-2 3-3 1-1 3h-6l-1-3-3-1-2-3v-4l2-3 3-1 1-3Z"/><circle cx="12" cy="12" r="3"/>',user:'<circle cx="12" cy="8" r="4"/><path d="M4 21v-2a8 8 0 0 1 16 0v2"/>',chevron:'<path d="m9 5 7 7-7 7"/>',down:'<path d="m6 9 6 6 6-6"/>',check:'<path d="m5 12 4 4L19 6"/>',play:'<path d="m9 5 10 7-10 7V5Z"/>',lock:'<rect x="5" y="10" width="14" height="11" rx="3"/><path d="M8 10V6a4 4 0 0 1 8 0v4m-4 5v2"/>',flag:'<path d="M5 21V3m0 1c4-4 9 4 14 0v10c-5 4-10-4-14 0"/>',arrow:'<path d="M4 12h16m-6-6 6 6-6 6"/>',target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',close:'<path d="m6 6 12 12M6 18 18 6"/>',bulb:'<path d="M9 18h6m-5 3h4M8 14a6 6 0 1 1 8 0l-1 3H9l-1-3Z"/>',signal:'<path d="M3 19v-3m5 3v-6m5 6V9m5 10V5"/>',wifi:'<path d="M2 8a16 16 0 0 1 20 0M5 12a11 11 0 0 1 14 0m-11 4a5 5 0 0 1 8 0m-4 4h.01"/>',battery:'<rect x="1" y="5" width="19" height="14" rx="3"/><path d="M23 10v4"/><rect x="4" y="8" width="13" height="8" rx="1" fill="currentColor" stroke="none"/>'
};
const firePath='M143.38,17.85a8,8,0,0,0-12.63,3.41l-22,60.41L84.59,58.26a8,8,0,0,0-11.93.89C51,87.53,40,116.08,40,144a88,88,0,0,0,176,0C216,84.55,165.21,36,143.38,17.85Zm40.51,135.49a57.6,57.6,0,0,1-46.56,46.55A7.65,7.65,0,0,1,136,200a8,8,0,0,1-1.32-15.89c16.57-2.79,30.63-16.85,33.44-33.45a8,8,0,0,1,15.78,2.68Z';
const icon=name=>name==='fire'?`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="${firePath}"/></svg>`:`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${paths[name]||paths.code}</svg>`;
function hydrate(scope=document){for(const el of scope.querySelectorAll('[data-icon]')){if(el.querySelector(':scope > svg'))continue;el.insertAdjacentHTML('afterbegin',icon(el.dataset.icon));}}
const $=selector=>document.querySelector(selector);
const $$=selector=>[...document.querySelectorAll(selector)];
const escapeText=value=>String(value).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const STORE='fluffycode-learning-loop-v4';
const initial=()=>({version:4,completed:[],todayXP:20,goal:30,session:null,drafts:{},lastResult:null});
let state;
try{const saved=JSON.parse(localStorage.getItem(STORE));state=saved?.version===4&&Array.isArray(saved.completed)?saved:initial();}catch{state=initial();}
const sessions={
 named:{title:'Named values & output',outcome:'Make a personalized greeting with named values.',minutes:3,next:'practice',success:'Make it personal.',learned:'You used named values to build\nyour own formatted output.',questions:[
  {title:'Read the output',prompt:'What does this code print?',file:'hello.py',lines:['name = "Nubi"','print(f"Hi, {name}!")'],answers:['Hi, name!','Hi, Nubi!','Hi, {name}!'],correct:1,hint:'The f before the string tells Python to replace {name}.',right:'name holds "Nubi", so the f-string inserts Nubi.',wrong:'Look at the value stored in name. The braces insert its value.',mode:'read'},
  {title:'Fill the gap',prompt:'Choose the name that prints “Score: 7”.',file:'score.py',lines:['score = 7','print(f"Score: {___}")'],answers:['score','"score"','points'],correct:0,hint:'Use the variable that has already been assigned a value.',right:'Exactly. score is the name holding the value 7.',wrong:'Use the variable name without quote marks. It already holds 7.',mode:'fill'},
  {title:'Make it change',prompt:'Nubi hands over to Nova. What prints now?',file:'hello.py',lines:['name = "Nubi"','name = "Nova"','print(f"Hi, {name}!")'],answers:['Hi, Nubi!','Hi, name!','Hi, Nova!'],correct:2,hint:'The most recent assignment is the one that counts.',right:'The new value replaces the old one. Now name holds "Nova".',wrong:'Python uses the most recent value. name was changed to "Nova".',mode:'apply'}
 ]},
 practice:{title:'Practice your skills',outcome:'Use named values to make a short player profile.',minutes:2,next:'challenge',success:'You made it yours.',learned:'You combined values and text\nto create a player profile.',questions:[
  {title:'Name your player',prompt:'Which value is stored in player?',file:'profile.py',lines:['player = "Nova"','level = 4'],answers:['player','Nova','4'],correct:1,hint:'Look to the right of player =.',right:'player is the name. "Nova" is the value it holds.',wrong:'The value is on the right of the assignment: "Nova".',mode:'read'},
  {title:'Build a profile',prompt:'Fill the gap to print “Nova is level 4”.',file:'profile.py',lines:['player = "Nova"','level = 4','print(f"{player} is level {___}")'],answers:['player','4','level'],correct:2,hint:'Use the name holding your level, not the number itself.',right:'level supplies 4. Both named values now appear in the text.',wrong:'level is the variable that holds the player’s level.',mode:'fill'},
  {title:'Level up',prompt:'What will the updated profile print?',file:'profile.py',lines:['level = 4','level = level + 1','print(f"Level {level}")'],answers:['Level 5','Level 4','Level level'],correct:0,hint:'4 plus 1 is assigned back into level.',right:'level now holds 5. You changed a value and used it in output.',wrong:'The second line adds 1 to 4, so the new value is 5.',mode:'apply'}
 ]},
 challenge:{title:'Receipt calculator',outcome:'Turn a few named values into a tiny receipt.',minutes:2,next:'named',success:'A tiny program. Yours.',learned:'You combined named values, arithmetic,\nand output to make a receipt.',questions:[
  {title:'Count the total',prompt:'What is stored in total?',file:'receipt.py',lines:['price = 4','quantity = 3','total = price * quantity'],answers:['7','43','12'],correct:2,hint:'Multiply price by quantity.',right:'4 × 3 = 12. The total is ready to use.',wrong:'The * operator multiplies the two values: 4 × 3.',mode:'read'},
  {title:'Print the receipt',prompt:'Choose the name for “Total: 12”.',file:'receipt.py',lines:['total = 12','print(f"Total: {___}")'],answers:['total','"total"','price'],correct:0,hint:'Use the variable holding the calculated total.',right:'total inserts the value 12 into your receipt.',wrong:'Use total without quote marks to insert its value.',mode:'fill'},
  {title:'Update the order',prompt:'One more item. What will this print?',file:'receipt.py',lines:['price = 4','quantity = 4','print(f"Total: {price * quantity}")'],answers:['Total: 8','Total: 16','Total: 44'],correct:1,hint:'The expression inside the braces is calculated first.',right:'4 × 4 = 16. You just finished a complete unit challenge.',wrong:'The braces evaluate price * quantity: 4 × 4 = 16.',mode:'apply'}
 ]}
};
function save(){try{localStorage.setItem(STORE,JSON.stringify(state));}catch{}}
function announce(text){$('#app-status').textContent=text;}
function homeView(){return innerWidth>900?'desktop':'learn';}
function currentId(){return !state.completed.includes('named')?'named':!state.completed.includes('practice')?'practice':!state.completed.includes('challenge')?'challenge':'named';}
function elapsed(session){return session.elapsedMs+(session.activeSince?Date.now()-session.activeSince:0);}
function suspend(){const session=state.session;if(session?.activeSince){session.elapsedMs=elapsed(session);session.activeSince=null;save();}}
function resume(){const session=state.session;if(session&&!session.activeSince){session.activeSince=Date.now();save();}}
function start(id=currentId()){
 if(!sessions[id])id='named';
 state.drafts??={};
 if(!state.session||state.session.id!==id){if(state.session){suspend();state.drafts[state.session.id]=state.session;}state.session=state.drafts[id]||{id,step:0,selected:null,phase:'answer',attempts:0,earned:0,firstTry:0,combo:0,elapsedMs:0,activeSince:null,hint:false};delete state.drafts[id];resume();save();}else resume();
 location.hash='lesson';render();
}

const mapMarkup='<div class="session-map"><span><i>1</i>Read</span><span><i>2</i>Fill</span><span><i>3</i>Apply</span></div>';
for(const root of $$('.path-stage,.mobile-path')){
 root.insertAdjacentHTML('afterbegin',`<button class="completed-toggle" aria-expanded="false" data-component="Completed-history-toggle">${icon('check')}<span>2 lessons completed</span><i class="expand-chevron">${icon('down')}</i></button><div class="completed-history" hidden><span>${icon('check')}Run your first line</span><span>${icon('check')}Values &amp; types</span></div>`);
}
$('.active-copy').insertAdjacentHTML('beforeend',mapMarkup+'<span class="session-note">Progress saves after every answer.</span>');
$('.active-copy .primary').before($('.active-copy .session-map'));
$('.mobile-path').insertAdjacentHTML('beforeend','<div class="mobile-current-info"><p>Make a personalized greeting with named values.</p>'+mapMarkup+'</div><span class="mobile-session-note">3 challenges · progress saves as you go</span>');
$('#learn').insertAdjacentHTML('beforeend','<div class="unit-goal"><span>'+icon('target')+'<span id="mobile-goal-copy">10 XP to your daily goal</span></span><div class="tiny-track"><span></span></div></div>');
$('.goals-panel').innerHTML='<div class="section-header"><h3>Today’s goal</h3><button class="goal-choice" data-view="goal" aria-label="Change daily learning goal">20 / 30 XP</button></div><div class="progress-track peach"><div></div></div><div class="goal-row"><i data-icon="target"></i><div><strong>One focused session</strong><span>3 challenges · about 3 min</span></div><span class="goal-count">0 / 1</span></div><div class="goal-row"><i data-icon="code"></i><div><strong>A skill you can use</strong><span>Write a personalized greeting</span></div></div>';
$('.mobile-continue').dataset.start='current';delete $('.mobile-continue').dataset.view;
$('.active-copy .primary').dataset.start='current';delete $('.active-copy .primary').dataset.view;
for(const b of $$('.step-one button,.step-two button,.mobile-step.first button,.mobile-step.second button')){b.dataset.start='named';delete b.dataset.view;}
for(const b of $$('.current-step>.lesson-node,.active-lesson>.lesson-node')){b.dataset.start='current';delete b.dataset.view;}
for(const b of $$('.review-panel .secondary')){b.dataset.start='named';delete b.dataset.view;}
$('.nav-link[data-view="lesson"]').dataset.view='practice';
hydrate();

function syncHome(){
 const id=currentId(),definition=sessions[id],completed=2+state.completed.length;
 for(const el of $$('.course-completion'))el.textContent=`${completed} of 5 complete`;
 for(const el of $$('.unit-progress .progress-track>div'))el.style.width=`${Math.min(100,completed*20)}%`;
 for(const el of $$('.completed-toggle>span'))el.textContent=`${completed} lessons completed`;
 for(const el of $$('.completed-history')){el.innerHTML=['Run your first line','Values & types',...state.completed.map(k=>sessions[k].title)].map(text=>`<span>${icon('check')}${escapeText(text)}</span>`).join('');}
 const saved=state.session?.id===id;const remaining=saved?3-state.session.step-(state.session.phase==='correct'?1:0):3;
 const label=saved?(remaining===0?'Finish lesson':`Resume lesson · ${remaining} left`):state.completed.length===3?'Review this unit':'Start lesson · '+definition.minutes+' min';
 for(const el of $$('.active-copy .primary>span,.mobile-continue>span'))el.textContent=label;
 $('.active-copy h3').textContent=definition.title;
 $('.active-copy>p').textContent=definition.outcome;
 $('.mobile-current-info>p').textContent=definition.outcome;
 $('.current-step strong').textContent=definition.title;
 $('.current-step .lesson-meta').textContent=`Lesson ${Math.min(5,completed+1)} · ${definition.minutes} min`;
 $('.active-copy .lesson-meta').innerHTML=`<span>Lesson ${Math.min(5,completed+1)}</span><span class="dot"></span><span>${definition.minutes} min</span>`;
 const note=saved?'Saved. You can pick up from your last answer.':'3 challenges · progress saves as you go';
 $('.session-note').textContent=note;$('.mobile-session-note').textContent=note;
 $('.goal-choice').textContent=`${state.todayXP} / ${state.goal} XP`;
 $('.goals-panel>.progress-track>div').style.width=`${Math.min(100,state.todayXP/state.goal*100)}%`;
 $('.goals-panel').classList.toggle('goal-complete',state.todayXP>=state.goal);
 $('.goals-panel .goal-count').textContent=state.lastResult?'1 / 1':'0 / 1';
 $('#mobile-goal-copy').textContent=state.todayXP>=state.goal?'Daily goal complete':`${state.goal-state.todayXP} XP to your daily goal`;
 $('.tiny-track>span').style.width=`${Math.min(100,state.todayXP/state.goal*100)}%`;
 const nextKey=id==='named'?'practice':id==='practice'?'challenge':'named';
 for(const block of $$('.future-one,.next-step')){
  const unlocked=nextKey==='named'||state.completed.includes(nextKey==='practice'?'named':'practice');const button=block.querySelector('button');button.disabled=!unlocked;button.dataset.start=nextKey;button.classList.toggle('available',unlocked);button.classList.toggle('locked',!unlocked);button.innerHTML=icon(unlocked?'arrow':'lock');button.setAttribute('aria-label',(unlocked?'Start ':'Locked: ')+sessions[nextKey].title);block.querySelector('strong').textContent=sessions[nextKey].title;block.querySelector('div>span').textContent=unlocked?'Available to revisit':'Unlocks after this lesson';
 }
 $('.future-two .step-copy strong').textContent=id==='named'?'Unit challenge':'Decisions & loops';
 $('.future-two .step-copy>span').textContent=id==='named'?'Build a receipt calculator':'Next unit';
}

function lineMarkup(line,index,selection){
 let content=escapeText(line);
 if(line.includes('___')){const word=selection==null?'choose':sessions[state.session.id].questions[state.session.step].answers[selection];content=content.replace('___',`<span class="code-slot">${escapeText(word)}</span>`);}
 return `<div class="code-line"><span class="line-number">${index+1}</span><span>${content}</span></div>`;
}
function renderQuestion(){
 const session=state.session;if(!session)return;
 const definition=sessions[session.id],q=definition.questions[session.step];
 $('#session-name').textContent=definition.title;
 $('#session-earned').textContent=session.earned?`${session.earned} XP earned`:'3 quick challenges';
 $('#step-counter').textContent=`${session.step+1} / 3`;
 const completed=session.step+(session.phase==='correct'?1:0);
 $('.session-progress').setAttribute('aria-valuenow',String(completed));
 for(const [i,el]of $$('.session-progress>span').entries()){el.classList.toggle('complete',i<completed);el.classList.toggle('current',i===session.step&&session.phase!=='correct');}
 $('.question h1').textContent=q.title;$('.question>p').textContent=q.prompt;
 $('.code-panel').innerHTML=`<div class="code-title"><span>${q.file}</span><span>Python</span></div>`+q.lines.map((line,index)=>lineMarkup(line,index,session.selected)).join('');
 $('.answers').innerHTML='<legend class="sr-only">Choose the output</legend>'+q.answers.map((answer,i)=>`<button class="answer${session.selected===i?' selected':''}${session.phase==='correct'&&i===q.correct?' correct':''}${session.phase==='incorrect'&&session.selected===i?' incorrect':''}" data-component="${session.selected===i?'Answer-Selected':'Answer-Default'}" data-answer="${i}" aria-pressed="${session.selected===i}" ${session.phase!=='answer'?'disabled':''}><span class="key">${i+1}</span><code>${escapeText(answer)}</code>${session.selected===i?'<i>'+icon(session.phase==='incorrect'?'close':'check')+'</i>':''}</button>`).join('');
 $('#hint-copy').textContent=q.hint;$('#hint-copy').hidden=!session.hint;$('#hint-button').setAttribute('aria-expanded',String(session.hint));$('#hint-button').hidden=session.phase!=='answer';
 const feedback=session.phase!=='answer';$('#answer-feedback').hidden=!feedback;
 const footer=$('#answer-footer');if(feedback)footer.dataset.feedback=session.phase;else delete footer.dataset.feedback;
 if(feedback){const correct=session.phase==='correct';$('#feedback-title').textContent=correct?(session.combo>1?`${session.combo} in a row`:'You got it'):'Not quite. Try this.';$('#feedback-mark').innerHTML=icon(correct?'check':'bulb');$('#feedback-description').textContent=correct?q.right:q.wrong;$('#feedback-xp').textContent=correct?'+5 XP':'';}
 const check=$('#check-answer');check.disabled=session.phase==='answer'&&session.selected==null;check.querySelector('span').textContent=session.phase==='correct'?(session.step===2?'Finish lesson':session.step===1?'Final challenge':'Next challenge'):session.phase==='incorrect'?'Try again':'Check answer';
 $('.keyboard-tip').textContent=session.selected==null?'Choose 1–3, then press Enter':'Press Enter to check';
}
function choose(index){const s=state.session;if(!s||s.phase!=='answer')return;s.selected=Number(index);save();renderQuestion();}
function submit(){
 const s=state.session;if(!s)return;
 if(s.phase==='correct'){if(s.step===2){finish();return;}s.step++;s.selected=null;s.phase='answer';s.attempts=0;s.hint=false;save();renderQuestion();$('.question h1').setAttribute('tabindex','-1');$('.question h1').focus({preventScroll:true});return;}
 if(s.phase==='incorrect'){s.phase='answer';s.selected=null;save();renderQuestion();$('.answers button').focus({preventScroll:true});return;}
 if(s.selected==null)return;
 const q=sessions[s.id].questions[s.step];s.attempts++;
 if(s.selected===q.correct){s.phase='correct';s.earned+=5;if(s.attempts===1)s.firstTry++;s.combo++;announce('Correct. '+q.right+' 5 XP earned.');}else{s.phase='incorrect';s.combo=0;announce(q.wrong);}
 s.hint=false;save();renderQuestion();$('.question').classList.remove('flash-feedback');requestAnimationFrame(()=>$('.question').classList.add('flash-feedback'));$('#check-answer').focus({preventScroll:true});
}
function finish(){
 const s=state.session;if(!s)return;
 const firstCompletion=!state.completed.includes(s.id);const xp=s.earned;
 if(firstCompletion)state.completed.push(s.id);state.todayXP+=xp;
 state.lastResult={id:s.id,xp,firstTry:s.firstTry,elapsedMs:elapsed(s),goalMet:state.todayXP>=state.goal,review:!firstCompletion};state.session=null;save();location.hash='complete';render();announce('Lesson complete. '+xp+' XP earned.');
}
function renderCompletion(){
 const result=state.lastResult;if(!result)return;
 const definition=sessions[result.id];$('.completion-copy h1').textContent=definition.success;$('.completion-copy>p').innerHTML=escapeText(definition.learned).replace(/\n/g,'<br>');
 $('#result-xp').textContent='+'+result.xp;$('#result-accuracy').textContent=result.firstTry+' / 3';const seconds=Math.max(1,Math.round(result.elapsedMs/1000));$('#result-time').textContent=Math.floor(seconds/60)+':'+String(seconds%60).padStart(2,'0');
 $('#completion-goal').textContent=result.goalMet?`Daily goal complete · ${state.todayXP} / ${state.goal} XP`:`${Math.max(0,state.goal-state.todayXP)} XP to your daily goal`;
 const next=definition.next;$('.next-lesson strong').textContent=sessions[next].title;$('.next-lesson p').textContent=`3 challenges · about ${sessions[next].minutes} min`;$('#next-state').textContent=state.completed.includes(next)?'Ready to revisit':'Just unlocked';$('.next-icon').innerHTML=icon('code');
 $('#next-session').dataset.start=next;delete $('#next-session').dataset.view;$('#next-session>span').textContent=next==='named'?'Revisit this skill':'Try it yourself · '+sessions[next].minutes+' min';
 $('#complete').classList.remove('unlock-once');requestAnimationFrame(()=>$('#complete').classList.add('unlock-once'));
}
function showDetail(view){
 const content={courses:['Your course','Python is selected. This preview focuses on the first unit.'],guide:['First program & values','First, read a short program. Next, fill a gap in it. Then change a value and predict the result. Complete all three to unlock a practice session.'],streak:['12 day streak','One completed session marks today as done. Your streak and starter XP are sample data; answers and new completions save on this device.'],profile:['Your profile','Alex · Learning Python. Your lesson progress is saved on this device.'],settings:['Your learning settings','Choose a daily target that fits your day. You can pause a lesson at any time; each answer saves automatically.'],goal:['Set your daily goal','A small goal makes it easy to show up. Change it whenever you like.'],progress:['Your progress',`${state.completed.length} new lessons completed in this preview.`]};
 const [title,copy]=content[view]||content.progress;$('#detail-title').textContent=title;$('#detail-copy').textContent=copy;$$('#detail .detail-actions,#detail .progress-details,#detail .choice-pills').forEach(n=>n.remove());
 if(view==='goal'||view==='settings')$('#detail').insertAdjacentHTML('beforeend','<div class="choice-pills">'+[15,30,45].map(value=>`<button data-goal="${value}" aria-pressed="${state.goal===value}">${value} XP</button>`).join('')+'</div>');
 if(view==='progress')$('#detail').insertAdjacentHTML('beforeend',`<div class="progress-details"><div><span>Unit 1</span><b>${2+state.completed.length} / 5</b></div><div><span>Today’s XP</span><b>${state.todayXP}</b></div><div><span>Current skill</span><b>${escapeText(sessions[currentId()].title)}</b></div></div><div class="detail-actions"><button class="primary" data-start="current">${state.session?'Resume lesson':'Continue learning'}</button></div>`);
 $('#detail').showModal();
}
function render(){
 let view=location.hash.slice(1)||homeView();if(!['desktop','learn','lesson','complete'].includes(view))view=homeView();
 if(view==='lesson'&&!state.session){state.session={id:currentId(),step:0,selected:null,phase:'answer',attempts:0,earned:0,firstTry:0,combo:0,elapsedMs:0,activeSince:Date.now(),hint:false};save();}
 if(view==='complete'&&!state.lastResult)view=homeView();
 for(const el of $$('.screen'))el.classList.toggle('visible',el.id===view);document.body.dataset.view=view;
 syncHome();if(view==='lesson'){resume();renderQuestion();}if(view==='complete')renderCompletion();
 document.title='FluffyCode · '+(view==='lesson'?'Your lesson':view==='complete'?'Lesson complete':'Learn');
}
document.addEventListener('click',event=>{
 const answer=event.target.closest('[data-answer]');if(answer){choose(answer.dataset.answer);return;}
 const toggle=event.target.closest('.completed-toggle');if(toggle){const expanded=toggle.getAttribute('aria-expanded')!=='true';toggle.setAttribute('aria-expanded',String(expanded));toggle.parentElement.classList.toggle('show-history',expanded);toggle.nextElementSibling.hidden=!expanded;return;}
 const goal=event.target.closest('[data-goal]');if(goal){state.goal=Number(goal.dataset.goal);save();syncHome();for(const b of $$('.choice-pills>button'))b.setAttribute('aria-pressed',String(b===goal));announce('Daily goal set to '+state.goal+' XP.');return;}
 const starter=event.target.closest('[data-start]');if(starter){if($('#detail').open)$('#detail').close();start(starter.dataset.start==='current'?currentId():starter.dataset.start);return;}
 const control=event.target.closest('[data-view]');if(!control)return;const view=control.dataset.view;
 if(view==='hint'){state.session.hint=!state.session.hint;save();renderQuestion();return;}
 if(view==='pause'){suspend();location.hash=homeView();announce('Progress saved. Resume whenever you’re ready.');return;}
 if(view==='lesson'){start();return;}
 if(view==='practice'){start(state.completed.includes('named')?'practice':'named');return;}
 if(['learn','desktop'].includes(view)){suspend();location.hash=homeView();render();return;}
 showDetail(view);
});
$('#check-answer').addEventListener('click',submit);$('#close-detail').addEventListener('click',()=>$('#detail').close());
document.addEventListener('keydown',event=>{if(document.body.dataset.view!=='lesson'||$('#detail').open||event.altKey||event.ctrlKey||event.metaKey)return;if(['1','2','3'].includes(event.key)){event.preventDefault();choose(Number(event.key)-1);}if(event.key==='Enter'&&!event.target.closest('button')){event.preventDefault();submit();}});
addEventListener('hashchange',()=>{if(location.hash!=='#lesson')suspend();render();});addEventListener('pagehide',suspend);document.addEventListener('visibilitychange',()=>{if(document.hidden)suspend();else if(document.body.dataset.view==='lesson')resume();});
const calendarToday=new Date();const monday=new Date(calendarToday);monday.setDate(calendarToday.getDate()-((calendarToday.getDay()+6)%7));
for(const [index,cell]of $$('.week>div').entries()){const date=new Date(monday);date.setDate(monday.getDate()+index);const mark=cell.querySelector('b');const offset=(calendarToday.getDay()+6)%7;mark.className=index<offset?'done':index===offset?'today':'next';mark.innerHTML=index<offset?icon('check'):String(date.getDate());}
render();
window.fluffyTemplate={ready:document.fonts.ready,render,choose,start,submit,getState:()=>JSON.parse(JSON.stringify(state))};
