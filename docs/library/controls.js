// The server renders the page path. A fragment can add one or more heading levels.
function setSections(list, sections) {
  if(!list)return
  const page=list.querySelector('[data-index]') || list.lastElementChild
  if(!page.dataset.index)page.dataset.index=page.textContent
  while(page.nextElementSibling)page.nextElementSibling.remove()
  const path=[{label:page.dataset.index,url:location.pathname+location.search},...sections]
  path.forEach(({label,url},i)=>{
    const step=i?document.createElement('li'):page
    const name=document.createElement('bdi')
    name.textContent=label
    if(i===path.length-1) {
      step.setAttribute('aria-current','page')
      step.replaceChildren(name)
    } else {
      const a=document.createElement('a')
      a.href=url
      a.target='_self'
      a.append(name)
      step.removeAttribute('aria-current')
      step.replaceChildren(a)
    }
    if(i)list.append(step)
  })
}

export function syncHeading() {
  const list=document.querySelector('.VPDoc .path-trail ol,.md-content .path-trail ol')
  if(!list)return
  let id
  try {id=decodeURIComponent(location.hash.slice(1))} catch {id=''}
  const target=document.getElementById(id)
  const levels=[]
  if(target?.matches('h2,h3,h4,h5,h6')){
    for(const heading of document.querySelectorAll(':is(.vp-doc,.md-content) :is(h2,h3,h4,h5,h6)[id]')){
      const level=Number(heading.tagName.slice(1))
      const copy=heading.cloneNode(true)
      copy.querySelectorAll('.header-anchor,.headerlink,.VPBadge,button,[aria-hidden]').forEach(el=>el.remove())
      const label=copy.textContent.replace(/[\u200b¶]/g,'').trim()
      levels.length=level
      if(label)levels[level]={label,url:'#'+encodeURIComponent(heading.id)}
      if(heading===target)break
    }
  }
  setSections(list,levels.filter(Boolean))
}

export function connect({switchTheme,searchDocs}={}) {
  const root=document.documentElement
  const get=sel=>document.querySelector(sel)
  const all=sel=>Array.from(document.querySelectorAll(sel))
  if(!/Mac|iPhone|iPad/.test(navigator.platform)){
    const mod=get('.open-search kbd span')
    if(mod){mod.textContent='Ctrl';mod.classList.add('ctrl')}
  }
  const ac=new AbortController()
  const listen=(el,name,fn)=>el.addEventListener(name,fn,{signal:ac.signal})
  function filter(id) {
    const title=get('#archive-title')
    if(!title)return
    title.dataset.original ||= title.textContent
    all('.topics li').forEach(el=>el.hidden=id!=='all' && id!==el.dataset.group)
    all('.filters button').forEach(b=>{
      const active=b.dataset.filter===id
      b.setAttribute('aria-pressed',String(active))
      if(active)title.textContent=id==='all'?title.dataset.original:b.textContent
    })
    setSections(get('.frame > .path-trail ol'),id==='all'?[]:[{label:title.textContent}])
    const extra=get('.featured')
    if(extra)extra.hidden=id!=='all'
  }
  function followHash(){
    if(!get('.frame > .path-trail'))return syncHeading()
    const row=document.getElementById(location.hash.slice(1))?.closest('li[data-group]')
    const group=row?.dataset.group
    filter(group || 'all')
    if(row)row.scrollIntoView()
    else if(['#overview','#screenshots','#features','#about','#topics'].includes(location.hash)) {
      const label=get(location.hash+' h2')?.textContent
      if(label)setSections(get('.frame > .path-trail ol'),[{label}])
    }
  }
  const box=document.createElement('dialog')
  box.className='journal search-dialog'
  box.innerHTML='<form method="dialog" class="search-box"><span class="lens" aria-hidden="true"></span><input type="search" aria-label="Search" placeholder="Search articles and topics…" autofocus><button aria-label="Close search">×</button></form><p class="search-status" role="status"></p><ul class="results"></ul>'
  document.body.append(box)
  const input=box.querySelector('input'),results=box.lastChild
  function match() {
    results.replaceChildren()
    const links=all('.topics li a, [data-doc-link]')
    for(const entry of links) {
      const slug=entry.dataset.docLink
      const extra=slug ? get('[data-doc-panel="'+slug+'"]')?.textContent : ''
      if(!(entry.textContent+extra).toLowerCase().includes(input.value.toLowerCase().trim())) continue
      const a=document.createElement('a')
      a.href=entry.href
      a.textContent=(entry.querySelector('h3')||entry).textContent
      a.onclick=()=>box.close()
      const li=document.createElement('li')
      li.append(a); results.append(li)
    }
    box.querySelector('.search-status').textContent=results.childElementCount?'Search results':'No results'
  }
  function openSearch() {
    if(searchDocs)return searchDocs()
    input.value='';match();box.showModal();input.focus()
  }
  input.oninput=match
  box.querySelector('form').onsubmit=e=>{
    if(document.activeElement===input && input.value.trim()) {e.preventDefault();results.querySelector('a')?.click()}
  }
  box.onclick=e=>{if(e.target===box)box.close()}
  listen(document,'keydown',e=>{
    if(e.key==='Escape')get('.languages')?.removeAttribute('open')
    if(!searchDocs&&!box.open&&!e.target.closest('input,textarea,[contenteditable]')&&(e.key==='/'||((e.metaKey||e.ctrlKey)&&e.key==='k'))){
      e.preventDefault();openSearch()
    }
  })
  listen(document,'click',e=>{
    const t=e.target
    if(!t.closest('.languages summary'))get('.languages')?.removeAttribute('open')
    if(t.closest('.open-search'))openSearch()
    if(t.closest('.to-top'))window.scrollTo(0,0)
    if(t.closest('.switch-theme')){
      if(switchTheme)return switchTheme()
      const mode=root.classList.toggle('dark')?'dark':'light'
      try{localStorage.setItem('vitepress-theme-appearance',mode)}catch{}
    }
    const b=t.closest('[data-filter]')
    if(b) {
      const group=b.dataset.filter
      filter(group)
      const hash=group==='all'?'':'#'+group
      if(location.hash!==hash)history.pushState(history.state,'',location.pathname+location.search+hash)
    }
    const link=t.closest('a[href*="#"]')
    if(link && link.pathname===location.pathname && link.hash===location.hash)followHash()
  })
  listen(window,'hashchange',followHash)
  if(location.hash)followHash()
  return ()=>{ac.abort();box.remove()}
}
