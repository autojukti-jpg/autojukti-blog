#!/usr/bin/env python3
"""Generate 10 AutoJukti news articles (markdown) + 1200x630 cover images.
Facts are taken only from the 28 Dec 2026 search results cited in each article.
"""
import math, os, textwrap
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.expanduser("~/workspace/autojukti-blog")

# Visitor-tracking beacon: include before </body> in every generated HTML page.
# Blob/fetch type MUST stay 'text/plain' (application/json triggers CORS
# preflight and the POST never reaches n8n). Payload is still a JSON string.
BEACON_HTML = """<script>(function(){try{var d=/Mobi|Android|iPhone|iPad/i.test(navigator.userAgent)?'mobile':'desktop';var e='';var b=JSON.stringify({site:'blog',page:location.pathname,referrer:document.referrer||'',device:d,email:e});if(navigator.sendBeacon){navigator.sendBeacon('https://n8n-f2ty.srv1670697.hstgr.cloud/webhook/autojukti-traffic',new Blob([b],{type:'text/plain'}));}else{fetch('https://n8n-f2ty.srv1670697.hstgr.cloud/webhook/autojukti-traffic',{method:'POST',headers:{'Content-Type':'text/plain'},body:b,keepalive:true}).catch(function(){});}}catch(_){}})();</script>"""
NEWS = os.path.join(BASE, "content", "news")
IMG = os.path.join(BASE, "images")
os.makedirs(NEWS, exist_ok=True); os.makedirs(IMG, exist_ok=True)

