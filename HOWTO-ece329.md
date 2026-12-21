# ECE 329 notes site — how to build, preview, and host

This folder is a **Quartz 5** site (`quartz.config.yaml`, `quartz.ts`, `content/`, `quartz/static/demos/`, `quartz/styles/custom.scss`). The site is archived (Fall 2026): the content is final and is no longer updated.
The notes are plain Markdown with Obsidian-style wikilinks and callouts, so the `content/` folder also opens directly as an Obsidian vault.

## 1. Build and preview

Requirements: Node ≥ 22, npm ≥ 10.9, internet access for the two install steps.

```bash
cd quartz-329
npm ci                        # Quartz's own dependencies
npx quartz plugin install     # clones + builds the @quartz-community plugins listed in quartz.config.yaml
npx quartz build --serve      # http://localhost:8080  (rebuilds on save)
```

`npx quartz build` alone writes the static site to `public/`.

If the plugin step complains about a plugin failing to build on a fresh clone, run `npx quartz plugin install --latest` (it rewrites `quartz.lock.json`).

## 2. Base URL

`quartz.config.yaml` → `configuration.baseUrl` is `notes.vops.ch/329`: host plus sub-path, no protocol, no trailing slash. It only affects the sitemap, RSS and social-preview URLs. If you move the site, change it there.

If the site lives under a sub-path (e.g. `example.com/ece329/`), build with `npx quartz build --baseDir /ece329`.

## 3. Hosting: the one rule your server needs

Quartz emits `page.html` files but links to them **without** the extension (`/concepts/gauss-law`), and folders are served with a trailing slash. Your web server must try `$uri`, then `$uri.html`, then `$uri/`:

```nginx
# nginx
location / {
    try_files $uri $uri.html $uri/ =404;
}
error_page 404 /404.html;
```

```caddyfile
# Caddy
try_files {path} {path}.html {path}/ =404
```

Apache: `Options -MultiViews` plus `RewriteEngine On; RewriteCond %{REQUEST_FILENAME}.html -f; RewriteRule ^(.*)$ $1.html [L]`.

Copy `public/` to the web root (or the sub-path). Opening `public/index.html` directly from disk (file://) does not work — search, graph and page previews fetch JSON over HTTP.

External requests the site makes at page load: Google Fonts (theme fonts) and jsdelivr (KaTeX CSS, loaded by the latex plugin). Analytics are disabled. To go fully self-hosted, set `theme.fontOrigin: local` and vendor the KaTeX CSS.

## 4. Docker

- **`docker-compose.yml`** (Docker standalone or Portainer): a `builder` service clones the GitHub repo into a volume, checks it every `SYNC_INTERVAL` seconds and rebuilds the site whenever the branch moves (the previous build keeps serving if a build fails); a `web` service runs nginx with the rewrite rule above on port 8329. Deploy with `docker compose up -d` or paste the file into Portainer › Stacks.
- **`Dockerfile`**: a one-container alternative that installs Quartz and its plugins and runs `npx quartz build --serve`.

## 5. Layout and conventions

- `content/0-toolkit/` — reference pages (coordinates, vector calculus, units, errata, the PrairieLearn guide, wave-parameter map, figure reference) and the equation summaries for Lectures 11–20, 21–30 and 31–37.
- `content/1-electrostatics/` … `content/4-transmission-lines/` — one page per lecture, `NN-slug.md`, with frontmatter `title`, `description`, `tags`, `lecture`.
- `content/concepts/` — topic pages, the main teaching content; `content/problems/` — worked problems; `content/practice/` — the practice bank (400 problems, fixed callout format: `easy`/`medium`/`hard` statement, folded `hint` and `solution`); `content/demos/` — interactive demos.
- `content/exams/` — one review page per exam block (`exam-1.md`, `exam-2.md`, `exam-3.md`, `final.md`, each with the same six `##` sections), the practice final, and guides to past papers (`e3-*.md`, `fe-sum20.md`). Guides say what each part asks and how to do it, and never reproduce a paper or its key.
- `content/prairielearn/` — one worked variant per question of the PrairieLearn course (`pl-ece329`): four topic folders and three exam-style folders (Lectures 11–19, 21–30, 31–37).
- Links use full paths: `[[concepts/gauss-law|Gauss's law]]`, `[[1-electrostatics/03-gauss-law-at-work#3-the-three-symmetries|Lecture 3 §3]]`. Inside tables escape the pipe: `[[page\|text]]`.
- Math: `$…$` inline, `$$…$$` on its own lines (every line prefixed with `> ` inside a callout). Use `\lvert x\rvert` instead of `|x|` inside tables. No custom macros, so the vault also renders in Obsidian.
- Callouts: the standard Obsidian types plus this site's own `key`, `recipe`, `trap`, `exam`, `intuition`, `derivation`, and the practice types `easy`, `medium`, `hard`, `hint`, `solution` (styled in `quartz/styles/custom.scss`). Append `-` to the type to fold by default.
- Figures are inline `<figure class="ece-fig">…SVG…</figure>` blocks with **no blank lines inside**; strokes use `currentColor` and the CSS variables `--accent`, `--accent2`, `--hi`, `--muted` so they follow dark mode.
- Demos: standalone HTML in `quartz/static/demos/<name>/index.html`, embedded with `<iframe src="/static/demos/<name>/">` inside `<div class="ece-demo">`.
- Explorer order comes from file names (numeric prefixes), see `sortFn` in `quartz.ts`; titles stay clean. Two folders have ranked pages: `practice/` (easy, medium, hard, topics first) and `exams/` (exam-1, exam-2, exam-3, final first, then the guides).
- The course's own canvas demos (`Suppliment/Websites/*.html`, `smithchart.html`) are **not** in the public tree: they come from the course's login-only site and carry no license.
