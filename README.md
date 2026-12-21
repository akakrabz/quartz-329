# ECE 329 · Fields and Waves — course notes (archived)

Teaching notes for **ECE 329 — Fields and Waves I** (University of Illinois), built with [Quartz 5](https://quartz.jzhao.xyz/) and served at `notes.vops.ch/329`.

**Archived:** written during Fall 2026; the semester is over and the content is no longer updated.

## Layout

| path | what |
|---|---|
| `content/` | the notes (Markdown, Obsidian-compatible): toolkit, four lecture units, topic pages (`concepts/`), worked problems, practice bank, exam review pages and past-paper guides, PrairieLearn worked variants, demos |
| `quartz/` | Quartz itself, plus this site's styles (`quartz/styles/custom.scss`) and interactive demos (`quartz/static/demos/`) |
| `quartz.config.yaml`, `quartz.ts` | site configuration and explorer ordering |
| `Dockerfile`, `docker-compose.yml` | container builds and self-hosting |

## Build

```bash
npm ci && npx quartz build --serve   # http://localhost:8080
```

(Run `npx quartz plugin install` once after `npm ci` if the plugins are not installed yet.) `npx quartz build` writes the static site to `public/`.

## Hosting

See [`HOWTO-ece329.md`](HOWTO-ece329.md) for the web-server rewrite rule, the base URL, and the Docker / Portainer setup.

## License

Quartz is MIT-licensed (`LICENSE.txt`).
