# Configuration

Publish config for collection, disk, upload rules, UI.

Publish config to tune collection name, disk, upload rules, and UI defaults.

**publish**

```bash
php artisan vendor:publish --tag=filament-file-explorer-config
```

## Useful keys

- `authorizer` — class binding
- `collection` — media collection (`file-explorer`)
- `auto_create_root` — bool
- `upload.max_size_kb` / `allowed_extensions` / `allowed_mime_types`
- `folders.max_depth` / `folders.table`
- `routes.prefix` / `middleware`
