# Helpers & usage

Trait helpers, Livewire props, facade, CLI generators.

Helpers keep scope + root folder consistent across explorer, table, and picker.

## HasFileExplorer (model)

**Model**

```php
use Ardavan\FilamentFileExplorer\Models\Concerns\HasFileExplorer;

class Project extends Model
{
    use HasFileExplorer;
}
```

- `fileExplorerScopeKey()` — unique scope string (e.g. `project.42`)
- `fileExplorerRootFolderId()` — root folder id for the record
- `ensureFileExplorerRoot()` — create root folder if missing
- `folder()` — relation to package `Folder` model

## Facade

**Facade**

```php
use Ardavan\FilamentFileExplorer\Facades\FileExplorer;

FileExplorer::createRoot('Project Files', 'project-files');
FileExplorer::collection(); // media collection name
```

## CLI generators

**CLI**

```bash
php artisan filament-file-explorer:make-folder-migration projects
php artisan filament-file-explorer:make-page ProjectResource
php artisan filament-file-explorer:make-authorizer ProjectFileExplorerAuthorizer
```

## Open explorer action

`HasFileExplorerResource::openFileExplorerAction()` adds a Filament action that jumps to the Finder page for the record.

## Usage checklist

1. Trait on owner model + folder migration
1. Authorizer bound (plugin or config)
1. Theme `@source` + assets published
1. Register explorer / list pages on the resource
1. Optional: form picker fields with matching `scopeKey` / `rootFolderId`
