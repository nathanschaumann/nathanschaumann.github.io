# nathanschaumann.github.io

Serves nschaumann.com (custom domain since 2026-09-30; DNS at Cloudflare, domain verified in GitHub settings).
Short links for resumes, e.g. `nschaumann.com/tests` -> the proficiency tests. The list lives in `links.json`.

1. Edit `links.json` (short name -> target path or URL). Don't reuse the name of a project repo.
2. `python3 build.py` regenerates the redirect pages (and removes ones no longer listed).
3. Commit and push; after GitHub Pages publishes (~1 min), `python3 check.py` must print OK for every link.

Section tabs (2026-12-02; Music made the default 2026-12-07): `/` = Music (also `/music/`), `/games/`, `/language-learning/` (old `/projects/` redirects there), `/economics/`, `/tools/`, `/private/` are one page. Edit only `index.html`, then run
`python3 build.py`, which rewrites the tab copies (they differ only in the starting tab, title and canonical URL).

`/passages/` is a personal piano passage recorder (home screen web app, card on the Invite-Only tab). Clips stay in the phone's
IndexedDB and, once connected in its Storage panel, in a private repo; never in this one. `build.py` doesn't touch it.
