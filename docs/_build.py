#!/usr/bin/env python3
"""Build Filament-branded docs: home + SPA guide (hash nav, no reload)."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
GUIDE = ROOT / "guide"

COVER_URL = "../images/cover.png"

GH_ICON = '''<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg>'''

WEB_ICON = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>'''

PAGES = [
    ("overview", "Overview"),
    ("installation", "Installation"),
    ("explorer", "Explorer"),
    ("files-table", "Files table"),
    ("form-picker", "Form picker"),
    ("authorization", "Authorization"),
    ("helpers", "Helpers & usage"),
    ("configuration", "Configuration"),
]

GUIDE_LEADS = {
    "overview": "What you get: Finder UI, table, picker, authorizer, generators.",
    "installation": "Composer, Media Library, theme source, plugin registration.",
    "explorer": "Grid/list, toolbar, context menu, Get Info, clipboard.",
    "files-table": "Flat Filament table over the file-explorer collection.",
    "form-picker": "Modal picker to attach explorer media into forms.",
    "authorization": "Gate browse / upload / rename / delete with a small contract.",
    "helpers": "Trait helpers, Livewire props, facade, CLI generators.",
    "configuration": "Publish config for collection, disk, upload rules, UI.",
}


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


def shot(src: str, caption: str, tag: str) -> str:
    return f'''<figure class="shot">
  {screenshot(src, caption)}
  <figcaption><span>{caption}</span><span class="tag">{tag}</span></figcaption>
</figure>'''


def guide_bodies() -> dict[str, str]:
    img = "../images"
    return {
        "overview": f"""
<p>Filament File Explorer adds a Finder-style file manager to your Filament panel, backed by Spatie Media Library and scoped per owner record.</p>
{shot(f'{img}/ui-explorer-grid.png', 'Explorer grid', 'UI')}
{shot(COVER_URL, 'Package cover', 'Cover')}
<h2>Surfaces</h2>
<ul>
  <li><strong>Explorer page</strong> — sidebar tree, grid/list, toolbar, context menu, Get Info, clipboard</li>
  <li><strong>Files table</strong> — flat Filament table for power users</li>
  <li><strong>Form picker</strong> — attach explorer media into forms</li>
  <li><strong>Authorizer</strong> — gate every action with a small contract</li>
</ul>
<h2>Requirements</h2>
<ul>
  <li>PHP 8.2+</li>
  <li>Laravel 11–13</li>
  <li>Filament 4 or 5</li>
  <li>Spatie Media Library</li>
</ul>
""",
        "installation": f"""
<p>Install the package, run Media Library migrations, then register the Filament plugin.</p>
{code_panel("terminal", '''composer require ardavan/filament-file-explorer:"^0.5" -W

php artisan vendor:publish --provider="Spatie\\\\MediaLibrary\\\\MediaLibraryServiceProvider" --tag="medialibrary-migrations"
php artisan filament-file-explorer:install --migrate
php artisan vendor:publish --tag=filament-file-explorer-assets --force''', "bash")}

<h2>Panel registration</h2>
{code_panel("AdminPanelProvider.php", '''use Ardavan\\\\FilamentFileExplorer\\\\FilamentFileExplorerPlugin;

public function panel(Panel $panel): Panel
{{
    return $panel
        ->viteTheme('resources/css/filament/admin/theme.css')
        ->plugin(FilamentFileExplorerPlugin::make());
}}''', "php")}

<h2>Theme (required)</h2>
<p>Explorer Blade views use Tailwind utilities. Source the package views and rebuild.</p>
{code_panel("resources/css/filament/admin/theme.css", '''@import '../../../../vendor/filament/filament/resources/css/theme.css';

@source '../../../../app/Filament/**/*';
@source '../../../../resources/views/filament/**/*';
@source '../../../../vendor/ardavan/filament-file-explorer/resources/views/**/*.blade.php';''', "css")}
{code_panel("build", '''npm run build
php artisan filament:assets''', "bash")}

