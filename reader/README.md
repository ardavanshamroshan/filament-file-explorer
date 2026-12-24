# Documentation

Edit the Markdown under `reader/guide`. The shared build preserves older hash and HTML links.

The [Developer Library](https://github.com/ardavanshamroshan/ardavanshamroshan.github.io/tree/main/template) owns the template, controls, typography and color palettes. Place both repositories side by side. From the library checkout, use Node 22 and Python 3 to build the current documentation.

```sh
npm ci
npm run build -- filament-file-explorer
```

Review `dist/filament-file-explorer/` before updating the generated pages and assets under `docs/`. Keep the Markdown and screenshots. The build does not publish.
