# Authorization

Gate browse / upload / rename / delete with a small contract.

Implement `FileExplorerAuthorizer` (or generate one) to gate browse / upload / rename / delete per owner model.

**Authorizer.php**

```php
final class ProjectFileExplorerAuthorizer implements FileExplorerAuthorizer
{
    public function canBrowse(Model $owner, ?Authenticatable $user = null): bool
    {
        return $user?->can('view', $owner) ?? false;
    }
    // canUpload, canRename, canDelete, canMkdir, canMove, canCopy, ...
}
```

## Wire it up

**plugin**

```php
->plugin(
    FilamentFileExplorerPlugin::make()
        ->authorizer(ProjectFileExplorerAuthorizer::class)
)
```

**or config**

```php
'authorizer' => \App\Support\ProjectFileExplorerAuthorizer::class,
```

**CLI**

```bash
php artisan filament-file-explorer:make-authorizer ProjectFileExplorerAuthorizer
```

Default is `AllowAllAuthorizer` — fine for local demos, not production.
