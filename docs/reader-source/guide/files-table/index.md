# Files table

Flat Filament table over the file-explorer collection.

Flat Filament table of media in the `file-explorer` collection — filters, bulk actions, downloads.

![Files table](https://ardavanshamroshan.github.io/filament-file-explorer/images/ui-files-table.png)

*Files table · Filament*

## When to use

- Operators who prefer rows over icons
- Bulk download / delete across folders
- Quick search by filename / MIME

## Generated page

`make-page` can emit a list page that uses `InteractsWithFileExplorerTable`. Implement:

- `fileExplorerScopeKey()`
- `fileExplorerRootFolderId()`
- `fileExplorerUrl()` (link back to Finder UI)
