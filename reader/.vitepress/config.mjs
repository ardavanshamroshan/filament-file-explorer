import { defineConfig } from 'vitepress'
import { persianMarkdown } from 'ai-skills/docs/.vitepress/theme/bidi.mjs'
import { project } from 'ai-skills/docs/.vitepress/theme/library.mjs'
import { repo, title, locales, head } from '../book.mjs'

const base = '/' + repo + '/'
const mark = base + 'library/marks/' + project(repo)
const search = { provider: 'local', options: {
  detailedView: true, disableQueryPersistence: true,
  locales: { fa: { translations: {
    button: { buttonText: 'جستجو', buttonAriaLabel: 'جستجو' },
    modal: {
      displayDetails: 'نمایش جزئیات', resetButtonTitle: 'پاک کردن',
      backButtonTitle: 'بازگشت', noResultsText: 'نتیجه‌ای نبود',
      footer: { selectText: 'انتخاب', navigateText: 'جابه‌جایی', closeText: 'بستن' }
    }
  } } }
} }
export default defineConfig({
  srcDir: 'pages', assetsDir: 'reader-assets', base, title,
  description: title + ' documentation',
  router: { prefetchLinks: false },
  appearance: 'light', cleanUrls: true,
  head: [
    ['link', { rel: 'stylesheet', href: base + 'library/reader.min.css?v=2f64f0c' }],
    ['link', { rel: 'icon', href: mark + '-32.png', sizes: '32x32' }],
    ['link', { rel: 'icon', href: mark + '.svg', type: 'image/svg+xml' }],
    ['link', { rel: 'apple-touch-icon', href: mark + '-180.png' }],
    ...head
  ],
  transformHead({ pageData }) {
    if (pageData.isNotFound) return []
    const path = pageData.relativePath.replace(/index\.md$/, '')
    const root = 'https://ardavanshamroshan.github.io' + base
    const links = [['link', { rel: 'canonical', href: root + path }]]
    if (locales.fa) {
      for (const lang of ['en', 'fa']) {
        const href = root + (lang === 'fa' ? 'fa/' : '') + path.replace(/^fa\//, '')
        links.push(['link', { rel: 'alternate', hreflang: lang, href }])
      }
    }
    return links
  },
  themeConfig: {
    logo: '/library/marks/' + project(repo) + '.svg', siteTitle: title, search,
    socialLinks: [{ icon: 'github', link: 'https://github.com/ardavanshamroshan/' + repo }],
    nav: [{ text: 'GitHub', link: 'https://github.com/ardavanshamroshan/' + repo }],
    outline: { label: 'On this page', level: [2, 3] }
  },
  locales,
  markdown: {
    config: persianMarkdown,
    theme: { light: 'github-light-high-contrast', dark: 'github-dark' },
    lineNumbers: true
  }
})
