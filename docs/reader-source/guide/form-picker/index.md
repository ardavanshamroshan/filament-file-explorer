# Form picker

Modal picker to attach explorer media into forms.

Modal picker to attach existing media from the explorer into a form field.

![Picker modal](https://ardavanshamroshan.github.io/filament-file-explorer/images/ui-form-picker.png)

*Picker modal · Form*

## Field usage

**Form**

```php
use Ardavan\FilamentFileExplorer\Forms\Components\FileExplorerPicker;

FileExplorerPicker::make('attachment_ids')
    ->scopeKey($record->fileExplorerScopeKey())
    ->rootFolderId($record->fileExplorerRootFolderId())
    ->multiple();
```