{shot(COVER_URL, 'Theme + assets ready', 'Cover')}

<h2>Fast path</h2>
<ol>
  <li>Model: <code>use HasFileExplorer</code></li>
  <li><code>php artisan filament-file-explorer:make-folder-migration {{table}}</code> → migrate</li>
  <li><code>php artisan filament-file-explorer:make-page {{Resource}}</code></li>
  <li>Optional: <code>php artisan filament-file-explorer:make-authorizer</code></li>
</ol>

<h2>Stubs</h2>
<p>Generators use package stubs by default. Publish only when you want to customize output:</p>
{code_panel("stubs", '''php artisan vendor:publish --tag=filament-file-explorer-stubs
# or
php artisan filament-file-explorer:install --stubs''', "bash")}
""",
        "explorer": f"""
<p>Full Finder-style surface: sidebar tree, grid/list, toolbar, clipboard, Get Info, context menu.</p>
{shot(f'{img}/ui-explorer-grid.png', 'Grid view', 'MIME')}
{shot(f'{img}/ui-explorer-list.png', 'List view', 'Rows')}
{shot(f'{img}/ui-toolbar.png', 'Toolbar', 'Chrome')}
{shot(f'{img}/ui-context-menu.png', 'Context menu', 'Actions')}
{shot(f'{img}/ui-get-info.png', 'Get Info', 'Inspector')}

<h2>Embed Livewire</h2>
{code_panel("blade", '''@livewire('filament-file-explorer::file-explorer', [
    'scopeKey' => $record->fileExplorerScopeKey(),
    'rootFolderId' => $record->fileExplorerRootFolderId(),
], key('fe-'.$record->getKey()))''', "php")}

<h2>Resource pages</h2>
<p>Generate and register pages via the resource concern:</p>
{code_panel("Resource", '''use Ardavan\\\\FilamentFileExplorer\\\\Resources\\\\Concerns\\\\HasFileExplorerResource;

public static function getPages(): array
{{
    return [
        // ...
        ...static::getFileExplorerPages(
            Pages\\\\ManageProjectFiles::class,
            Pages\\\\ListProjectFiles::class,
        ),
    ];
}}''', "php")}
{code_panel("CLI", "php artisan filament-file-explorer:make-page ProjectResource", "bash")}
""",
        "files-table": f"""
<p>Flat Filament table of media in the <code>file-explorer</code> collection — filters, bulk actions, downloads.</p>
{shot(f'{img}/ui-files-table.png', 'Files table', 'Filament')}

<h2>When to use</h2>
<ul>
  <li>Operators who prefer rows over icons</li>
  <li>Bulk download / delete across folders</li>
  <li>Quick search by filename / MIME</li>
</ul>

<h2>Generated page</h2>
<p><code>make-page</code> can emit a list page that uses <code>InteractsWithFileExplorerTable</code>. Implement:</p>
<ul>
  <li><code>fileExplorerScopeKey()</code></li>
  <li><code>fileExplorerRootFolderId()</code></li>
  <li><code>fileExplorerUrl()</code> (link back to Finder UI)</li>
</ul>
""",
        "form-picker": f"""
<p>Modal picker to attach existing media from the explorer into a form field.</p>
{shot(f'{img}/ui-form-picker.png', 'Picker modal', 'Form')}

<h2>Field usage</h2>
{code_panel("Form", '''use Ardavan\\\\FilamentFileExplorer\\\\Forms\\\\Components\\\\FileExplorerPicker;

FileExplorerPicker::make('attachment_ids')
    ->scopeKey($record->fileExplorerScopeKey())
    ->rootFolderId($record->fileExplorerRootFolderId())
    ->multiple();''', "php")}
""",
        "authorization": f"""
