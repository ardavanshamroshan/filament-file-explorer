export function connect({switchTheme,searchDocs}={}) {
  const root=document.documentElement
  const select=sel=>document.querySelector(sel)
  const all=sel=>Array.from(document.querySelectorAll(sel))
  const ac=new AbortController()
  const listen=(el,name,fn)=>el.addEventListener(name,fn,{signal:ac.signal})
  function filter(id) {
    all('.dl-group').forEach(el=>el.hidden=id!=='all' && id!==el.id)
    all('.dl-tabs button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter===id)))
  }
  function closeMenu() {
    select('.dl-bar')?.classList.remove('dl-open')
    select('.dl-menu')?.setAttribute('aria-expanded','false')
  }
  const box=document.createElement('dialog')
  box.className='dl dl-dialog'
  box.innerHTML='<form method="dialog"><input type="search" aria-label="Search" placeholder="Search the library" autofocus><button>Close</button></form><div class="dl-results"></div>'
  document.body.append(box)
  const input=box.querySelector('input'),results=box.lastChild
  function match() {
    results.replaceChildren()
    const links=all('.dl-entry, [data-doc-link]')
    for(const entry of links) {
      const slug=entry.dataset.docLink
      const extra=slug ? select('[data-doc-panel="'+slug+'"]')?.textContent : ''
      if(!(entry.textContent+extra).toLowerCase().includes(input.value.toLowerCase().trim())) continue
      const a=document.createElement('a')
      a.href=entry.href
      a.textContent=(entry.querySelector('h3')||entry).textContent+' ↗'
      a.onclick=()=>box.close()
      results.append(a)
    }
    if(!results.childElementCount) results.textContent='No matches. Try another term.'
  }
  function openSearch() {
    if(searchDocs) return searchDocs()
    input.value=''; match();box.showModal();input.focus()
  }
  input.oninput=match
  box.querySelector('form').onsubmit=e=>{
    if(document.activeElement===input && input.value.trim()) {e.preventDefault();results.querySelector('a')?.click()}
  }
  box.onclick=e=>{if(e.target===box) box.close()}
  listen(document,'keydown',e=>{
    if(e.key==='Escape'){
      closeMenu()
      if(box.open){e.preventDefault();box.close()}
      select('.dl-languages')?.removeAttribute('open')
    }
    if(!searchDocs && !box.open && !e.target.closest('input,textarea,[contenteditable]') && (e.key==='/'||((e.metaKey||e.ctrlKey)&&e.key==='k'))){
      e.preventDefault();openSearch()
    }
  })
  listen(document,'click',e=>{
    const t=e.target
    if(!t.closest('.dl-languages summary'))select('.dl-languages')?.removeAttribute('open')
    if(t.closest('.dl-menu')){
      const opened=select('.dl-bar').classList.toggle('dl-open')
      select('.dl-menu').setAttribute('aria-expanded',String(opened))
    }else closeMenu()
    if(t.closest('.dl-find'))openSearch()
    if(t.closest('.dl-up'))window.scrollTo(0,0)
    if(t.closest('.dl-theme')){
      if(switchTheme)return switchTheme()
      const mode=root.classList.toggle('dark')?'dark':'light'
      try{localStorage.setItem('vitepress-theme-appearance',mode)}catch{}
    }
    const b=t.closest('[data-filter]')
    if(b)filter(b.dataset.filter)
    if(t.closest('a[href*="#"]'))filter('all')
  })
  listen(window,'hashchange',()=>filter('all'))
  return ()=>{ac.abort();box.remove()}
}
