import { build } from 'vitepress'
import { cpSync, copyFileSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs'
import { repo, output, prepare } from './book.mjs'

const dist = '.vitepress/dist'
rmSync('pages', { recursive: true, force: true })
prepare()
await build('.')
mkdirSync(dist + '/library', { recursive: true })
copyFileSync('node_modules/ai-skills/docs/public/library/site.min.css', dist + '/library/reader.min.css')
// The clipboard receives portable Markdown, including links outside this reader.
const origin = 'https://ardavanshamroshan.github.io'
for (const path of readdirSync('pages', { recursive: true })) {
  if (!path.endsWith('.md')) continue
  const source = readFileSync('pages/' + path, 'utf8')
  const markdown = source.split(/(^```[^\n]*\n[\s\S]*?^```[ \t]*$)/m).map((text, i) => i % 2 ? text : text
    .replace(/^(#{1,6} .+?) \{#[^}]+\}$/gm, '$1')
    .replace(/\]\(\/(?!\/)/g, '](' + origin + '/' + repo + '/')
    .replace(/<figure>\s*<img :src="'([^']+)'" [^>]+alt="([^"]*)"[^>]*>\s*<figcaption>([^<]+)<\/figcaption>\s*<\/figure>/g,
      '![$2](' + origin + '$1)\n\n*$3*')
  ).join('')
  const target = dist + '/reader-source/' + path
  mkdirSync(target.slice(0, target.lastIndexOf('/')), { recursive: true })
  writeFileSync(target, markdown)
}
for (const folder of ['reader-assets', 'reader-source']) {
  rmSync(output + '/' + folder, { recursive: true, force: true })
}
cpSync(dist, output, { recursive: true })
writeFileSync(output + '/.nojekyll', '')
