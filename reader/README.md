# Package documentation

Use Node 22 and Python 3. Run these commands from the repository root.

```sh
npm ci --prefix reader
npm run build --prefix reader
```

Edit guide articles under `reader/guide` and the sidebar in `reader/book.mjs`.
The build regenerates the home page and the VitePress articles, including
redirects from the previous hash and HTML links. GitHub Pages serves
`docs/` from main, so commit the generated files with the sources.

The reader imports the navigation, controls, typography, direction handling
and styles from the AI Skills revision pinned in `package.json`. Update
that revision and the lockfile together across the three package readers.
The package tabs and article slots live in `.vitepress/theme/Layout.vue`.
