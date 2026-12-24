# Files table

Flat Filament table over the file-explorer collection.

Flat Filament table of media in the `file-explorer` collection — filters, bulk actions, downloads.

<figure>
  <img :src="'/filament-file-explorer/images/ui-files-table.png'" :srcset="'/filament-file-explorer/images/responsive/ui-files-table-480.webp 480w, /filament-file-explorer/images/responsive/ui-files-table-800.webp 800w, /filament-file-explorer/images/responsive/ui-files-table-1536.webp 1536w'" sizes="(max-width: 768px) 100vw, 736px" width="1536" height="1024" alt="Files table" loading="lazy" decoding="async">
  <figcaption>Files table · Filament</figcaption>
</figure>

## When to use

- Operators who prefer rows over icons
- Bulk download / delete across folders
- Quick search by filename / MIME

## Generated page

`make-page` can emit a list page that uses `InteractsWithFileExplorerTable`. Implement:

- `fileExplorerScopeKey()`
- `fileExplorerRootFolderId()`
- `fileExplorerUrl()` (link back to Finder UI)
