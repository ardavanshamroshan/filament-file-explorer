# Installation

Composer, Media Library, theme source, plugin registration.

Install the package, run Media Library migrations, then register the Filament plugin.

**terminal**

```bash
composer require ardavan/filament-file-explorer:"^0.5" -W

php artisan vendor:publish --provider="Spatie\\MediaLibrary\\MediaLibraryServiceProvider" --tag="medialibrary-migrations"
php artisan filament-file-explorer:install --migrate
php artisan vendor:publish --tag=filament-file-explorer-assets --force
```

## Panel registration

**AdminPanelProvider.php**

```php
use Ardavan\FilamentFileExplorer\FilamentFileExplorerPlugin;

public function panel(Panel $panel): Panel
{
    return $panel
        ->viteTheme('resources/css/filament/admin/theme.css')
        ->plugin(FilamentFileExplorerPlugin::make());
}
```

## Theme (required)

Explorer Blade views use Tailwind utilities. Source the package views and rebuild.

**resources/css/filament/admin/theme.css**

```css
@import '../../../../vendor/filament/filament/resources/css/theme.css';

@source '../../../../app/Filament/**/*';
@source '../../../../resources/views/filament/**/*';
@source '../../../../vendor/ardavan/filament-file-explorer/resources/views/**/*.blade.php';
```

**build**

```bash
npm run build
php artisan filament:assets
```

<figure>
  <img :src="'/filament-file-explorer/images/cover.png'" :srcset="'/filament-file-explorer/images/responsive/cover-480.webp 480w, /filament-file-explorer/images/responsive/cover-800.webp 800w, /filament-file-explorer/images/responsive/cover-1536.webp 1536w'" sizes="(max-width: 768px) 100vw, 736px" width="1536" height="1024" alt="Theme + assets ready" loading="lazy" decoding="async">
  <figcaption>Theme + assets ready · Cover</figcaption>
</figure>

## Fast path

1. Model: `use HasFileExplorer`
1. `php artisan filament-file-explorer:make-folder-migration {table}` → migrate
1. `php artisan filament-file-explorer:make-page {Resource}`
1. Optional: `php artisan filament-file-explorer:make-authorizer`

## Stubs

Generators use package stubs by default. Publish only when you want to customize output:

**stubs**

```bash
php artisan vendor:publish --tag=filament-file-explorer-stubs
# or
php artisan filament-file-explorer:install --stubs
```
