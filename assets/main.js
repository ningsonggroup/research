(function(){
  const toggle=document.querySelector('.menu-toggle');
  const nav=document.querySelector('.nav-links');
  if(toggle&&nav){
    toggle.addEventListener('click',()=>{const open=nav.classList.toggle('open');toggle.setAttribute('aria-expanded',String(open));toggle.textContent=open?'Close':'Menu';});
    nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{nav.classList.remove('open');toggle.setAttribute('aria-expanded','false');toggle.textContent='Menu';}));
  }
  const search=document.querySelector('#pub-search');
  const yearButtons=[...document.querySelectorAll('[data-year-filter]')];
  const pubs=[...document.querySelectorAll('.publication-row')];
  const empty=document.querySelector('.empty-results');
  if(pubs.length){
    let currentYear='all';
    function apply(){
      const q=(search?.value||'').trim().toLocaleLowerCase();let visible=0;
      pubs.forEach(el=>{const yearMatch=currentYear==='all'||el.dataset.year===currentYear;const textMatch=!q||el.textContent.toLocaleLowerCase().includes(q);const show=yearMatch&&textMatch;el.hidden=!show;if(show)visible++;});
      if(empty)empty.style.display=visible?'none':'block';
    }
    search?.addEventListener('input',apply);
    yearButtons.forEach(b=>b.addEventListener('click',()=>{currentYear=b.dataset.yearFilter;yearButtons.forEach(el=>{el.classList.toggle('active',el===b);el.setAttribute('aria-pressed',String(el===b))});apply();}));
  }
})();
