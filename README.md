# AutoJukti Blog

AI automation articles, tutorials and tools from **AutoJukti** — an AI automation
agency in Bangladesh. *AutoJukti — Smart Automation for Smart Business!*

- Website: https://autojukti.com
- Student Tools: https://student.autojukti.com
- Messenger: https://m.me/atuojukt
- Email: autojukti@gmail.com
- YouTube: https://www.youtube.com/@AutoJukti

## What is inside

- `index.html` — static homepage with real AutoJukti data (articles, services,
  team, tools, tutorials). Open it in a browser, or deploy the folder to
  GitHub Pages / Cloudflare Pages as-is.
- `articles/` — one HTML page per article.
- `content/` — the article source files (Markdown).
- `data.json` — all site data in one file: links, services, team, articles,
  tools, tutorials.
- `project-update/index.tsx` — homepage route for the TanStack project version;
  replace the current homepage route file with it and put `og-image.png` in
  `public/`. Set `VITE_SITE_URL` in `.env` (see `.env.example`).

## Services

Lead gen automation, Facebook automation, Messenger automation, website
automation system, email automation. No fixed public prices — free
consultation first, then an honest quote.

## Team

Md Shahriar Hossain Emon (Co-founder & CEO), Md Azizul Haq (Co-founder & CTO),
Piyas Roy (Co-founder & CMO), Md Mridul Ahamed (Co-founder & COO),
Md Jahidul Islam (Co-founder & CFO).

## Supabase backend + Admin (28 Dec 2026)

- Supabase project: `autojukti-blog` (ref `tmvtvnkdanitenlstlcd`, Singapore, Free)
- Tables: `blog_articles` (slug, title, description, category, author, body_md,
  image_url, source, status draft/published, featured, published_at) and
  `blog_subscribers` (email, source). RLS: public reads published articles and
  can subscribe; only the admin email (autojukti@gmail.com, magic-link login)
  can manage articles and read subscribers.
- Admin dashboard: `admin.html` — login link by email, write/edit/publish/
  delete articles, see notification subscribers.
- Homepage and `article.html` read live from Supabase, with the 16 seeded
  articles embedded as fallback. Notification banner: visitors can accept
  browser notifications and/or leave an email, saved to `blog_subscribers`.
- 10 trending tech news articles (28 Dec 2026) with cover images in
  `images/`, sources in `content/news/`.
