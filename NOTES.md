# Notes — acct022 entry for news-image-20261204

- **Image:** `entry.png`, 1024×1024, 978,450 bytes, sha256
  `9902d18bb6f92dfe898498c236e1a79755b380d509452a54418075d72c7b2755`
  (matches `variants/MANIFEST.txt`). Pre-rendered for this account;
  not re-rendered in this session.
- **Layout:** 42-story newspaper, same layout as the other accounts in
  this rollout, illustration set drawn for this account only.
- **main.py:** written fresh in this session (stdlib only). Copies
  `entry.png` to `MAKEFUN_OUTPUT_DIR` (or `../acct022-output`), with a
  post-copy size check. Never writes inside the repo.
- **Stories:** 42, all first-published 4 December 2026 (15 heroes +
  27 also-on). Sources: the user's 4 Dec hard-news file (26 stories)
  and the 4 Dec fresh-research file (16 stories). Sarov blast excluded
  (3 Dec event); reference-only items excluded (not verified).
- **Map:** Natural Earth 110m land coastlines; pins 1–15 at real
  coordinates; dots 16–42 (dot 41 skipped — no known location;
  story 40 has two dots, Florida + Vandenberg).
- **Kit:** init run first in this repo (anchor recorded in the status
  file); LICENSE + freshness.json created by the kit.
- **No font files** in the repo (`git ls-files | grep -i -E "ttf|otf"`
  empty, verified before commit).
- **Duplicate check:** no existing news-image-20261204 entry for this
  account (/api/me + rounds API, 5 Dec 2026).
