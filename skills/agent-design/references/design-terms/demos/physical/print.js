// All studies use a 720-unit square. The visible controls also work without dragging.
(() => {
const root = new URL('.',document.currentScript.src)
const studies = {
  "lenticular": [
    "Lenticular",
    "Slide across the lenses to change the viewing angle.",
    "left center right"
  ],
  "heat": [
    "Thermochromic print",
    "Rub the bottle to uncover the heart notes. Let the ink cool.",
    "perfume flower"
  ],
  "scan": [
    "Scanimation",
    "Drag the striped mask or scroll to animate the printed frames.",
    ""
  ],
  "engrave": [
    "Guilloché",
    "Select an edition and adjust the engine turning.",
    "watch"
  ],
  "loom": [
    "Jacquard",
    "Scroll to weave the portrait. Brush across a stitch to unpick it.",
    "knit"
  ],
  "drum": [
    "Zoetrope",
    "Flick the drum or step through the bounce one frame at a time.",
    ""
  ],
  "wheel": [
    "Volvelle",
    "Turn either paper ring to compose a scent.",
    ""
  ],
  "sand": [
    "Kinetic sand",
    "Brush away the grains to uncover the courtyard.",
    "hotel"
  ],
  "stars": [
    "Planisphere",
    "Set a date, then choose a constellation to inspect the exhibit.",
    ""
  ],
  "iris": [
    "Pinhole camera",
    "Open the aperture to turn the projection upright.",
    "tower"
  ],
  "receipt": [
    "Thermal receipt",
    "Add a dish, then tear off the printed order.",
    ""
  ],
  "trace": [
    "Seismograph",
    "Move across the paper or scroll to leave a trace.",
    ""
  ],
  "story": [
    "Kamishibai",
    "Pull a card sideways to read the next scene.",
    "boat1 boat2 boat3 boat4"
  ],
  "cut": [
    "Guillotine",
    "Slide the blade through the print and reassemble the next spread.",
    "still center"
  ],
  "tide": [
    "Tidal interface",
    "Scroll or set the waterline to expose the salt flats.",
    "salt"
  ]
}
const tau = Math.PI*2, sin=Math.sin, cos=Math.cos
const clamp = x => Math.min(1,Math.max(0,x))
const reduce = matchMedia('(prefers-reduced-motion: reduce)')
const surface = () => {
  const c=document.createElement('canvas')
  c.width=c.height=720
  return c.getContext('2d')
}
async function mount(el) {
  const key=el.dataset.study, [title,hint,files]=studies[key]
  const bar=document.createElement('div')
  bar.className='controls'
  const note=document.createElement('small')
  note.textContent=hint
  const output=document.createElement('output')
  el.append(note,bar,output)
  const button=(label,action)=>{
    const b=document.createElement('button')
    b.textContent=label
    b.onclick=()=>{action(); refresh()}
    bar.append(b)
    return b
  }
  let refresh=redraw
  if(key==='receipt'){
    const slip=document.createElement('article')
    slip.className='slip'
    el.prepend(slip)
    const menu=[['Double melt',950],['Skinny fries',325],['Cherry soda',250],['Peach pie',475]]
    const money=n=>'$'+(n/100).toFixed(2)
    const counts=menu.map(()=>0)
    let issued=0
    const render=()=>{
      let total=0
      slip.innerHTML='<b>Midnight Diner</b><p>COUNTER 04 / #'+String(issued+1).padStart(3,'0')+'</p>'
      menu.forEach(([dish,price],i)=>{
        total+=counts[i]*price
        if(counts[i]) slip.innerHTML+='<p>'+counts[i]+' × '+dish+'<span>'+money(price*counts[i])+'</span></p>'
      })
      slip.innerHTML+='<strong>Total <span>'+money(total)+'</span></strong>'
      tear.disabled=clear.disabled=!total
      return total
    }
    refresh=render
    menu.forEach(([dish,price],i)=>button(dish+' '+money(price),()=>{
      counts[i]++; output.textContent=''
      if(!reduce.matches) slip.animate([{transform:'translateY(-9px)'},{}],180)
    }))
    const clear=button('Clear',()=>counts.fill(0))
    const tear=button('Tear off',()=>{
      const total=render()
      const copy=slip.cloneNode(true)
      copy.setAttribute('aria-hidden','true')
      output.textContent='Ticket '+(++issued)+' · '+money(total)+' · Demo only, no payment.'
      counts.fill(0)
      if(!reduce.matches){
        copy.style.position='absolute'
        el.prepend(copy)
        copy.animate([{}, {transform:'translateY(60%) rotate(14deg)',opacity:0}],{duration:570,fill:'forwards'}).finished.then(()=>copy.remove())
      }
    })
    render()
    return
  }
  const c=surface(), canvas=c.canvas
  el.prepend(canvas)
  canvas.setAttribute('role','img')
  canvas.setAttribute('aria-label',el.dataset.alt||title)
  const imgs=await Promise.all(files.split(' ').filter(Boolean).map(async name=>{
    const im=new Image()
    im.src=new URL(name+'.webp',root)
    await im.decode()
    return im
  }))
  const photo=(i,x=0)=>c.drawImage(imgs[i],x,0,720,720)
  const box=(color,x=0,y=0,w=720,h=720)=>{c.fillStyle=color;c.fillRect(x,y,w,h)}
  const circle=(x,y,r,color,stroke=false)=>{
    c.beginPath();c.arc(x,y,r,0,tau)
    if(stroke){c.strokeStyle=color;c.stroke()}else{c.fillStyle=color;c.fill()}
  }
  const label=(s,x,y,size,color='#fff',font='monospace')=>{
    c.fillStyle=color;c.textAlign='center';c.font=size+'px '+font;c.fillText(s,x,y)
  }
  let p=.5, drawing=false, visible=false, pending=false, last=0, auto=true
  let paint, move=x=>set(x/720), release=()=>{}, scroll, tick
  function redraw(){
    if(!pending && visible){
      pending=true
      requestAnimationFrame(now=>{
        pending=false
        if(!visible)return
        const dt=Math.min(2,(now-last)/16.67)
        last=now
        c.save();paint(dt);c.restore()
        if(tick?.(dt)) redraw()
      })
    }
  }
  const slider=document.createElement('input')
  slider.type='range';slider.max=1000
  slider.setAttribute('aria-label',title)
  const set=v=>{p=clamp(v);slider.value=Math.round(p*1000);redraw()}
  function range(start,action=set){
    set(start);bar.append(slider)
    slider.oninput=()=>{auto=false;action(+slider.value/1000);redraw()}
  }
  function follow(start,end){
    scroll=()=>{
      if(!auto||reduce.matches||!visible)return
      const r=canvas.getBoundingClientRect()
      set(start+(end-start)*clamp((innerHeight-r.top)/(innerHeight+r.height)))
    }
  }
  function choices(names,select){
    names.forEach((name,i)=>button(name,()=>select(i)))
  }
  function bounce(ctx,i,x,y,w,h){
    const t=i*tau/12, flat=Math.pow((1+cos(t))/2,12)
    ctx.save()
    ctx.translate(x,y+h*(.48+.32*cos(t)))
    ctx.scale(w/100,h/260)
    ctx.fillStyle='#ff4e21'
    ctx.beginPath();ctx.ellipse(0,0,33+12*flat,35-14*flat,0,0,tau);ctx.fill()
    ctx.fillStyle='#18141e';ctx.fillRect(-18,-8,8,12);ctx.fillRect(10,-8,8,12)
    ctx.restore()
  }

  if(key==='lenticular'){
    range(.5)
    paint=()=>{
      photo(Math.round(p*2))
      for(let x=0;x<720;x+=5){
        box('#0002',x,0,1,720)
        c.globalAlpha=.16; c.drawImage(imgs[Math.floor(p*2)],x,0,2,720,x+1,0,2,720);c.globalAlpha=1
        box('#fff2',x+2,0,1,720)
      }
    }
  }
  if(key==='heat'||key==='sand'){
    const heat=key==='heat', mask=surface(), layer=surface(), grains=[]
    let cooling=0
    function rub(x,y){
      const r=heat?120:72
      const g=mask.createRadialGradient(x,y,0,x,y,r)
      g.addColorStop(.4,'white');g.addColorStop(1,'#fff0')
      mask.fillStyle=g;mask.fillRect(x-r,y-r,2*r,2*r)
      if(heat)cooling=200
      else if(!reduce.matches)for(let i=0;i<36;i++){
        const a=Math.random()*tau
        grains.push([x+52*cos(a),y+52*sin(a),4*cos(a),-5+4*sin(a)])
      }
      if(grains.length>1400)grains.splice(0,36)
    }
    move=rub
    if(!heat){
      layer.fillStyle='#dca965';layer.fillRect(0,0,720,720)
      layer.font='bold 142px Georgia';layer.textAlign='center';layer.fillStyle='#875022'
      layer.fillText('DUNE',360,407)
      const pixels=layer.getImageData(0,0,720,720)
      for(let i=0;i<pixels.data.length;i+=4){
        let n=100*Math.random()-50
        for(let j=0;j<3;j++)pixels.data[i+j]+=n
      }
      layer.putImageData(pixels,0,0)
      for(let x=0;x<690;x+=18)rub(x,104+64*sin(x/160))
      grains.length=0
    }
    button(heat?'Warm print':'Clear sand',()=>{mask.fillStyle='white';mask.fillRect(0,0,720,720);cooling=0})
    button(heat?'Cool':'Rake smooth',()=>{mask.clearRect(0,0,720,720);cooling=0;grains.length=0})
    const cutout=surface()
    paint=dt=>{
      photo(0)
      if(heat&&cooling>0&&!reduce.matches){
        cutout.clearRect(0,0,720,720);cutout.filter='blur(3px)';cutout.drawImage(mask.canvas,0,0)
        mask.clearRect(0,0,720,720);mask.globalAlpha=Math.pow(.97,dt);mask.drawImage(cutout.canvas,0,0);mask.globalAlpha=1
        cooling-=dt
        if(cooling<=0)mask.clearRect(0,0,720,720)
      }
      cutout.filter='none';cutout.clearRect(0,0,720,720)
      cutout.drawImage(heat?imgs[1]:layer.canvas,0,0,720,720)
      cutout.globalCompositeOperation=heat?'destination-in':'destination-out'
      cutout.drawImage(mask.canvas,0,0);cutout.globalCompositeOperation='source-over'
      c.drawImage(cutout.canvas,0,0)
      for(let i=grains.length-1;i>=0;i--){
        const g=grains[i]
        box(i%2?'#fde0ad':'#aa6a2a',g[0],g[1],3,3)
        g[0]+=g[2]*dt;g[1]+=g[3]*dt;g[3]+=.54*dt
        if(g[1]>730)grains.splice(i,1)
      }
    }
    tick=()=>!reduce.matches&&(cooling>0||grains.length)
  }
  if(key==='scan'){
    range(.25);follow(0,1)
    const print=surface()
    for(let i=0;i<6;i++){
      const frame=surface()
      frame.fillStyle='#fff7ce';frame.fillRect(0,0,720,720)
      bounce(frame,i*2,360,0,660,720)
      for(let x=i;x<720;x+=6)print.drawImage(frame.canvas,x,0,1,720,x,0,1,720)
    }
    paint=()=>{
      c.drawImage(print.canvas,0,0)
      for(let x=Math.round(p*36)%6-6;x<720;x+=6)box('#0c0b10',x+1,0,5,720)
    }
  }
  if(key==='engrave'){
    let edition=0
    choices(['I · Gold','II · Silver','III · Rose'],i=>edition=i)
    range(.4)
    paint=()=>{
      photo(0);box('#00180ed9')
      c.strokeStyle=['#ffd880','#d4f7ff','#ffaf92'][edition];c.lineWidth=.85
      for(let j=0;j<72;j++){
        c.beginPath()
        for(let i=0;i<=1080;i++){
          let a=tau*i/1080,r=175+j*1.45+(35+p*49)*cos(a*(12+edition*5)+j*.086)
          c.lineTo(360+r*cos(a),360+r*sin(a))
        }
        c.stroke()
      }
      circle(360,360,88,c.strokeStyle,true)
      label(['I','II','III'][edition],360,387,80,c.strokeStyle,'Georgia')
    }
  }
  if(key==='loom'){
    button('Unpick stitch',()=>{pick=pick?null:[360,360]})
    range(.8);follow(.36,1.3)
    let pick
    move=(x,y)=>{pick=[x,y]}
    canvas.onpointerleave=()=>{pick=null;redraw()}
    paint=()=>{
      box('#392418');photo(0);label('THREAD',360,143,134,'#fff6df','Georgia')
      const row=Math.floor(p*180)*4
      box('#392418',0,row,720,720-row)
      for(let i=0;i<720;i+=4){
        box('#ffe6b645',i,0,1,720)
        if(i<row)box('#18000066',0,i,720,1)
      }
      if(pick)for(let j=-54;j<54;j+=4){
        const w=Math.sqrt(55**2-j*j)
        box('#392418',pick[0]-w,pick[1]+j,2*w,3)
        box('#ffb776',pick[0]+w,pick[1]+j,12+9*sin(j),1)
      }
    }
  }
  if(key==='drum'){
    let angle=0, speed=0
    move=(x,y,dx)=>{if(drawing){speed=dx/160; angle+=speed}}
    release=()=>{if(reduce.matches)speed=0}
    button('Step',()=>{speed=0;angle=Math.round(angle)+1})
    button('Spin',()=>{speed=reduce.matches?0:.29;angle++})
    button('Stop',()=>{angle=Math.round(angle);speed=0})
    paint=()=>{
      box('#1c1921')
      c.fillStyle='#ff4e21';c.beginPath();c.ellipse(360,202,339,110,0,0,tau);c.fill()
      c.fillStyle='#111';c.beginPath();c.ellipse(360,202,310,88,0,0,tau);c.fill()
      for(let j=0;j<12;j++){
        const a=tau*(j+angle)/12
        if(cos(a)<0)continue
        const x=360+337*sin(a), w=169*cos(a), y=207+108*cos(a)
        box('#fff7d4',x-w/2,y,w,260)
        bounce(c,j,x,y,w,260)
        label(String(j+1).padStart(2,'0'),x,y+248,14,'black')
      }
    }
    tick=dt=>{
      if(drawing||reduce.matches||Math.abs(speed)<.002)return false
      angle+=speed*dt;speed*=Math.pow(.985,dt);return true
    }
  }
  if(key==='wheel'){
    const rings=[['Iris','Rose','Fig','Tea','Mint','Neroli'],['Cedar','Musk','Amber','Smoke','Moss','Oud']]
    const turns=[0,0]
    choices(['Top note ↻','Base note ↻'],i=>turns[i]++)
    let ring=0
    move=(x,y,dx,first)=>{
      if(first)ring=+(Math.hypot(x-360,y-360)<235)
      if(drawing)turns[ring]+=dx/110
    }
    release=()=>turns[ring]=Math.round(turns[ring])
    paint=()=>{
      box('#b57659')
      rings.forEach((names,i)=>{
        circle(360,364,333-i*101,'#532722');circle(360,360,333-i*101,i?'#f4cc93':'#fae5be')
        for(let j=0;j<6;j++){
          c.save();c.translate(360,360);c.rotate((j-turns[i])*tau/6)
          label(names[j],0,-273+i*101,32,'#522016','Georgia')
          box('#652618',0,-326+i*101,1,16);c.restore()
        }
      })
      c.strokeStyle='#7d2c20';c.lineWidth=4;c.strokeRect(285,51,150,155)
      circle(360,360,124,'#4e1723')
      const pair=rings.map((names,i)=>names[(Math.round(turns[i])%6+6)%6])
      pair.forEach((name,i)=>label(name,360,352+i*48,39,'#ffe9bd','Georgia'))
      output.textContent=pair.join(' + ')
    }
  }
  if(key==='stars'){
    const names=['The great lens','Lunar atlas','Meridian clock']
    let focus=-1, positions=[]
    const date=document.createElement('input')
    date.type='date';date.value='2026-09-16';date.setAttribute('aria-label','Sky chart date')
    date.oninput=()=>{focus=-1;redraw()};bar.append(date)
    choices([...names,'All'],i=>focus=i%4===3?-1:i)
    move=(x,y,dx,first)=>{
      if(first)focus=positions.findIndex(([a,b])=>Math.hypot(a-x,b-y)<90)
    }
    paint=()=>{
      box('#091d38')
      const a=(date.valueAsNumber||0)/86400000*tau/365.2422
      positions=names.map((_,i)=>[360+(112+i*89)*cos(a+i*2),360+(112+i*89)*sin(a+i*2)])
      if(focus>=0){c.translate(360,360);c.scale(2,2);c.translate(-positions[focus][0],-positions[focus][1])}
      for(let j=0;j<1200;j++){
        const r=327*Math.sqrt(j/1200),t=j*2.4+a
        circle(360+r*cos(t),360+r*sin(t),j%9?.7:1.6,'#ffecb6')
      }
      for(let r of [112,201,290,330,339])circle(360,360,r,'#d4b77a99',true)
      for(let j=0;j<180;j++){
        c.save();c.translate(360,360);c.rotate(j*tau/180);box('#e4c588',0,330,1,j%5?7:19);c.restore()
      }
      positions.forEach(([x,y],i)=>{
        c.beginPath()
        for(let j=-2;j<=2;j++)c.lineTo(x+j*24,y+31*sin(j*2+i))
        c.strokeStyle='#ffce79';c.stroke()
        for(let j=-2;j<=2;j++)circle(x+j*24,y+31*sin(j*2+i),5,'white')
        label(names[i],Math.max(92,Math.min(628,x)),y+53,21,'#ffe2ac','Georgia')
      })
      output.textContent=['1894 · A brass refractor with a six-inch objective.','1902 · Pencil drawings of the lunar highlands.','1911 · A pendulum calibrated by star crossings.'][focus]||'Annual dial · illustrated sky'
    }
  }
  if(key==='iris'){
    range(.46)
    const modal=document.createElement('dialog')
    const close=document.createElement('button')
    close.textContent='Close ×'
    close.onclick=()=>modal.close()
    modal.append(imgs[0],close)
    imgs[0].alt='Observatory under the Milky Way'
    el.append(modal)
    button('Full view',()=>{
      set(1)
      modal.showModal()
      if(!reduce.matches)imgs[0].animate([
        {clipPath:'circle(1%)',transform:'rotate(180deg)'},
        {clipPath:'circle(75%)',transform:'rotate(0)'}
      ],{duration:900,easing:'ease-in-out'})
    })
    paint=()=>{
      box('#08080a');c.beginPath();c.arc(360,360,5+510*p,0,tau);c.clip()
      c.translate(360,360);c.rotate(Math.PI*(1-clamp((p-.25)*2)));c.translate(-360,-360);photo(0)
    }
  }
  if(key==='trace'){
    const data=Array(180).fill(0)
    let mode=0
    button('Add impulse',()=>{for(const n of [0,45,-132,204,-100,55,0])push(n)})
    choices(['Pulse','Echo','Drift'],i=>mode=i)
    const push=v=>{data.shift();data.push(v)}
    move=(x,y)=>push((360-y)*.57+30*sin(x*.02))
    let prev=scrollY
    scroll=()=>{push(Math.max(-190,Math.min(190,(scrollY-prev)*3)));prev=scrollY;redraw()}
    paint=()=>{
      box('#f6edd2')
      for(let j=0;j<720;j+=24){box('#d784653b',j,0,1,720);box('#d784653b',0,j,720,1)}
      label(['01   PULSE','02   ECHO','03   DRIFT'][mode],174,84,38,'#201e1c')
      c.beginPath()
      for(let j=0;j<180;j++){
        const v=sin(j*(mode+1)*.43)*Math.pow(cos(j*.041),4)*112
        c.lineTo(j*4,360+v+data[j])
      }
      c.lineWidth=3;c.strokeStyle='#1f1b1b';c.stroke()
      label('Δ  '+Math.round(data[179]),570,642,38,'#c33518')
    }
  }
  if(key==='story'){
    let scene=0, pull=0, target=0
    const lines=['A folded boat left the pines at dusk.','A wave carried it higher than the trees.','The moon led it between the mountains.','At home, a hundred lanterns waited.']
    function finish(dir){
      scene=(scene+dir+4)%4;pull=target=0
    }
    function turn(dir){
      if(reduce.matches)finish(dir)
      else target=dir*720
    }
    choices(['← Back','Next →'],i=>turn(i*2-1))
    move=(x,y,dx)=>{if(drawing){target=0;pull+=dx*.88}}
    release=()=>{if(Math.abs(pull)>95)turn(Math.sign(pull));else pull=0}
    paint=()=>{
      photo((scene+(pull<0?3:1))%4);c.shadowBlur=36;c.shadowColor='black';photo(scene,pull)
      output.textContent=(scene+1)+' / 4   '+lines[scene]
    }
    tick=dt=>{
      if(!target)return false
      pull+=(target-pull)*Math.min(1,.17*dt)
      if(Math.abs(pull-target)<2)finish(Math.sign(target))
      return true
    }
  }
  if(key==='cut'){
    range(.18)
    paint=()=>{
      box('#ee5527')
      for(let i=0;i<6;i++){
        const k=clamp((p-.25-i*.055)*2.2), y=720*k*(i%2?1:-1)
        c.save();c.beginPath();c.rect(i*120,0,120,720);c.clip()
        photoAt(0,y);photoAt(1,y+(i%2?-720:720));c.restore()
      }
      const y=Math.min(1,p*4)*720
      box('#2227',0,y,720,14);box('#bcc4cb',0,y,720,7);box('white',0,y+6,720,2)
      function photoAt(i,y){c.drawImage(imgs[i],0,y,720,720)}
    }
  }
  if(key==='tide'){
    range(.5);follow(.12,.95)
    el.setTide=value=>{if(Number.isFinite(value)){auto=false;set(value)}}
    let buoy=360,v=0
    const sea=surface()
    sea.drawImage(imgs[0],0,0,720,720);sea.fillStyle='#004780c9';sea.fillRect(0,0,720,720)
    sea.fillStyle='white';sea.font='108px Georgia';sea.textAlign='center';sea.fillText('BRINE',360,554)
    paint=dt=>{
      photo(0);label('SALT',360,204,120)
      const line=720*(1-p)
      for(let j=0;j<120*(1-p);j++){
        c.save();c.translate((j*91)%720,line-((j*j*19)%line));c.rotate(j);box('#fffd',0,0,4+j%10,4+j%10);c.restore()
      }
      for(let y=Math.floor(line);y<720;y+=2){
        let offset=6*sin(y*.16+p*50)
        c.drawImage(sea.canvas,8,y,704,2,-8+offset,y,736,2)
      }
      if(reduce.matches)buoy=line
      else {v=(v+(line-buoy)*.056*dt)*Math.pow(.81,dt);buoy+=v*dt}
      circle(542,buoy,31,'#ff5222');box('white',512,buoy-6,60,11)
    }
    tick=()=>!reduce.matches&&Math.abs(720*(1-p)-buoy)+Math.abs(v)>.2
  }
  let prevX
  function pointer(e){
    const r=canvas.getBoundingClientRect(),x=720*(e.clientX-r.left)/r.width
    const first=e.type==='pointerdown'
    if(first){drawing=true;canvas.setPointerCapture(e.pointerId)}
    if(drawing&&key!=='loom')auto=false
    move(x,720*(e.clientY-r.top)/r.height,first?0:x-(prevX??x),first)
    prevX=x;redraw()
  }
  canvas.onpointermove=canvas.onpointerdown=pointer
  canvas.onlostpointercapture=()=>{drawing=false;release();redraw()}
  if(scroll)addEventListener('scroll',()=>{if(visible)scroll()},{passive:true})
  new IntersectionObserver(([entry])=>{
    visible=entry.isIntersecting
    if(visible){if(key!=='trace')scroll?.();redraw()}
  }).observe(canvas)
}
document.querySelectorAll('[data-study]').forEach(el=>mount(el).catch(err=>{
  console.error(err);el.append('The artwork could not load.')
}))
})()
