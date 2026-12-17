{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const PHONE='(956) 756-4128',EMAIL='jangel8913@gmail.com';

/* mobile menu */
const burger=$('.burger'),menu=$('nav.menu');
if(burger)burger.addEventListener('click',()=>{const o=menu.classList.toggle('open');burger.setAttribute('aria-expanded',o)});

/* gallery: filters + lightbox */
const gal=$('.gallery');
if(gal){
  const items=$$('button',gal);
  $$('.filters button').forEach(b=>b.addEventListener('click',()=>{
    $$('.filters button').forEach(x=>x.setAttribute('aria-pressed',x===b));
    const f=b.dataset.f;items.forEach(i=>i.hidden=!(f==='all'||i.dataset.tags.includes(f)));
  }));
  const lb=$('#lb'),lbi=$('#lb img'),lbp=$('#lb p');let cur=0;
  const vis=()=>items.filter(i=>!i.hidden);
  const show=k=>{const v=vis();cur=(k+v.length)%v.length;const b=v[cur];lbi.src=b.dataset.full;lbi.alt=b.dataset.cap;lbp.textContent=b.dataset.cap};
  items.forEach(b=>b.addEventListener('click',()=>{show(vis().indexOf(b));lb.classList.add('open');$('.x',lb).focus()}));
  $('.x',lb).onclick=()=>lb.classList.remove('open');
  $('.pv',lb).onclick=()=>show(cur-1);$('.nx',lb).onclick=()=>show(cur+1);
  lb.addEventListener('click',e=>{if(e.target===lb)lb.classList.remove('open')});
  addEventListener('keydown',e=>{if(!lb.classList.contains('open'))return;if(e.key==='Escape')lb.classList.remove('open');if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)});
}

/* quote forms: validate, then open the customer's email app with the request filled in */
$$('form.qform').forEach(form=>{
  const err=$('.err',form),done=$('.done',form);
  const ph=$('input[type=file]',form);
  if(ph)ph.addEventListener('change',()=>{const t=$('.thumbs',form);t.innerHTML='';[...ph.files].slice(0,8).forEach(f=>{const i=new Image();i.src=URL.createObjectURL(f);i.alt='';t.appendChild(i)})});
  form.addEventListener('submit',e=>{
    e.preventDefault();
    const d=new FormData(form),get=k=>(d.get(k)||'').toString().trim();
    const svcs=d.getAll('service');
    let m='';
    if(!svcs.length)m='Please pick at least one service.';
    else if(!get('name'))m='Please add your name.';
    else if(get('phone').replace(/\D/g,'').length<10)m='Please add a 10-digit phone number.';
    else if(!get('city'))m='Please add the city.';
    err.textContent=m;if(m)return;
    const kind=form.dataset.kind;
    const lines=[`${kind} quote request`,'',`Services: ${svcs.join(', ')}`];
    $$('[name]',form).forEach(el=>{if(el.name==='service'||el.type==='file')return;const v=get(el.name);if(v)lines.push(`${el.dataset.label||el.name}: ${v}`)});
    if(ph&&ph.files.length)lines.push('','(I have photos. I will attach them to this email or text them to '+PHONE+'.)');
    const subj=`${kind} quote request: ${get('name')}, ${get('city')}`;
    const href=`mailto:${EMAIL}?subject=${encodeURIComponent(subj)}&body=${encodeURIComponent(lines.join('\n'))}`;
    $$(':scope > :not(.done)',form).forEach(el=>el.hidden=true);
    done.classList.add('on');
    $('.mail',done).href=href;
    location.href=href;
  });
});

