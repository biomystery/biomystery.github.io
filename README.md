# Frank Cheng — biomystery.github.io

Personal site and blog of **Frank Cheng**, Director of Data Science — writing on agent + data systems, governance, observability, and personal AI systems.

**Live site: [biomystery.github.io](https://biomystery.github.io/)** · [Blog](https://biomystery.github.io/blog/) · [About](https://biomystery.github.io/about/) · [Publications](https://biomystery.github.io/publication/)

## About

Frank's background spans biophysics, systems biology, bioinformatics, and computational biology. He leads data science, computational biology, and data engineering work, building data platforms and an agentic AI layer — governed agent access, MCP tooling, and observability. This site is where he writes in public about that work and the systems he builds for himself.

Topics covered here:

- **Data platforms** — building the data foundations that science runs on
- **Agentic AI in biotech** — agents, governance, and observability in a regulated, science-driven setting
- **Personal AI systems** — a personal operating system: organizing work, notes, and life with AI

## Writing a post

Posts are plain markdown files — style lives in `css/main.css` and `_layouts/`, so every post looks consistent without any per-post styling.

- Create `_posts/YYYY-MM-DD-slug.md` with front matter: `layout: post`, `title`, `date`, and `permalink: /blog/slug/`.
- **Post/asset convention:** if a post has no assets, it is just the plain markdown file. If it has assets (images, etc.), they go in a folder with exactly the same name as the post file under `assets/posts/` (e.g. `assets/posts/2026-01-15-my-post/banner.webp` for `_posts/2026-01-15-my-post.md`) — Jekyll does not serve static files from inside `_posts/`, so the same-name folder lives under `assets/posts/` instead, keeping each post and its assets together as one portable unit.
- **Banner/thumbnail:** add `image: /assets/posts/YYYY-MM-DD-slug/banner.webp` to the post's front matter. It renders as a banner at the top of the post and as a thumbnail on the blog index and home latest-posts cards. Posts without `image:` get a text-only card.
- **Tags:** add `tags: [tag-one, tag-two]` to the front matter. Tags render as chips on the post and blog index and are grouped at `/blog/tags/`.
- **Hyperlinks:** link the most important terms — tools, papers, projects — on each mention, for a richer format. Only important terms get links; link to the source/release post rather than a product homepage where applicable.
- Push to `master`; GitHub Pages builds and deploys automatically.

## Repo structure

```
_posts/          Blog posts (markdown, one file per post)
assets/posts/    Per-post assets, same-name folder per post (banner images etc.)
_pages/          Static pages: home, blog index, about, publications
_layouts/        Page templates (default, home, page, post)
_data/           Site data (navigation, global settings)
css/main.css     All styling — one file, CSS variables for light/dark
feed.xml         RSS feed
.github/workflows/jekyll.yml   CI build check on every push/PR
_config.yml      Jekyll configuration
```

## Tech notes

- **Jekyll** on **GitHub Pages** — no build step to run by hand; pushing to `master` deploys.
- **CI:** `.github/workflows/jekyll.yml` runs a Jekyll build check on every push and pull request, so a broken template or front-matter error is caught before it reaches the live site.
- **Day/night toggle:** the header button switches light/dark; by default the theme follows the visitor's local time (dark 19:00–07:00), and a manual choice is remembered.
- **Design:** custom CSS (no framework), Inter + JetBrains Mono, navy/blue palette with a pink-accent dark mode.

## Local preview

With Ruby and Bundler installed:

```bash
bundle install
bundle exec jekyll serve
```

Then open <http://localhost:4000>. (Not required for publishing — CI verifies the build on push.)

## Contact

- GitHub: [github.com/biomystery](https://github.com/biomystery)
- LinkedIn: [linkedin.com/in/biomystery](https://www.linkedin.com/in/biomystery)
- Email: zhangc518 # gmail.com
