document.querySelectorAll('.filter').forEach(button=>button.addEventListener('click',()=>{
  const category=button.dataset.filter;
  document.querySelectorAll('.filter').forEach(b=>{b.classList.toggle('active',b===button);b.setAttribute('aria-pressed',String(b===button));});
  let count=0;
  document.querySelectorAll('.project').forEach(p=>{const show=category==='all'||p.dataset.category.split(' ').includes(category);p.hidden=!show;if(show)count++;});
  const status=document.getElementById('filter-status');if(status)status.textContent=`${count} ${count === 1 ? "project" : "projects"} shown`;
}));

// Event carousels have manual, keyboard, thumbnail, and swipe navigation.
document.querySelectorAll('.event-gallery').forEach(gallery=>{
  const slides=[...gallery.querySelectorAll('.gallery-slide')];
  if(slides.length<2)return;
  const thumbs=[...gallery.querySelectorAll('.gallery-thumb')];
  const status=gallery.querySelector('.gallery-status');
  let current=0;
  function show(index){
    current=(index+slides.length)%slides.length;
    slides.forEach((slide,i)=>{slide.hidden=i!==current;});
    thumbs.forEach((thumb,i)=>thumb.setAttribute('aria-pressed',String(i===current)));
    status.textContent=`Photo ${current+1} of ${slides.length}`;
  }
  gallery.querySelector('[data-gallery-prev]').addEventListener('click',()=>show(current-1));
  gallery.querySelector('[data-gallery-next]').addEventListener('click',()=>show(current+1));
  thumbs.forEach((thumb,i)=>thumb.addEventListener('click',()=>show(i)));
  gallery.addEventListener('keydown',event=>{
    if(event.key==='ArrowRight'){event.preventDefault();show(current+1);}
    if(event.key==='ArrowLeft'){event.preventDefault();show(current-1);}
    if(event.key==='Home'){event.preventDefault();show(0);}
    if(event.key==='End'){event.preventDefault();show(slides.length-1);}
  });
  let startX=null;
  const stage=gallery.querySelector('.gallery-stage');
  stage.addEventListener('touchstart',event=>{startX=event.changedTouches[0].clientX;},{passive:true});
  stage.addEventListener('touchend',event=>{
    if(startX!==null){const delta=event.changedTouches[0].clientX-startX;if(Math.abs(delta)>60)show(current+(delta<0?1:-1));}startX=null;
  },{passive:true});
});

// Browse photos within a homepage event without changing the selected event.
document.querySelectorAll('[data-community-photos]').forEach(gallery=>{
  const photos=[...gallery.querySelectorAll('[data-community-photo]')];
  if(photos.length<2)return;
  const status=gallery.querySelector('.community-photo-status');
  const stage=gallery.querySelector('.community-photo-stage');
  let current=0;
  function show(index){
    const restoreFocus=photos[current].contains(document.activeElement);
    current=(index+photos.length)%photos.length;
    photos.forEach((photo,i)=>{photo.hidden=i!==current;});
    status.textContent=`Photo ${current+1} of ${photos.length}`;
    if(restoreFocus)photos[current].focus({preventScroll:true});
  }
  gallery.querySelector('[data-photo-controls]').hidden=false;
  gallery.querySelector('[data-photo-prev]').addEventListener('click',()=>show(current-1));
  gallery.querySelector('[data-photo-next]').addEventListener('click',()=>show(current+1));
  gallery.addEventListener('keydown',event=>{
    const keys={ArrowRight:current+1,ArrowLeft:current-1,Home:0,End:photos.length-1};
    if(event.key in keys){event.preventDefault();event.stopPropagation();show(keys[event.key]);}
  });
  let touchStart=null;
  stage.addEventListener('touchstart',event=>{
    const touch=event.changedTouches[0];
    touchStart={x:touch.clientX,y:touch.clientY};
  },{passive:true});
  stage.addEventListener('touchend',event=>{
    if(touchStart){
      const touch=event.changedTouches[0];
      const dx=touch.clientX-touchStart.x,dy=touch.clientY-touchStart.y;
      if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(dy))show(current+(dx<0?1:-1));
    }
    touchStart=null;
  },{passive:true});
  stage.addEventListener('touchcancel',()=>{touchStart=null;},{passive:true});
});

// Homepage highlights: event choices, keyboard and swipe, without auto-advance.
document.querySelectorAll('.community-carousel').forEach(carousel=>{
  const slides=[...carousel.querySelectorAll('[data-community-slide]')];
  if(slides.length<2)return;
  const choices=[...carousel.querySelectorAll('[data-community-select]')];
  const status=carousel.querySelector('.community-status');
  const stage=carousel.querySelector('.community-stage');
  let current=0;
  function show(index){
    const restoreFocus=slides[current].contains(document.activeElement);
    current=(index+slides.length)%slides.length;
    slides.forEach((slide,i)=>{slide.hidden=i!==current;});
    choices.forEach((button,i)=>button.setAttribute('aria-pressed',String(i===current)));
    status.textContent=`${current+1} of ${slides.length} · ${choices[current].textContent}`;
    if(restoreFocus)slides[current].querySelector('.community-slide-copy a').focus({preventScroll:true});
  }
  carousel.querySelectorAll('[data-community-controls]').forEach(control=>{control.hidden=false;});
  carousel.querySelector('[data-community-prev]').addEventListener('click',()=>show(current-1));
  carousel.querySelector('[data-community-next]').addEventListener('click',()=>show(current+1));
  choices.forEach((button,i)=>button.addEventListener('click',()=>show(i)));
  carousel.addEventListener('keydown',event=>{
    if(event.target.closest('[data-community-photos]'))return;
    const keys={ArrowRight:current+1,ArrowLeft:current-1,Home:0,End:slides.length-1};
    if(event.key in keys){event.preventDefault();show(keys[event.key]);}
  });
  let touchStart=null;
  stage.addEventListener('touchstart',event=>{
    if(event.target.closest('[data-community-photos]')){touchStart=null;return;}
    const touch=event.changedTouches[0];
    touchStart={x:touch.clientX,y:touch.clientY};
  },{passive:true});
  stage.addEventListener('touchend',event=>{
    if(event.target.closest('[data-community-photos]')){touchStart=null;return;}
    if(touchStart){
      const touch=event.changedTouches[0];
      const dx=touch.clientX-touchStart.x,dy=touch.clientY-touchStart.y;
      if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(dy))show(current+(dx<0?1:-1));
    }
    touchStart=null;
  },{passive:true});
  stage.addEventListener('touchcancel',()=>{touchStart=null;},{passive:true});
  show(0);
});
