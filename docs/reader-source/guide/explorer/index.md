# Explorer

Grid/list, toolbar, context menu, Get Info, clipboard.

Full Finder-style surface: sidebar tree, grid/list, toolbar, clipboard, Get Info, context menu.

![Grid view](https://ardavanshamroshan.github.io/filament-file-explorer/images/ui-explorer-grid.png)

*Grid view · MIME*

![List view](https://ardavanshamroshan.github.io/filament-file-explorer/images/ui-explorer-list.png)

*List view · Rows*

![Toolbar](https://ardavanshamroshan.github.io/filament-file-explorer/images/ui-toolbar.png)

*Toolbar · Chrome*

![Context menu](https://ardavanshamroshan.github.io/filament-file-explorer/images/ui-context-menu.png)

*Context menu · Actions*

![Get Info](https://ardavanshamroshan.github.io/filament-file-explorer/images/ui-get-info.png)

*Get Info · Inspector*

## Embed Livewire

**blade**

```php
@livewire('filament-file-explorer::file-explorer', [
    'scopeKey' => $record->fileExplorerScopeKey(),
    'rootFolderId' => $record->fileExplorerRootFolderId(),
], key('fe-'.$record->getKey()))
```

## Resource pages

Generate and register pages via the resource concern:

**Resource**

```php
use Ardavan\FilamentFileExplorer\Resources\Concerns\HasFileExplorerResource;

public static function getPages(): array
{
    return [
        // ...
        ...static::getFileExplorerPages(
            Pages\ManageProjectFiles::class,
            Pages\ListProjectFiles::class,
        ),
    ];
}
```

**CLI**

```bash
php artisan filament-file-explorer:make-page ProjectResource
```