ARTICLES = [
 dict(slug="us-ai-chip-export-law-january-2027", category="AI Policy",
  title="US AI Chip Export Law Takes Effect on 1 January 2027",
  description="A new US law tightening exports of advanced AI chips becomes law on 1 January 2027, even though President Trump refused to sign it.",
  source_name="The Straits Times",
  source_url="https://www.straitstimes.com/world/united-states/trump-says-he-wont-sign-chips-export-control-bill-but-it-can-become-law-without-him",
  body="""New export controls on highly advanced computer chips will become law in the United States on 1 January 2027. President Donald Trump said on 27 December that he would not sign the Export Controls Modernization Act of 2026, but he also did not veto it, so the measure moves forward without his signature, The Straits Times reported.

The bill passed Congress with unusual unity. It cleared the Senate by unanimous consent on 20 December and the House of Representatives by 331 votes to 0 the following day, according to BusinessToday. Lawmakers from both parties were angry about advanced Nvidia technology reaching China and about how the administration had handled those exports.

What does the law actually do? Exported advanced chips must include location-verification technology, or another way to show they have not been improperly diverted to a banned destination. Penalties for breaking export controls increase. US agencies must work more closely with allies so chipmaking equipment does not reach certain countries. The administration must also notify Congress when certain chips are approved for sale to China, and sales of Nvidia's more advanced Blackwell chips to China are banned.

Trump called the legislation unnecessary and said it damages the relationship with China. Beijing had warned of retaliation. Even so, because there is no veto, the law takes effect on the January deadline. How strictly it is enforced will depend on the detailed rules US agencies write next, so the practical impact is not fully known yet.

## What it means for you

Bangladesh does not make these chips, but Bangladeshi businesses use AI services that run on them. Tighter chip rules can change the price and availability of cloud AI tools over time. If your business depends on one AI provider, keep a second option ready, and do not build your whole workflow around a single foreign service you cannot replace."""),
 dict(slug="gemini-carbon-neon-cryptanalysis-safeguards", category="AI Safety",
  title="Google Adds Safeguards So Gemini Cannot Help Break Encryption",
  description="Google DeepMind is rolling out cryptanalysis safeguards on Gemini Carbon and Neon to stop the models being used against widely used encryption.",
  source_name="Reuters",
  source_url="https://www.reuters.com/legal/litigation/google-rolls-out-gemini-safeguards-curb-cryptography-risks-2026-12-27/",
  body="""Google DeepMind said on Sunday 27 December that it has begun rolling out safeguards on its latest Gemini models, Carbon and Neon, to prevent them being used to break widely used cryptographic schemes, Reuters reported. Cryptography is the scrambling technology that protects private messages, bank logins, software updates and cloud data.

Google also said it will update its Generative AI Prohibited Use Policy to state more explicitly that using its models to reduce the security of widely used encryption software is prohibited. No date for the new policy text was given in the reports.

The safeguards target three kinds of help: breaking widely used cryptographic schemes, weakening the mathematical hardness assumptions that cryptography relies on, and narrowing gaps between computational complexity classes in ways that affect cryptography. DeepMind says recent progress in cryptanalysis shows some widespread schemes may not be as secure as previously thought against an attacker using AI or a quantum computer.

Importantly, defensive work stays allowed. Google says defenders can still use Gemini to move their code to post-quantum cryptography, secure software with cryptographic libraries, run security reviews, and study cryptography from textbooks. Google expects the guardrails to affect only a limited number of very specific requests, while admitting they may occasionally refuse harmless requests by mistake. This is a guardrail announcement, not a report that Gemini has broken any encryption.

## What it means for you

If you run a website, shop or app in Bangladesh, encryption protects your customers every day. This news is a reminder to keep your software updated and use modern, standard security libraries instead of inventing your own. AI tools can help you secure a system, but they should never be asked to attack one."""),
 dict(slug="openai-bsd-conjecture-proof-claim", category="AI Research",
  title="OpenAI Claims a Proof of a Famous Maths Problem — Nobody Has Checked It Yet",
  description="OpenAI posted manuscripts claiming a full proof of the Birch and Swinnerton-Dyer conjecture. The claim is not peer reviewed and no outside check has been reported.",
  source_name="TechMeasured",
  source_url="https://techmeasured.com/science/openai-claims-full-birch-swinnerton-dyer-conjecture-2478-pages-what-is-checked",
  body="""OpenAI has posted manuscripts claiming a proof of the full Birch and Swinnerton-Dyer conjecture, one of the Clay Millennium Prize Problems in mathematics. TechMeasured reported that the eight papers are dated 25 December and were added to OpenAI's public openai/math repository late on 26 December, Pacific time. Secondary reports put the total at about 2,478 pages, though that page count has not been audited.

The claim is wide. OpenAI says the result covers every abelian variety over a number field, including the exact leading-coefficient formula, not only the rank part it claimed on 19 December. The manuscripts were produced by an unnamed internal OpenAI model, according to the repository documentation, and OpenAI itself describes the collection as raw research data rather than polished academic papers.

Here is the honest part: the papers have not been peer reviewed. No outside mathematician has publicly said they checked this new batch, and no independent re-run of the accompanying Lean formal proof files has been reported for it. A computer check can show a proof matches its formal statement, but humans still need to confirm the statement means what mathematicians mean by the conjecture.

The Clay Mathematics Institute still lists the problem as active. Its rules require publication in a qualifying outlet, at least two years to pass, and general acceptance by the mathematics community before a solution is declared.

## What it means for you

Treat this as an exciting claim, not a finished fact. AI systems are now attempting research-level work, which matters for students and professionals everywhere. But when you see a headline saying AI solved something huge, always ask one question first: has anyone independent checked it?"""),
 dict(slug="grok-bot-grok-build-grok-4-8", category="AI Tools",
  title="Grok Bot Can Now Use Grok Build — but Grok 4.8 Is Still Not Public",
  description="Elon Musk says Grok Bot can use the Grok Build coding agent. Separately, Grok 4.8 has still not had a public release, despite months of claims.",
  source_name="Nasper Mushonga — Latest in AI Today",
  source_url="https://naspermushonga.co.uk/ai-today/2026-12-28",
  body="""Elon Musk said on 27 December that Grok Bot can now use Grok Build, the coding agent product that used to be called Cursor, according to a roundup of the day's top AI stories on X. Grok Bot is the always-on agent product; Grok Build is the tool for writing and changing code. Putting them together means a Bot can hand coding work to Build and manage a software project more end to end, including running parallel agents, the roundup reported.

The practical side was already documented earlier in December. Since 14 December, Grok Bot has been able to build and deploy web apps through Grok Build cloud agents, with hosting, a database and user sign-in included, and nothing goes live until the user chooses to publish. That feature needs a paid plan with cloud-agent access.

Now the caution. Grok 4.8, the next model Musk has talked about for months, still has no public release. A status check on 15 December found no Grok 4.8 announcement, model ID or price in the company's documentation, with Grok 4.7 still named as the newest model. Musk said in November that 4.8 was in trials with some Bot users and described it as several model variants in beta. Because Grok Bot does not show which model answers, users cannot confirm they have it.

## What it means for you

For a Bangladeshi freelancer or small agency, an agent that can build and publish a small web tool from a chat is genuinely useful for prototypes and internal dashboards. But do not pay for a model number that is not officially released. Judge any AI tool by what you can open, test and price today."""),
 dict(slug="record-228-ai-models-q4-2026", category="AI News",
  title="Record 228 New AI Models Released in One Quarter, SemiAnalysis Counts",
  description="SemiAnalysis counted 228 AI model releases in Q4 2026, about three a day, with most coming from outside the four biggest labs.",
  source_name="Asianet Newsable",
  source_url="https://newsable.asianetnews.com/amp/markets/three-new-ai-models-were-reportedly-released-every-day-in-q4-but-anthropic-openai-google-and-xai-weren-t-the-biggest-developers-articleshow-7m3q0g2",
  body="""AI developers released 228 models in the fourth quarter of 2026, roughly three a day, according to research firm SemiAnalysis. The count nearly doubled for two quarters in a row, climbing from 61 releases in Q2 to 118 in Q3 and then 228 in Q4. SemiAnalysis called Q4 2026 a record quarter for AI models, with the Q4 figure counted through 15 December.

The most interesting part is who released them. Anthropic, OpenAI, Google and xAI together accounted for only 31 of the 228 models. In total, 88 companies released a model in the quarter, including firms such as Cloudflare and Canva that are not mainly known as AI labs. More companies are building smaller, specialised models for their own products instead of waiting for a giant general model.

Size is shrinking too. Among models with a parameter count in their name, SemiAnalysis found the median fell from 12 billion parameters in 2025 to just 2 billion in Q4 2026. Smaller models are cheaper and faster to run, which is why they fit phones, browsers and everyday business tools.

One honest note: 228 is SemiAnalysis's own count, using its own method. It does not mean 228 frontier models of equal power. Other trackers count differently, so treat the number as a sign of speed, not an exact industry total.

## What it means for you

You do not need the biggest model for every job. For customer replies, form filling and routine office work, a small fast model is often enough and costs less. Bangladeshi businesses should test two or three models on their real tasks and pick by result and price, not by hype."""),
 dict(slug="sk-hynix-hbm4e-mass-production", category="Chips",
  title="SK Hynix Starts Early Mass Production of HBM4E AI Memory",
  description="SK Hynix began mass producing its next-generation HBM4E memory on 27 December, ahead of schedule, with 32GB stacks for AI accelerators.",
  source_name="Yonhap News Agency",
  source_url="https://en.yna.co.kr/view/AEN20261227000500320",
  body="""South Korean chip giant SK Hynix said on Sunday 27 December that it has begun mass producing HBM4E, its next-generation high-bandwidth memory chip for AI, Yonhap reported. The company started earlier than its original schedule of early next year, saying customer demand is shifting toward this version.

The product entering production is an eight-layer stack with 32 gigabytes of capacity. SK Hynix says it transfers data at at least 16 gigabits per second per pin and is at least 20 percent more power efficient than its predecessor, HBM4. Those speed and efficiency figures are company claims and have not been independently verified.

Why does memory matter so much? An AI accelerator is only as fast as the data fed into it. High-bandwidth memory sits close to the processor and moves huge amounts of data quickly, so every new generation lets AI systems train and answer faster while using less power. SK Hynix said starting production early lets it supply production-grade units to several global customers for qualification, the testing buyers run before approving a part.

Competition is close behind. Samsung, SK Hynix's main domestic rival, said in October that it plans to begin mass producing HBM4E in the first half of next year and ramp up in the second half. SK Hynix disclosed no customer names, shipment volumes or prices.

## What it means for you

You will never buy an HBM chip directly, but faster, more efficient memory is one reason AI services keep getting cheaper and quicker. When memory supply improves, cloud AI prices usually feel the benefit later. It is worth watching before signing any long, expensive AI contract."""),
 dict(slug="gemini-helium-fast-cheap-model", category="AI Models",
  title="Gemini Helium: Google's Fast, Cheaper Model for Everyday Work",
  description="Google introduced Gemini Helium on 18 December, a fast model for high-volume work priced at $1.50 per million input tokens.",
  source_name="Google Blog",
  source_url="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/?linkId=64689301",
  body="""Google introduced Gemini Helium on 18 December 2026, describing it as a model built for speed and efficiency on high-volume workloads, parallel subagents and complex everyday tasks. It is rolling out in the Gemini API, Google AI Studio, Google Antigravity, Gemini for business, the Gemini app, and AI Mode in Google Search for AI Pro and Ultra subscribers.

The price is clear: $1.50 per million input tokens and $7.50 per million output tokens, with a 1 million-token context window. A token is a small piece of text, roughly part of a word, and API users pay for the tokens they send and receive.

Google says Helium matches its predecessor Gemini Hydrogen's top intelligence score at the default thinking setting while using over 40 percent fewer output tokens. In Google's internal live coding tests, it lowered estimated costs by 20 to 30 percent at medium thinking and finished coding turns up to two times faster at the highest setting. Google also cites a score of 55 on the Artificial Analysis Intelligence Index v5.1 at that top level, up from 50 for Hydrogen.

Be fair about the evidence: most efficiency figures come from Google's own tests, not independent reviews. Your real saving depends on your prompts and workflow, so test before switching a production system.

## What it means for you

For Bangladeshi developers and agencies running many small AI tasks — replies, summaries, form checks, code fixes — a fast model with fewer output tokens can cut the monthly bill. Start with one low-risk workflow, measure cost and quality for a week, then decide."""),
 dict(slug="claude-opus-sonnet-5-6", category="AI Models",
  title="Claude Opus 5.6 and Sonnet 5.6 Arrive at the Same Price as Before",
  description="Anthropic launched Claude Opus 5.6 and Sonnet 5.6 on 21 December, keeping API prices flat and making Sonnet the free-plan default.",
  source_name="UC Today",
  source_url="https://uctoday.com/claude-opus-5-6-sonnet-5-6-enterprise-clouds",
  body="""Anthropic launched Claude Opus 5.6 and Claude Sonnet 5.6 on 21 December 2026, and both models went live the same day on Amazon Web Services, Google Cloud and Microsoft Foundry, UC Today reported. Prices match the previous 5.5 models, so teams get the upgrade without a change in per-token cost.

Opus 5.6 is the heavier model. Anthropic describes it as more conscientious than Opus 5.5 because it reads sources deeply and checks its own work, which suits longer, harder tasks in areas like finance, legal work and research. Sonnet 5.6 is built for high-volume everyday work and became the default model on the free plan at claude.ai, so free users get the newer model without paying.

The API prices are $4 per million input tokens and $20 per million output tokens for Opus 5.6, and $2 and $10 for Sonnet 5.6 — exactly half. Both models also rolled out in Claude Duet, Anthropic's proactive agent for everyday work. Anthropic also doubled usage limits on eligible paid plans through 3 January.

There is a safety side too. Reports say Anthropic added stricter classifiers that redirect some high-risk requests, and Opus 5.6 carries data-retention conditions for some API accounts, with zero data retention available for eligible enterprise customers. Benchmark claims come mainly from Anthropic's own published table, so treat them as vendor claims until independent tests appear.

## What it means for you

If you use Claude for free, you are probably already on Sonnet 5.6. For business automation, the simple rule still works: use the cheaper Sonnet for routine volume, and save Opus for work where a mistake is expensive."""),
 dict(slug="gpt-live-1-2-voice-that-can-see", category="AI Models",
  title="GPT-Live-1.2: ChatGPT's Voice Can Now See Through Your Camera",
  description="OpenAI released GPT-Live-1.2 on 18 December, a voice model that listens, speaks and watches live video or your phone screen at the same time.",
  source_name="MacRumors",
  source_url="https://www.macrumors.com/2026/12/18/chatgpt-voice-live-video/",
  body="""OpenAI released a new voice model, GPT-Live-1.2, on 18 December 2026. It gains live video, so it can listen, speak and see all at once, MacRumors reported. During a voice conversation in the ChatGPT app on iPhone or Android, you can turn on the camera or share your phone screen, and the model answers about what it sees while you talk.

OpenAI says this is useful for step-by-step guidance, live feedback and translating written text, such as a menu or a street sign. The camera is only active when you switch live video on, or when you start screen sharing yourself. OpenAI also says reasoning and instruction following improved, and the model can tell speakers apart better in noisy rooms.

Live video and screen sharing are available to Plus, Pro, Business and Enterprise users, and GPT-Live-1.2 is now the default voice model for those plans. Free and Go users get GPT-Live-1.2 Quip, an audio-only version that OpenAI says understands speech better than the previous voice model but cannot see. OpenAI added 15 new voices, bringing the total to 41 across 11 languages.

OpenAI is honest about limits: with live video the model may miss quick movements, misread small text, or assume you finished a step you actually skipped. Benchmark scores in the announcement are OpenAI's own figures.

## What it means for you

A voice assistant that can see could help a shopkeeper check a product, a student practise speaking English, or a technician follow repair steps hands-free. Try it on small tasks first, and never trust it alone for safety, money or medical decisions."""),
 dict(slug="hinton-nadella-two-futures-ai", category="AI Opinion",
  title="Two Leaders, Two Futures: Hinton's Warning and Nadella's Golden Age",
  description="Geoffrey Hinton warned of a very bleak future if AI is not controlled, while Satya Nadella asked whether the AI golden age will actually help people living now.",
  source_name="Nasper Mushonga — Latest in AI Today",
  source_url="https://naspermushonga.co.uk/ai-today/2026-12-28",
  body="""Two of the most respected voices in AI described very different futures on the same weekend. Geoffrey Hinton, the Nobel laureate often called a godfather of AI, warned on ABC that the world faces a very bleak future if AI is not properly controlled. He listed risks including cyberattacks, AI-designed viruses and mass unemployment, and said AI could one day take over. Hinton suggested regulating AI the way medicines are approved, so companies must show a system does more good than harm before release.

Microsoft CEO Satya Nadella took a different angle. In an essay published on 27 December, titled A Golden Age for the Living, he asked whether the AI era will actually leave ordinary people better off. Nadella argued that progress should be measured by real results in people's lives, not only by benchmark scores, and that people must stay in charge of AI, with an emergency brake that authorised people can pull.

These views are not as opposite as they first sound. Hinton is warning about what happens without control. Nadella is asking what good control and good measurement look like. Both agree on one point: powerful technology alone does not guarantee a better life. Institutions, rules and honest measurement decide that.

Neither piece is a scientific finding. They are opinions from two leaders, reported in a roundup of the day's top AI stories, and readers should weigh them as arguments, not predictions that are certain to come true.

## What it means for you

For Bangladesh, the lesson is practical. Use AI to save time and serve customers better, but keep a human in charge of money, promises and sensitive decisions. Measure success by real results — faster replies, fewer lost leads — not by how impressive a tool sounds."""),
]

