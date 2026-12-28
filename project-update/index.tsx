import { createFileRoute, Link } from "@tanstack/react-router";
import { useSuspenseQuery } from "@tanstack/react-query";
import { ArrowRight, ArrowUpRight, Flame, Mail } from "lucide-react";
import { Button } from "@/components/ui/button";
import { ArticleCard, CompactCard, FeatureCard } from "@/components/article/ArticleCard";
import { Hero } from "@/components/hero/Hero";
import { NewsletterForm } from "@/components/site/NewsletterForm";
import { Reveal } from "@/components/site/Reveal";
import { SectionHeading } from "@/components/site/SectionHeading";
import { ToolCard } from "@/components/site/ToolCard";
import { AI_TOOLS } from "@/lib/ai-tools";
import { homeQuery } from "@/lib/blog.queries";
import { NEWS_TOPIC_SLUGS, TUTORIAL_TOPIC_SLUGS } from "@/lib/site";
import type { TagRef } from "@/lib/blog.types";

// Set VITE_SITE_URL in .env to your live domain (https://...).
// Canonical and social image tags are added only when it is set.
const SITE_URL = (import.meta.env.VITE_SITE_URL ?? "https://autojukti.com").replace(/\/+$/, "");

export const Route = createFileRoute("/")({
  loader: ({ context }) => context.queryClient.ensureQueryData(homeQuery()),
  head: () => ({
    meta: [
      { title: "AutoJukti — Explore the Future of Artificial Intelligence" },
      {
        name: "description",
        content:
          "AI automation articles, tutorials and tools from AutoJukti, an AI automation agency in Bangladesh.",
      },
      { property: "og:title", content: "AutoJukti — Explore the Future of Artificial Intelligence" },
      {
        property: "og:description",
        content: "AI automation articles, tutorials and tools from AutoJukti, Bangladesh.",
      },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary_large_image" },
      ...(SITE_URL
        ? [
            { property: "og:url", content: `${SITE_URL}/` },
            { property: "og:image", content: `${SITE_URL}/og-image.png` },
            { name: "twitter:image", content: `${SITE_URL}/og-image.png` },
          ]
        : []),
    ],
    links: SITE_URL ? [{ rel: "canonical", href: `${SITE_URL}/` }] : [],
    scripts: [
      {
        type: "application/ld+json",
        children: JSON.stringify({
          "@context": "https://schema.org",
          "@type": "WebSite",
          name: "AutoJukti",
          ...(SITE_URL ? { url: `${SITE_URL}/` } : {}),
          description: "AI news, tools, automation tutorials and technology insights.",
        }),
      },
    ],
  }),
  component: Index,
  errorComponent: () => <p className="p-16 text-center text-muted-foreground">The homepage could not be loaded. Please refresh.</p>,
  notFoundComponent: () => <p className="p-16 text-center text-muted-foreground">Page not found.</p>,
});

function TopicChips({ tags, slugs }: { tags: TagRef[]; slugs: string[] }) {
  const picked = slugs.map((s) => tags.find((t) => t.slug === s)).filter((t): t is TagRef => t !== undefined);
  if (picked.length === 0) return null;
  return (
    <div className="mb-8 flex flex-wrap gap-2">
      {picked.map((t) => (
        <Link
          key={t.slug}
          to="/articles"
          search={{ tag: t.slug }}
          className="glass rounded-full px-3.5 py-1.5 text-sm font-medium text-muted-foreground transition-colors hover:border-primary/60 hover:text-foreground"
        >
          {t.name}
        </Link>
      ))}
    </div>
  );
}

function ViewAll({ to, label }: { to: "articles" | "tools"; label: string }) {
  return (
    <Button asChild variant="ghost" className="rounded-full">
      {to === "articles" ? (
        <Link to="/articles">
          {label} <ArrowRight className="size-4" />
        </Link>
      ) : (
        <Link to="/tools">
          {label} <ArrowRight className="size-4" />
        </Link>
      )}
    </Button>
  );
}