/* after-hours assistant */
const chat=$('#chat'),cb=$('#chatbtn');
if(chat){
  const msgs=$('#msgs'),qr=$('#qr');
  const say=(t,w)=>{const d=document.createElement('div');d.className='m '+w;d.textContent=t;msgs.appendChild(d);msgs.scrollTop=msgs.scrollHeight};
  const R={
    quote:['Glad to help with a price. Estimates are free anywhere in the Valley. Is this for a home or a business?',['Home','Business']],
    home:['Our residential quote form takes about a minute, and you can add photos.',['Open residential form','Call instead']],
    biz:['We work with businesses, property managers, cities and school districts. The commercial form lets you note bids, POs and recurring maintenance.',['Open commercial form','Call instead']],
    services:['We do tree removal, tree trimming and pruning, palm trimming, stump removal and stump grinding, plus full cleanup and haul-off.',['Get a quote','Service area']],
    area:['We are based in Donna, TX and serve the whole Rio Grande Valley: McAllen, Edinburg, Mission, Pharr, Weslaco, Mercedes, Harlingen, Brownsville and more.',['Get a quote','Hours']],
    hours:[`We are open 24 hours. Call or text ${PHONE} anytime, or email ${EMAIL}.`,['Get a quote','Emergency']],
    emergency:[`If a tree is on a house or a power line, stay clear and call ${PHONE} now. For downed power lines, call AEP Texas or 911 first.`,['Call instead','Get a quote']],
    price:['Price depends on the tree size, access, and how close it is to buildings or lines. Send a few photos with the quote form and we will give you an exact price. Estimates are free, and seniors get a discount.',['Get a quote']],
    call:[`Call or text ${PHONE}. We pick up 24 hours a day.`,['Get a quote']],
    fallback:['I can help with quotes, services, hours and our service area. Or leave your name and number in the quote form and Jose will call you back.',['Get a quote','Services','Hours']]};
  const map={'Get a quote':'quote','Home':'home','Business':'biz','Services':'services','Service area':'area','Hours':'hours','Emergency':'emergency','Call instead':'call'};
  const go={'Open residential form':'residential.html#quote','Open commercial form':'commercial.html#quote'};
  const qrs=l=>{qr.innerHTML='';l.forEach(t=>{const b=document.createElement('button');b.type='button';b.textContent=t;b.onclick=()=>pick(t);qr.appendChild(b)})};
  const answer=k=>setTimeout(()=>{say(R[k][0],'b');qrs(R[k][1])},350);
  const pick=t=>{say(t,'u');if(go[t]){say('Opening the form for you.','b');location.href=go[t];return}answer(map[t])};
  const guess=t=>{t=t.toLowerCase();
    if(/price|cost|how much|cuanto|precio/.test(t))return'price';
    if(/storm|fell|fallen|emergen|power line|urgent/.test(t))return'emergency';
    if(/business|commercial|city|school|hoa|property/.test(t))return'biz';
    if(/quote|estimate|cotiz/.test(t))return'quote';
    if(/hour|open|time|when/.test(t))return'hours';
    if(/where|area|donna|mcallen|harlingen|edinburg|brownsville|mission|pharr|weslaco/.test(t))return'area';
    if(/stump|grind|trim|prun|remov|cut|palm|service/.test(t))return'services';
    return'fallback'};
  let started=false;
  const toggle=o=>{chat.classList.toggle('open',o);cb.setAttribute('aria-expanded',o);
    if(o&&!started){started=true;say('Hi! This is the RGV Tree Care assistant. I can help 24/7 with quotes, services and scheduling. What do you need?','b');qrs(['Get a quote','Services','Hours','Emergency'])}
    if(o)$('#chatin').focus()};
  cb.onclick=()=>toggle(!chat.classList.contains('open'));
  $('#chatx').onclick=()=>toggle(false);
  $('#chatf').addEventListener('submit',e=>{e.preventDefault();const i=$('#chatin'),t=i.value.trim();if(!t)return;i.value='';say(t,'u');qr.innerHTML='';answer(guess(t))});
  addEventListener('keydown',e=>{if(e.key==='Escape'&&chat.classList.contains('open'))toggle(false)});
}
}
