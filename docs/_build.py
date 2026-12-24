#!/usr/bin/env python3
"""Build the package home. Run npm run build in reader/ for the complete site."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent

GH_ICON = '''<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg>'''

WEB_ICON = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>'''

def colorize(code: str, lang: str) -> str:
    import html as _html
    esc = _html.escape(code)
    if lang in ("bash", "shell"):
        lines = []
        for line in esc.split("\n"):
            line = re.sub(r"^(\s*)(composer|php|npm|npx)(\b)", r'\1<span class="tok-cmd">\2</span>\3', line)
            line = re.sub(r"(--[a-zA-Z][\w-]*)", r'<span class="tok-flag">\1</span>', line)
            line = re.sub(r"(&quot;.*?&quot;)", r'<span class="tok-str">\1</span>', line)
            lines.append(line)
        return "\n".join(lines)
    if lang in ("php", "css", "blade"):
        esc = re.sub(r"(?m)(//.*?$)", r'<span class="tok-cmt">\1</span>', esc)
        esc = re.sub(
            r"\b(use|return|function|public|final|class|implements|null|bool|true|false|new|static)\b",
            r'<span class="tok-kw">\1</span>',
            esc,
        )
        esc = re.sub(r"(&#x27;.*?&#x27;|&quot;.*?&quot;)", r'<span class="tok-str">\1</span>', esc)
    return esc


def code_panel(title: str, code: str, lang: str = "bash") -> str:
    return f'''<div class="code-panel">
  <header>
    <span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>
    <span>{title}</span>
    <span class="lang">{lang}</span>
  </header>
  <pre><code class="language-{lang}">{colorize(code, lang)}</code></pre>
</div>'''


def screenshot(src: str, alt: str, gallery: bool = False) -> str:
    base = src.replace("images/", "images/responsive/").removesuffix(".png")
    variants = ", ".join(f"{base}-{w}.webp {w}w" for w in (480, 800, 1536))
    sizes = "(max-width: 760px) 100vw, 48vw" if gallery else "(max-width: 768px) 100vw, 736px"
    return (f'<img src="{src}" srcset="{variants}" sizes="{sizes}" width="1536" height="1024" '
            f'alt="{alt}" loading="lazy" decoding="async">')


def partial(name: str) -> str:
    """Static components exported by the Developer library template."""
    return (ROOT / "_library" / f"{name}.txt").read_text(encoding="utf-8")


def author_block(prefix: str) -> str:
    return f'''
<section class="section" id="author">
  <div class="wrap">
    <div class="section-head">
      <div>
        <h2>Maintainer</h2>
        <p>Built &amp; maintained by Ardavan Shamroshan.</p>
      </div>
    </div>
    <div class="author">
      <img src="{prefix}images/responsive/author.webp" alt="Ardavan Shamroshan" width="88" height="88" loading="lazy" decoding="async">
      <div>
        <h3>Ardavan Shamroshan</h3>
        <p>Laravel · Filament · product-minded admin UX. Finder-style explorer for panels that need real file workflows.</p>
        <div class="author-links">
          <a class="chip" href="mailto:shamroshanardavan@gmail.com">shamroshanardavan@gmail.com</a>
          <a class="chip" href="https://ardavanshamroshan.ir" target="_blank" rel="noopener">{WEB_ICON} ardavanshamroshan.ir</a>
          <a class="chip" href="https://github.com/ardavanshamroshan" target="_blank" rel="noopener">{GH_ICON} @ardavanshamroshan</a>
          <a class="chip" href="https://github.com/ardavanshamroshan/filament-file-explorer" target="_blank" rel="noopener">{GH_ICON} Plugin repo</a>
          <a class="chip" href="https://filamentphp.com" target="_blank" rel="noopener">FilamentPHP</a>
        </div>
      </div>
    </div>
  </div>
</section>
'''


def minify_css(s: str) -> str:
    s = re.sub(r"/\*.*?\*/", "", s, flags=re.S)
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s*([{};,>~])\s*", r"\1", s)
    return s.strip()


def minify_html(s: str) -> str:
    s = re.sub(r">\s+<", "><", s)
    s = re.sub(r"\n\s*", "\n", s)
    return s.strip() + "\n"


def shell(title: str, description: str, body: str, prefix: str = "", active: str | None = None, og_image: str = "images/cover.png") -> str:
    css_href = f"{prefix}assets/site.min.css?v=fast1"
    icon = f"{prefix}library/marks/filament-32.png"
    html = f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="https://ardavanshamroshan.github.io/filament-file-explorer/{og_image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{icon}" type="image/png" sizes="32x32">
<link rel="icon" href="{prefix}library/marks/filament.svg" type="image/svg+xml" sizes="any">
<link rel="apple-touch-icon" href="{prefix}library/marks/filament-180.png">
{partial("head")}
<link rel="stylesheet" href="{css_href}">
<link rel="stylesheet" href="{prefix}library/compact.css?v=directory">
</head>
<body data-project="filament" class="plugin-home">
<div class="journal">
{partial("header")}
</div>
{body}
{author_block(prefix)}
<div class="journal">{partial("footer")}</div>
</body>
</html>'''
    return minify_html(re.sub(r'href="guide/#([a-z-]+)"', r'href="guide/\1/"', html))


def build_index():
    body = f'''
<main>
  <div class="journal">{partial("home")}</div>
  <section class="section" id="features">
    <div class="wrap">
      <div class="section-head">
        <div>
          <h2>Explore the plugin</h2>
          <p>Choose how to work with files in a record.</p>
        </div>
        <a class="plugin-action secondary" href="guide/#explorer">Explorer guide</a>
      </div>
      <div class="cards">
        <article class="card"><div class="card-icon">⌘</div><h3>Finder UI</h3><p>Sidebar tree, breadcrumbs, back/forward, responsive toolbar with overflow ⋮ menu.</p></article>
        <article class="card"><div class="card-icon">↑</div><h3>Upload &amp; MIME</h3><p>Drag-and-drop, typed icons (PDF, Office, zip, audio, video), extensions on labels.</p></article>
        <article class="card"><div class="card-icon">⧉</div><h3>Clipboard</h3><p>Copy, cut, paste across folders — scoped to the owner model.</p></article>
        <article class="card"><div class="card-icon">ℹ</div><h3>Get Info</h3><p>Inspector panel for size, MIME, timestamps, and labels.</p></article>
        <article class="card"><div class="card-icon">☰</div><h3>Files table</h3><p>Flat Filament table page for power users who prefer rows over icons.</p></article>
        <article class="card"><div class="card-icon">🛡</div><h3>Authorizer</h3><p>Gate every action with a small contract — no global filesystem free-for-all.</p></article>
      </div>
    </div>
  </section>

  <section class="section" id="screenshots">
    <div class="wrap">
      <div class="section-head">
        <div>
          <h2>Screenshots</h2>
          <p>Grid, list, toolbar, menus, Get Info, table, picker.</p>
        </div>
      </div>
      <div class="bento">
        <figure class="shot shot-lg">
          {screenshot('images/ui-explorer-grid.png', 'Grid view', True)}
          <figcaption><span>Grid view</span><span class="tag">Finder</span></figcaption>
        </figure>
        <figure class="shot shot-md">
          {screenshot('images/ui-explorer-list.png', 'List view', True)}
          <figcaption><span>List view</span><span class="tag">Rows</span></figcaption>
        </figure>
        <figure class="shot shot-md">
          {screenshot('images/ui-toolbar.png', 'Toolbar', True)}
          <figcaption><span>Toolbar</span><span class="tag">Chrome</span></figcaption>
        </figure>
        <figure class="shot shot-sm">
          {screenshot('images/ui-context-menu.png', 'Context menu', True)}
          <figcaption><span>Menus</span><span class="tag">Actions</span></figcaption>
        </figure>
        <figure class="shot shot-wide">
          {screenshot('images/ui-get-info.png', 'Get Info', True)}
          <figcaption><span>Get Info</span><span class="tag">Inspector</span></figcaption>
        </figure>
        <figure class="shot shot-md">
          {screenshot('images/ui-files-table.png', 'Files table', True)}
          <figcaption><span>Files table</span><span class="tag">Filament</span></figcaption>
        </figure>
        <figure class="shot shot-md">
          {screenshot('images/ui-form-picker.png', 'Form picker', True)}
          <figcaption><span>Form picker</span><span class="tag">Modal</span></figcaption>
        </figure>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head">
        <div>
          <h2>Install in minutes</h2>
          <p>Composer → migrate → theme → plugin.</p>
        </div>
      </div>
      {code_panel("terminal", '''composer require ardavan/filament-file-explorer:"^0.5" -W
php artisan filament-file-explorer:install --migrate
php artisan vendor:publish --tag=filament-file-explorer-assets --force''', "bash")}
      <div class="cta-band" style="margin-top:1.5rem">
        <div>
          <h2>Ready for your panel?</h2>
          <p>Explore installation, file browsing and authorization.</p>
        </div>
        <div class="cta-row">
          <a class="plugin-action" href="guide/#installation">Get started</a>
          <a class="plugin-action secondary" href="https://packagist.org/packages/ardavan/filament-file-explorer" target="_blank" rel="noopener">Packagist</a>
        </div>
      </div>
    </div>
  </section>
</main>
'''
    (ROOT / "index.html").write_text(
        shell(
            "Filament File Explorer — Finder-style files for Filament",
            "Finder-style file explorer plugin for Filament v4 and v5, powered by Spatie Media Library.",
            body,
            prefix="",
            active="home",
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    css = (ROOT / "assets" / "site.css").read_text(encoding="utf-8")
    (ROOT / "assets" / "site.min.css").write_text(minify_css(css), encoding="utf-8")
    build_index()
    print("Built package home")