# ---------- cover images ----------
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
PALETTES = [  # (top colour, bottom colour, accent)
 ((11,18,48),(37,99,235),(34,211,238)), ((16,10,54),(109,40,217),(56,189,248)),
 ((6,32,54),(8,145,178),(45,212,191)), ((24,12,64),(59,130,246),(167,139,250)),
 ((8,28,44),(14,116,233),(34,211,238)), ((30,16,60),(124,58,237),(96,165,250)),
 ((5,36,52),(2,132,199),(52,211,153)), ((18,14,58),(79,70,229),(34,211,238)),
 ((10,24,60),(37,99,235),(244,185,66)), ((26,10,44),(147,51,234),(56,189,248)),
]

def cover(a, i):
    W, H = 1200, 630
    top, bot, acc = PALETTES[i % len(PALETTES)]
    angle = math.radians(20 + i * 32)  # different gradient direction per cover
    img = Image.new("RGB", (W, H))
    px = img.load()
    dx, dy = math.cos(angle), math.sin(angle)
    span = abs(W * dx) + abs(H * dy)
    for y in range(H):
        for x in range(0, W, 4):
            t = ((x * dx + y * dy) / span + 0.5)
            t = max(0.0, min(1.0, t))
            c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
            for xx in range(x, min(x + 4, W)):
                px[xx, y] = c
    d = ImageDraw.Draw(img, "RGBA")
    # decorative circles, position varies per cover
    cx, cy = 980 - (i % 4) * 90, 90 + (i % 3) * 70
    for r, alpha in [(300, 26), (210, 34), (130, 44)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=acc + (alpha,), width=3)
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=acc + (200,))
    # category pill
    cat_font = ImageFont.truetype(BOLD, 30)
    cat = a["category"].upper()
    tw = d.textlength(cat, font=cat_font)
    d.rounded_rectangle([64, 56, 64 + tw + 44, 116], radius=30, fill=acc + (255,))
    d.text((86, 70), cat, font=cat_font, fill=(8, 15, 35))
    # title, auto-fit
    size = 64
    while size > 34:
        font = ImageFont.truetype(BOLD, size)
        lines = []
        for para in a["title"].split(" — "):
            lines += textwrap.wrap(para, width=max(10, int(1020 / (size * 0.56))))
        if len(lines) <= 4 and max(d.textlength(l, font=font) for l in lines) <= 1040:
            break
        size -= 4
    y = 170
    for line in lines:
        d.text((66, y + 3), line, font=font, fill=(0, 0, 0, 110))
        d.text((64, y), line, font=font, fill=(255, 255, 255))
        y += int(size * 1.22)
    # footer wordmark + date
    d.rectangle([64, H - 96, 150, H - 90], fill=acc)
    d.text((64, H - 76), "AutoJukti", font=ImageFont.truetype(BOLD, 40), fill=(255, 255, 255))
    d.text((64 + d.textlength("AutoJukti", font=ImageFont.truetype(BOLD, 40)) + 16, H - 66),
           "· AI & Tech News · 28 Dec 2026", font=ImageFont.truetype(REG, 28), fill=(210, 225, 255))
    path = os.path.join(IMG, a["slug"] + ".png")
    img.save(path, optimize=True)
    return path

for i, a in enumerate(ARTICLES):
    words = len(a["body"].split())
    assert 250 <= words <= 400, (a["slug"], words)
    fm = "\n".join([
        "---",
        f'title: "{a["title"]}"',
        f'description: "{a["description"]}"',
        f'category: "{a["category"]}"',
        "date: 2026-12-28",
        'author: "AutoJukti Team"',
        f'image: images/{a["slug"]}.png',
        f'source_name: "{a["source_name"]}"',
        f'source_url: "{a["source_url"]}"',
        "---", ""])
    text = fm + a["body"] + f'\n\nSource: [{a["source_name"]}]({a["source_url"]})\n'
    with open(os.path.join(NEWS, a["slug"] + ".md"), "w", encoding="utf-8") as f:
        f.write(text)
    p = cover(a, i)
    print(f'{a["slug"]}: {words} words, image {os.path.getsize(p)} bytes')
print("done", len(ARTICLES))