function Index() {
  const { data } = useSuspenseQuery(homeQuery());
  const [lead, ...rest] = data.featured;
  const supporting = rest.slice(0, 2);
  const hasDemo = [...data.featured, ...data.latest, ...data.trending, ...data.tutorials].some((a) => a.is_demo);

  return (
    <>
      <Hero />

      <div className="mx-auto max-w-7xl space-y-24 px-4 pt-10 sm:px-6">
        {hasDemo ? (
          <p className="glass mx-auto max-w-3xl rounded-2xl px-5 py-3 text-center text-sm text-muted-foreground">
            Articles marked <span className="font-semibold text-violet">Demo content</span> are samples that show how the
            site works. They are not real news and can be replaced from the admin panel.
          </p>
        ) : null}

        {lead ? (
          <section aria-label="Featured articles">
            <Reveal>
              <SectionHeading eyebrow="Editor's picks" title="Featured articles" />
              <div className={supporting.length > 0 ? "grid gap-6 lg:grid-cols-[1.7fr_1fr]" : "grid gap-6"}>
                <FeatureCard article={lead} large />
                {supporting.length > 0 ? (
                  <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-1">
                    {supporting.map((a) => (
                      <FeatureCard key={a.id} article={a} />
                    ))}
                  </div>
                ) : null}
              </div>
            </Reveal>
          </section>
        ) : null}

        <section>
          <Reveal>
            <SectionHeading
              eyebrow="Fresh off the desk"
              title="Latest AI news"
              description="The newest stories across artificial intelligence, the labs building it and the research behind it."
              action={<ViewAll to="articles" label="All articles" />}
            />
            <TopicChips tags={data.tags} slugs={NEWS_TOPIC_SLUGS} />
          </Reveal>
          {data.latest.length === 0 ? (
            <div className="glass rounded-2xl p-12 text-center text-muted-foreground">No articles have been published yet.</div>
          ) : (
            <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
              {data.latest.map((a, i) => (
                <Reveal key={a.id} delay={(i % 3) * 0.08} className="h-full">
                  <ArticleCard article={a} />
                </Reveal>
              ))}
            </div>
          )}
        </section>

        {data.trending.length > 0 ? (
          <section>
            <Reveal>
              <div className="glass relative overflow-hidden rounded-3xl p-6 md:p-10">
                <div className="pointer-events-none absolute -right-24 -top-24 size-72 rounded-full bg-violet/25 blur-3xl" />
                <div className="relative grid gap-8 lg:grid-cols-[1fr_1.4fr]">
                  <div>
                    <p className="mb-3 inline-flex items-center gap-2 font-mono text-xs uppercase tracking-[0.22em] text-cyan">
                      <Flame className="size-4" /> Trending
                    </p>
                    <h2 className="text-3xl font-semibold md:text-4xl">What readers are opening most</h2>
                    <p className="mt-3 max-w-md text-muted-foreground">
                      Ranked by how many times each article has been read on AutoJukti.
                    </p>
                    <Button asChild variant="outline" className="mt-6 rounded-full">
                      <Link to="/articles" search={{ sort: "popular" }}>
                        See the full ranking <ArrowUpRight className="size-4" />
                      </Link>
                    </Button>
                  </div>
                  <ol className="space-y-1">
                    {data.trending.map((a, i) => (
                      <li key={a.id}>
                        <CompactCard article={a} rank={i + 1} />
                      </li>
                    ))}
                  </ol>
                </div>
              </div>
            </Reveal>
          </section>
        ) : null}

        <section>
          <Reveal>
            <SectionHeading
              eyebrow="Directory"
              title="AI tools worth knowing"
              description="A starting set of widely used tools, with what each one is for and a link to its official site."
              action={<ViewAll to="tools" label="Full directory" />}
            />
          </Reveal>
          <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
            {AI_TOOLS.slice(0, 6).map((tool, i) => (
              <Reveal key={tool.name} delay={(i % 3) * 0.08} className="h-full">
                <ToolCard tool={tool} />
              </Reveal>
            ))}
          </div>
        </section>

        <section>
          <Reveal>
            <SectionHeading
              eyebrow="Learn by building"
              title="Tutorials"
              description="Practical guides for automation, agents, APIs and prompting."
              action={
                <Button asChild variant="ghost" className="rounded-full">
                  <Link to="/category/$slug" params={{ slug: "tutorials" }}>
                    All tutorials <ArrowRight className="size-4" />
                  </Link>
                </Button>
              }
            />
            <TopicChips tags={data.tags} slugs={TUTORIAL_TOPIC_SLUGS} />
          </Reveal>
          {data.tutorials.length === 0 ? (
            <div className="glass rounded-2xl p-12 text-center text-muted-foreground">Tutorials are on their way.</div>
          ) : (
            <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
              {data.tutorials.map((a, i) => (
                <Reveal key={a.id} delay={(i % 4) * 0.07} className="h-full">
                  <ArticleCard article={a} />
                </Reveal>
              ))}
            </div>
          )}
        </section>

        <section aria-labelledby="newsletter-heading">
          <Reveal>
            <div className="relative overflow-hidden rounded-3xl border border-glass-border p-8 text-center md:p-14">
              <div className="pointer-events-none absolute inset-0 bg-aurora" />
              <div className="pointer-events-none absolute inset-0 bg-grid" />
              <div className="relative mx-auto max-w-xl">
                <span className="mx-auto mb-5 flex size-14 items-center justify-center rounded-2xl bg-gradient-brand text-primary-foreground shadow-glow">
                  <Mail className="size-6" />
                </span>
                <h2 id="newsletter-heading" className="text-3xl font-semibold md:text-4xl">
                  Daily AI updates, in your inbox
                </h2>
                <p className="mb-7 mt-3 text-muted-foreground">
                  Subscribe to get new AutoJukti articles as they are published.
                </p>
                <NewsletterForm />
              </div>
            </div>
          </Reveal>
        </section>
      </div>
    </>
  );
}
