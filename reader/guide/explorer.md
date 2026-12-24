# Explorer

Grid/list, toolbar, context menu, Get Info, clipboard.

Full Finder-style surface: sidebar tree, grid/list, toolbar, clipboard, Get Info, context menu.

<figure>
  <img :src="'/filament-file-explorer/images/ui-explorer-grid.png'" :srcset="'/filament-file-explorer/images/responsive/ui-explorer-grid-480.webp 480w, /filament-file-explorer/images/responsive/ui-explorer-grid-800.webp 800w, /filament-file-explorer/images/responsive/ui-explorer-grid-1536.webp 1536w'" sizes="(max-width: 768px) 100vw, 736px" width="1536" height="1024" alt="Grid view" loading="lazy" decoding="async">
  <figcaption>Grid view · MIME</figcaption>
</figure>

<figure>
  <img :src="'/filament-file-explorer/images/ui-explorer-list.png'" :srcset="'/filament-file-explorer/images/responsive/ui-explorer-list-480.webp 480w, /filament-file-explorer/images/responsive/ui-explorer-list-800.webp 800w, /filament-file-explorer/images/responsive/ui-explorer-list-1536.webp 1536w'" sizes="(max-width: 768px) 100vw, 736px" width="1536" height="1024" alt="List view" loading="lazy" decoding="async">
  <figcaption>List view · Rows</figcaption>
</figure>

<figure>
  <img :src="'/filament-file-explorer/images/ui-toolbar.png'" :srcset="'/filament-file-explorer/images/responsive/ui-toolbar-480.webp 480w, /filament-file-explorer/images/responsive/ui-toolbar-800.webp 800w, /filament-file-explorer/images/responsive/ui-toolbar-1536.webp 1536w'" sizes="(max-width: 768px) 100vw, 736px" width="1536" height="1024" alt="Toolbar" loading="lazy" decoding="async">
  <figcaption>Toolbar · Chrome</figcaption>
</figure>

<figure>
  <img :src="'/filament-file-explorer/images/ui-context-menu.png'" :srcset="'/filament-file-explorer/images/responsive/ui-context-menu-480.webp 480w, /filament-file-explorer/images/responsive/ui-context-menu-800.webp 800w, /filament-file-explorer/images/responsive/ui-context-menu-1536.webp 1536w'" sizes="(max-width: 768px) 100vw, 736px" width="1536" height="1024" alt="Context menu" loading="lazy" decoding="async">
  <figcaption>Context menu · Actions</figcaption>
</figure>

<figure>
  <img :src="'/filament-file-explorer/images/ui-get-info.png'" :srcset="'/filament-file-explorer/images/responsive/ui-get-info-480.webp 480w, /filament-file-explorer/images/responsive/ui-get-info-800.webp 800w, /filament-file-explorer/images/responsive/ui-get-info-1536.webp 1536w'" sizes="(max-width: 768px) 100vw, 736px" width="1536" height="1024" alt="Get Info" loading="lazy" decoding="async">
  <figcaption>Get Info · Inspector</figcaption>
</figure>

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
