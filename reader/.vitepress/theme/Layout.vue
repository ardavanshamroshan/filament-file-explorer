<script setup>
import DefaultTheme from 'vitepress/theme-without-fonts'
import { useData, withBase } from 'vitepress'
import { computed, onMounted, onUnmounted, ref, watch, nextTick } from 'vue'
import { navigation, project } from 'ai-skills/docs/.vitepress/theme/library.mjs'
import { ancestry, breadcrumb } from 'ai-skills/docs/.vitepress/theme/breadcrumbs.mjs'
import { connect, syncHeading } from 'ai-skills/docs/.vitepress/theme/controls.mjs'

const { Layout } = DefaultTheme
const { lang, page, isDark, site, theme } = useData()
const fa = computed(() => lang.value.startsWith('fa'))
const repo = withBase('/').split('/').filter(Boolean).pop()
const activeTrack = project(repo)
const home = computed(() => withBase(fa.value ? '/fa/' : '/'))
const tracks = [
  ['filament', 'File Explorer', '/filament-file-explorer/guide/#explorer'],
  ['pydd', 'pydd', '/pydd/getting-started/'],
  ['pydump', 'pydump', '/pydump/getting-started/']
]
function lesson(path) {
  return fa.value ? path.replace(/^\/(pydd|pydump)\//, '/$1/fa/') : path
}
const route = computed(() => '/' + page.value.relativePath.replace(/index\.md$/, ''))
const alternate = computed(() => {
  if (!site.value.locales?.fa || page.value.isNotFound) return ''
  return withBase(fa.value ? route.value.slice(3) : '/fa' + route.value)
})
const trail = computed(() => {
  const links = ancestry(repo, fa.value)
  links.push([site.value.title, home.value])
  const group = theme.value.sidebar.find(g => g.items.some(i => i.link === route.value))
  if (group?.section) links.push([group.text, home.value + '#' + group.section])
  return breadcrumb(links, page.value.title, fa.value)
})

// Same document slots and mobile tab placement as the course reader.
const mobileTarget = ref(null)
let disconnect, media
function positionTabs() {
  mobileTarget.value = media?.matches ? document.querySelector('.VPLocalNav .container') : null
}
onMounted(() => {
  media = window.matchMedia('(max-width:959px)')
  media.addEventListener('change', positionTabs)
  positionTabs()
  disconnect = connect({
    switchTheme: () => { isDark.value = !isDark.value },
    searchDocs: () => document.querySelector('.VPNavBarSearch button')?.click()
  })
})
watch(() => page.value.relativePath, () => nextTick(() => { positionTabs(); syncHeading(); copied.value = '' }))
onUnmounted(() => { disconnect?.(); media?.removeEventListener('change', positionTabs) })
function closeSidebar(event) {
  if (event.target.closest('.VPSidebar.open a[href]')) document.querySelector('.VPBackdrop')?.click()
}
function choose(event) {
  if (event.target.value) location.assign(event.target.value)
}
const copied = ref('')
async function copyMarkdown() {
  try {
    const source = await fetch(withBase('/reader-source/' + page.value.relativePath))
    if (!source.ok) throw Error(source.statusText)
    await navigator.clipboard.writeText(await source.text())
    copied.value = fa.value ? 'کپی شد' : 'Copied'
  } catch {
    copied.value = fa.value ? 'کپی نشد' : 'Copy unavailable'
  }
  setTimeout(() => { copied.value = '' }, 1800)
}
</script>

<template>
  <Layout :data-project="activeTrack" @click.capture="closeSidebar">
    <template #nav-bar-content-before>
      <nav class="VPNavBarMenu library-links" :aria-label="fa?'کتابخانهٔ توسعه‌دهنده':'Developer library'" v-html="navigation(fa,repo)" />
    </template>
    <template #nav-bar-content-after>
      <a class="reader-study-link" :href="home" target="_self">{{ fa?'فهرست مستندات':'Package index' }}</a>
    </template>
    <template #doc-before>
      <div class="lang-tabs">
        <Teleport :disabled="!mobileTarget" :to="mobileTarget || 'body'">
          <nav class="reader-doc-controls" :aria-label="fa?'بسته‌ها':'Packages'">
            <a v-for="[key,label,path] in tracks" :key="key" class="reader-track" :data-tone="key"
               :aria-current="activeTrack===key?'page':undefined" target="_self" :href="lesson(path)">{{ label }}</a>
            <label v-if="alternate" class="reader-edition-select">
              <select :aria-label="fa?'تغییر زبان':'Language'" @change="choose"><option value="">{{ fa?'فارسی':'English' }}</option><option :value="alternate">{{ fa?'English':'فارسی' }}</option></select>
            </label>
          </nav>
        </Teleport>
      </div>
      <div v-html="trail" />
    </template>
    <template #not-found>
      <main class="missing-page"><div v-html="trail" /><h1>404</h1>
        <a :href="home">{{ fa?'فهرست مستندات':'Package index' }}</a>
      </main>
    </template>
    <template #aside-outline-before>
      <button class="reader-markdown" @click="copyMarkdown">{{ copied || (fa?'کپی مارک‌داون':'Copy as markdown') }}</button>
    </template>
  </Layout>
</template>