<p>Implement <code>FileExplorerAuthorizer</code> (or generate one) to gate browse / upload / rename / delete per owner model.</p>
{code_panel("Authorizer.php", '''final class ProjectFileExplorerAuthorizer implements FileExplorerAuthorizer
{{
    public function canBrowse(Model $owner, ?Authenticatable $user = null): bool
    {{
        return $user?->can('view', $owner) ?? false;
    }}
    // canUpload, canRename, canDelete, canMkdir, canMove, canCopy, ...
}}''', "php")}

<h2>Wire it up</h2>
{code_panel("plugin", '''->plugin(
    FilamentFileExplorerPlugin::make()
        ->authorizer(ProjectFileExplorerAuthorizer::class)
)''', "php")}
{code_panel("or config", "'authorizer' => \\\\App\\\\Support\\\\ProjectFileExplorerAuthorizer::class,", "php")}
{code_panel("CLI", "php artisan filament-file-explorer:make-authorizer ProjectFileExplorerAuthorizer", "bash")}

<p>Default is <code>AllowAllAuthorizer</code> — fine for local demos, not production.</p>
""",
        "helpers": f"""
<p>Helpers keep scope + root folder consistent across explorer, table, and picker.</p>

<h2>HasFileExplorer (model)</h2>
{code_panel("Model", '''use Ardavan\\\\FilamentFileExplorer\\\\Models\\\\Concerns\\\\HasFileExplorer;

class Project extends Model
{{
    use HasFileExplorer;
}}''', "php")}
<ul>
  <li><code>fileExplorerScopeKey()</code> — unique scope string (e.g. <code>project.42</code>)</li>
  <li><code>fileExplorerRootFolderId()</code> — root folder id for the record</li>
  <li><code>ensureFileExplorerRoot()</code> — create root folder if missing</li>
  <li><code>folder()</code> — relation to package <code>Folder</code> model</li>
</ul>

<h2>Facade</h2>
{code_panel("Facade", '''use Ardavan\\\\FilamentFileExplorer\\\\Facades\\\\FileExplorer;

FileExplorer::createRoot('Project Files', 'project-files');
FileExplorer::collection(); // media collection name''', "php")}

<h2>CLI generators</h2>
{code_panel("CLI", '''php artisan filament-file-explorer:make-folder-migration projects
php artisan filament-file-explorer:make-page ProjectResource
php artisan filament-file-explorer:make-authorizer ProjectFileExplorerAuthorizer''', "bash")}

<h2>Open explorer action</h2>
<p><code>HasFileExplorerResource::openFileExplorerAction()</code> adds a Filament action that jumps to the Finder page for the record.</p>

<h2>Usage checklist</h2>
<ol>
  <li>Trait on owner model + folder migration</li>
  <li>Authorizer bound (plugin or config)</li>
  <li>Theme <code>@source</code> + assets published</li>
  <li>Register explorer / list pages on the resource</li>
  <li>Optional: form picker fields with matching <code>scopeKey</code> / <code>rootFolderId</code></li>
</ol>
""",
        "configuration": f"""
<p>Publish config to tune collection name, disk, upload rules, and UI defaults.</p>
{code_panel("publish", "php artisan vendor:publish --tag=filament-file-explorer-config", "bash")}

<h2>Useful keys</h2>
<ul>
  <li><code>authorizer</code> — class binding</li>
  <li><code>collection</code> — media collection (<code>file-explorer</code>)</li>
  <li><code>auto_create_root</code> — bool</li>
  <li><code>upload.max_size_kb</code> / <code>allowed_extensions</code> / <code>allowed_mime_types</code></li>
  <li><code>folders.max_depth</code> / <code>folders.table</code></li>
  <li><code>routes.prefix</code> / <code>middleware</code></li>
