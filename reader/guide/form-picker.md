# Form picker

Modal picker to attach explorer media into forms.

Modal picker to attach existing media from the explorer into a form field.

<figure>
  <img :src="'/filament-file-explorer/images/ui-form-picker.png'" :srcset="'/filament-file-explorer/images/responsive/ui-form-picker-480.webp 480w, /filament-file-explorer/images/responsive/ui-form-picker-800.webp 800w, /filament-file-explorer/images/responsive/ui-form-picker-1536.webp 1536w'" sizes="(max-width: 768px) 100vw, 736px" width="1536" height="1024" alt="Picker modal" loading="lazy" decoding="async">
  <figcaption>Picker modal · Form</figcaption>
</figure>

## Field usage

**Form**

```php
use Ardavan\FilamentFileExplorer\Forms\Components\FileExplorerPicker;

FileExplorerPicker::make('attachment_ids')
    ->scopeKey($record->fileExplorerScopeKey())
    ->rootFolderId($record->fileExplorerRootFolderId())
    ->multiple();
```
