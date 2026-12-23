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

function searchLabels() {
  const fa=document.documentElement.lang.startsWith('fa') || !!document.querySelector('.journal[dir=rtl]')
  const key=document.querySelector('[data-project]')?.dataset.project || 'library'
  const names={
    data:['Database Engineering','مهندسی پایگاه داده'],systems:['System Design','طراحی سیستم'],
    patterns:['Design Patterns','الگوهای طراحی'],ai:['AI Skills','مهارت‌های هوش مصنوعی'],
    filament:['Filament File Explorer'],pydd:['pydd'],pydump:['pydump']
  }
  const name=names[key]
  const scope=name ? name[0]+' docs' : 'developer library'
  const title=name?.[1] || name?.[0] || 'کتابخانهٔ توسعه‌دهنده'
  return fa ? {
    dir:'rtl',short:'جستجو در '+title,label:name?'جستجو در مستندات '+title:'جستجو در کتابخانه',close:'بستن جستجو',
    hint:!name?'دوره‌ها، بسته‌ها و راهنماها را جستجو کنید.':'صفحه‌ها، بخش‌ها و مثال‌های '+title+' را جستجو کنید.',empty:'نتیجه‌ای پیدا نشد.'
  } : {
    dir:'ltr',short:'Search '+(name?.[0] || 'the library'),label:'Search the '+scope,close:'Close search',
    hint:name ? 'Search pages, sections, and examples in the '+scope+'.' :
      'Search courses, packages, and guides in the developer library.',empty:'No results found.'
  }
}

function placeholder(labels) {
  return matchMedia('(max-width:380px)').matches ? labels.short : labels.label
}

function describeSearch(panel,input,close) {
  const labels=searchLabels()
  panel.dir=labels.dir
  input.placeholder=placeholder(labels)
  input.setAttribute('aria-label',labels.label)
  close.setAttribute('aria-label',labels.close)
  close.title=labels.close
  const hint=document.createElement('p')
  hint.className='search-hint'
  hint.setAttribute('role','status')
  hint.textContent=labels.hint
  input.closest('form').after(hint)
  return {labels,hint}
}

// VitePress mounts the search overlay lazily as a direct child of body.
function observeReaderSearch() {
  const observer=new MutationObserver(()=>{
    const input=document.getElementById('localsearch-input')
    const panel=input?.closest('.shell')
    if(!panel || panel.querySelector('.search-hint'))return
    const close=panel.querySelector('.back-button')
    close.type='button'
    close.textContent='ESC'
    const {labels}=describeSearch(panel,input,close)
    panel.querySelector('#localsearch-label').setAttribute('aria-label',labels.label)
  })
  observer.observe(document.body,{childList:true})
  return ()=>observer.disconnect()
}

// Material keeps its search input in the sidebar while the dialog is closed.
export function setupPackageSearch() {
  const toggle=document.getElementById('__search')
  const panel=document.querySelector('.md-search__inner')
  if(!panel || !toggle)return
  const input=panel.querySelector('input')
  const original=input.placeholder
  const close=document.createElement('button')
  close.type='button'
  close.className='search-escape'
  close.textContent='ESC'
  close.onclick=()=>toggle.click()
  input.form.append(close)
  const {labels}=describeSearch(panel,input,close)
  function update(){
    input.placeholder=toggle.checked ? placeholder(labels) : original
    if(toggle.checked)input.focus()
    else if(input.value)input.form.reset()
  }
  toggle.addEventListener('change',update)
  update()
  document.addEventListener('keydown',e=>{
    if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){
      e.preventDefault()
      if(!toggle.checked)toggle.click()
      input.focus()
    }
  })
}