</ul>
""",
    }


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
    js_href = f"{prefix}assets/site.min.js?v=actions"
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
{partial("guide" if prefix else "head")}
<link rel="stylesheet" href="{css_href}">
<link rel="stylesheet" href="{prefix}library/compact.css?v=directory">
<script defer src="{js_href}"></script>
</head>
<body data-project="filament" class="{'Layout plugin-reader' if prefix else 'plugin-home'}">
<div class="journal">
{partial("header")}
</div>
{body}
{author_block(prefix) if not prefix else ""}
<div class="journal">{partial("footer")}</div>
</body>
</html>'''
    return minify_html(html)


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


def build_guide_spa():
    bodies = guide_bodies()
    titles = {slug: label for slug, label in PAGES}
    titles_json = json.dumps(titles)
    leads_json = json.dumps(GUIDE_LEADS)

    nav = "\n".join(
        f'<a href="#{slug}" data-doc-link="{slug}">{label}</a>'
        for slug, label in PAGES
    )
    panels = "\n".join(
        f'<section class="doc-panel" data-doc-panel="{slug}"{"" if slug == "overview" else " hidden"}>\n{bodies[slug]}\n</section>'
        for slug, _ in PAGES
    )

    body = f'''
<main>
  <nav class="guide-tabs" id="topics"><a href="../">File Explorer</a><a href="/#packages">Packages</a><a href="https://packagist.org/packages/ardavan/filament-file-explorer">Packagist</a><button class="switch-theme">Switch theme</button></nav>
  <div class="docs-shell" data-docs-spa data-titles='{titles_json}' data-leads='{leads_json}'>
    <aside class="docs-side">
      <button class="open-search"><span class="lens"></span>Search</button>
      <h4>Documentation</h4>
      <nav aria-label="Guide pages">{nav}</nav>
      <h4 style="margin-top:1rem">Resources</h4>
      <nav>
        <a href="../">Home</a>
        <a href="https://github.com/ardavanshamroshan/filament-file-explorer">Repository</a>
        <a href="https://packagist.org/packages/ardavan/filament-file-explorer">Packagist</a>
        <a href="https://ardavanshamroshan.ir">Author</a>
      </nav>
    </aside>
    <article class="docs-main">
      <div data-guide-groups='{partial("guideGroups")}'>{partial("guideTrail")}</div>
      <div class="vp-doc">
        <h1 data-doc-title>Overview</h1>
        <p data-doc-lead>{GUIDE_LEADS["overview"]}</p>
        {panels}
      </div>
    </article>
    <aside class="guide-outline"><h4>On this page</h4><div data-outline></div></aside>
  </div>
</main>
{author_block("../")}
'''
    html = shell(
        "Docs — Filament File Explorer",
        "Usage guide for Filament File Explorer: install, explorer, helpers, authorization.",
        body,
        prefix="../",
        active="docs",
    )
    GUIDE.mkdir(exist_ok=True)
    (GUIDE / "index.html").write_text(html, encoding="utf-8")


def build_redirects():
    """Old multi-page URLs → SPA hash (keeps bookmarks working)."""
    for slug, _ in PAGES:
        (GUIDE / f"{slug}.html").write_text(
            f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Redirecting…</title>
<meta http-equiv="refresh" content="0;url=index.html#{slug}">
<link rel="canonical" href="index.html#{slug}">
<script>location.replace("index.html#{slug}");</script>
</head>
<body>
<p><a href="index.html#{slug}">Continue to docs</a></p>
</body>
</html>
''',
            encoding="utf-8",
        )
    # legacy explorer-page name
    (GUIDE / "explorer-page.html").write_text(
        '''<!DOCTYPE html><html><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=index.html#explorer"><script>location.replace("index.html#explorer");</script></head><body></body></html>\n''',
        encoding="utf-8",
    )


if __name__ == "__main__":
    css = (ROOT / "assets" / "site.css").read_text(encoding="utf-8")
    js = (ROOT / "assets" / "site.js").read_text(encoding="utf-8")
    (ROOT / "assets" / "site.min.css").write_text(minify_css(css), encoding="utf-8")
    (ROOT / "assets" / "site.min.js").write_text(js.strip() + "\n", encoding="utf-8")
    build_index()
    build_guide_spa()
    build_redirects()
    print("Built home + SPA guide + redirects")