function directorySearch(){
  const box=document.createElement('dialog')
  box.className='search-dialog'
  box.innerHTML=`<form class="search-box">
    <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><circle cx="10.5" cy="10.5" r="7"/><path d="m16 16 5 5"/></svg>
    <input type="search" autofocus autocomplete="off" spellcheck="false" role="combobox" aria-autocomplete="list" aria-controls="directory-results" aria-expanded="false">
    <button class="search-escape" type="button">ESC</button>
  </form><ul class="results" role="listbox" id="directory-results"></ul>`
  document.body.append(box)
  const input=box.querySelector('input'),results=box.lastChild,close=box.querySelector('button')
  const {labels,hint}=describeSearch(box,input,close)
  box.setAttribute('aria-label',labels.label)
  let selected
  function select(item,scroll=false){
    if(selected===item)return
    selected?.setAttribute('aria-selected','false')
    selected=item
    if(!item)return input.removeAttribute('aria-activedescendant')
    selected.setAttribute('aria-selected','true')
    input.setAttribute('aria-activedescendant',item.id)
    if(scroll)item.scrollIntoView({block:'nearest'})
  }
  function match() {
    results.replaceChildren()
    const query=input.value.toLowerCase().trim()
    if(query)for(const entry of document.querySelectorAll('.topics li a, [data-doc-link]')){
      const slug=entry.dataset.docLink
      const extra=slug ? document.querySelector('[data-doc-panel="'+slug+'"]')?.textContent : ''
      if(!(entry.textContent+' '+(extra||'')).toLowerCase().includes(query))continue
      const a=document.createElement('a')
      a.href=entry.href
      a.textContent=(entry.querySelector('h3')||entry).textContent.trim()
      a.tabIndex=-1
      a.onclick=()=>box.close()
      const li=document.createElement('li')
      li.id='directory-result-'+results.childElementCount
      li.setAttribute('role','option')
      li.onpointermove=()=>select(li)
      li.append(a)
      results.append(li)
    }
    const found=!!results.childElementCount
    hint.hidden=found
    hint.textContent=found?'':query?labels.empty:labels.hint
    input.setAttribute('aria-expanded',String(found))
    results.scrollTop=0
    select(results.firstElementChild)
  }
  input.oninput=match
  input.onkeydown=e=>{
    if(e.isComposing)return
    if(e.key==='Escape'){e.preventDefault();box.close();return}
    if(!selected)return
    if(e.key==='ArrowDown'||e.key==='ArrowUp'){
      e.preventDefault()
      select(e.key==='ArrowDown' ? selected.nextElementSibling||results.firstElementChild :
        selected.previousElementSibling||results.lastElementChild,true)
    }
  }
  input.form.onsubmit=e=>{e.preventDefault();selected?.firstChild.click()}
  close.onclick=()=>box.close()
  box.onclick=e=>{if(e.target===box)box.close()}
  return {box,open:()=>{input.placeholder=placeholder(labels);input.value='';match();box.showModal();input.focus()}}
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
    all('.topic-group').forEach(group=>{
      group.hidden=id!=='all' && id!==group.id
      group.querySelector('.section-label').hidden=id!=='all'
    })
    all('.filters button').forEach(b=>{
      const active=b.dataset.filter===id
      b.setAttribute('aria-pressed',String(active))
      if(active){
        title.textContent=id==='all'?title.dataset.original:b.querySelector('.filter-label').textContent
        title.nextElementSibling.textContent=b.querySelector('.item-count').textContent
      }
    })
    setSections(get('.frame > .path-trail ol'),id==='all'?[]:[{label:title.textContent}])
    const extra=get('.featured')
    if(extra)extra.hidden=id!=='all'
  }
  function followHash(){
    if(!get('.frame > .path-trail'))return syncHeading()
    const group=document.getElementById(location.hash.slice(1))?.closest('.topic-group')?.id
    filter(group || 'all')
    if(group)get('.filters').scrollIntoView()
    else if(['#overview','#screenshots','#features','#about','#topics'].includes(location.hash)) {
      const label=get(location.hash==='#topics'?'#archive-title':location.hash+' h2')?.textContent
      if(label)setSections(get('.frame > .path-trail ol'),[{label}])
      // Restoring hidden groups moves targets below the catalog.
      document.getElementById(location.hash.slice(1))?.scrollIntoView()
    }
  }
  const directory=searchDocs ? null : directorySearch()
  const stop=searchDocs ? observeReaderSearch() : ()=>directory.box.remove()
  const openSearch=searchDocs || directory.open
  // Localized indexes use the same section ids, including the active filter.
  function syncLanguageTarget(picker){
    const other=picker.querySelector('[data-alternate]')
    if(other)other.hash=location.hash
  }
  const openMenu=()=>get('.languages[open],.explore-menu[open]')
  listen(document,'keydown',e=>{
    const menu=openMenu()
    if(e.key==='Escape' && menu){
      menu.open=false
      menu.querySelector('summary').focus()
    }
    if(e.key==='ArrowDown' && e.target.closest('.languages summary,.explore-menu summary')){
      e.preventDefault()
      const picker=e.target.closest('details')
      syncLanguageTarget(picker)
      picker.open=true
      picker.querySelector('a')?.focus()
    }
    if(directory&&!directory.box.open&&!e.target.closest('input,textarea,[contenteditable]')&&(e.key==='/'||((e.metaKey||e.ctrlKey)&&e.key==='k'))){
      e.preventDefault();openSearch()
    }
  })
  listen(document,'focusin',e=>{
    const menu=openMenu()
    if(menu && !menu.contains(e.target))menu.open=false
  })
  listen(document,'click',e=>{
    const t=e.target
    const picker=t.closest('.languages')
    if(picker && t.closest('summary'))syncLanguageTarget(picker)
    const menu=openMenu()
    if(menu && (!menu.contains(t) || t.closest('a')))menu.open=false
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
  return ()=>{ac.abort();stop()}
}
