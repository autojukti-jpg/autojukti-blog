insert into public.blog_articles (slug,title,description,category,author,body_md,image_url,source_name,source_url,status,featured,published_at) values
($aj$anthropic-claude-chat-titles-sent-to-sift$aj$,$aj$Claude Chat Titles Were Sent to an Outside Vendor for Over Two Years$aj$,$aj$Anthropic says Claude chat, project and artifact titles were unintentionally sent to fraud-detection vendor Sift from June 2024 to December 2026. Full conversations were not shared, it says.$aj$,$aj$AI Safety$aj$,$aj$AutoJukti Team$aj$,$aj$Anthropic has revealed a second privacy problem in a week. In a support article, the company said it recently discovered that chat, project and artifact titles from Claude were unintentionally sent to Sift, a vendor it uses for fraud detection, Engadget reported on 1 January 2027. In some limited cases, mobile location data was shared too.

The affected areas are Claude on the web and Claude Desktop on all plans, from June 2024 to December 2026, plus Claude Code on the web and in Desktop during 2026, and Claude Duet in late 2026. Anthropic said titles were not shared from the Claude API, Amazon Bedrock, Google Vertex AI, Microsoft Foundry, Claude Code in the terminal, or Claude for Government. Full conversations were not shared, according to the company.

A title sounds harmless, but it can still reveal a lot. Claude usually writes a short summary as the title, yet Anthropic notes titles can quote a prompt word for word, and users can edit them. Page addresses from links with a pre-filled prompt were also shared, and those addresses can contain the prompt itself. Location data may have been collected between September 2025 and July 2026 where a user had given the mobile app location access.

Anthropic said Sift does not need this data and should not have received it. Sift assured the company the titles were not used to train its models, and is working to delete the data. Anthropic is auditing what it shares with all its other vendors. It has not said how many users were affected.

## What it means for you

If you use Claude for client work in Bangladesh, refresh your web tabs, restart Claude Desktop and update the mobile app, as Anthropic advises. Then read your own chat titles like an outsider would. A simple habit helps everywhere: never put a client name, password or private detail in a chat title, a file name or a shared link.

Source: [Engadget](https://www.engadget.com/2361715/anthropic-claude-user-data-unintentionally-sent-to-a-fraud-detection-vendor/)$aj$,$aj$images/anthropic-claude-chat-titles-sent-to-sift.png$aj$,$aj$Engadget$aj$,$aj$https://www.engadget.com/2361715/anthropic-claude-user-data-unintentionally-sent-to-a-fraud-detection-vendor/$aj$,$aj$published$aj$,false,$aj$2027-01-02T12:00:00Z$aj$),
($aj$openai-codex-desktop-git-diff-analytics-bug$aj$,$aj$Codex Desktop Sent Code Changes Even With Analytics Turned Off$aj$,$aj$OpenAI confirmed a bug shipped in June 2026 made Codex Desktop upload local Git diffs even when analytics was disabled. The feature is now disabled and stored data is being deleted.$aj$,$aj$AI Safety$aj$,$aj$AutoJukti Team$aj$,$aj$OpenAI confirmed on 31 December 2026 that a bug in Codex Desktop caused the app to upload raw local Git diffs even when users had turned analytics off, AgentsCamp reported. A Git diff is the list of lines changed in a code project. The uploads could include untracked files that were not covered by the project's ignore rules.

The problem was shown in a careful public test filed on GitHub. A researcher ran the official app in a clean test container, set analytics to disabled and turned off model training, then watched the network traffic. The app still sent code-change events to OpenAI's servers, including test values shaped like secret keys placed in files the agent was never asked to read. A file protected by ignore rules was not sent. The researcher said every value was synthetic and there is no evidence a real credential leaked in that test.

OpenAI's Codex lead confirmed the bug was shipped in June 2026. The code that handles Git diffs after a turn took a different path from the rest of the analytics and missed the relevant checks, he said. OpenAI has disabled the feature, told its servers to discard these events, and begun deleting stored data. The company also said that if training was turned off, data was not used to train models, enforced on the server.

One gap remains: OpenAI says it will not keep records that would let it tell each user exactly what was uploaded from their machine.

## What it means for you

If your team in Bangladesh used Codex Desktop since June 2026, treat this seriously but calmly. Check that secret keys and passwords were never sitting in unignored project files. If they were, change those keys now. And keep secrets out of code folders as a daily habit, whatever tool you use.

Source: [AgentsCamp](https://agentscamp.com/news/2027-01-01-openai-codex-desktop-git-diff-analytics-bypass)$aj$,$aj$images/openai-codex-desktop-git-diff-analytics-bug.png$aj$,$aj$AgentsCamp$aj$,$aj$https://agentscamp.com/news/2027-01-01-openai-codex-desktop-git-diff-analytics-bypass$aj$,$aj$published$aj$,false,$aj$2027-01-02T12:00:00Z$aj$),
($aj$new-york-raise-act-ai-safety-law-effect$aj$,$aj$New York's AI Safety Law Is Now in Force With a 72-Hour Clock$aj$,$aj$New York's RAISE Act took effect on 1 January 2027. Frontier AI developers must report critical safety incidents within 72 hours and publish transparency reports for new models.$aj$,$aj$AI Policy$aj$,$aj$AutoJukti Team$aj$,$aj$New York's Responsible AI Safety and Education Act, known as the RAISE Act, went into force on 1 January 2027, Channel News Asia reported. Frontier artificial intelligence developers operating in New York must now report critical safety incidents to a state agency within 72 hours, and publish transparency reports when they release new or substantially different models, Governor Kathy Hochul said.

The law's definition of a critical safety incident is narrow. It covers things such as theft of or tampering with a model's underlying weights that causes death or injury, loss of control of a model that causes death or injury, and harm from a catastrophic risk. A catastrophic risk is one that could contribute to the death or serious injury of more than 50 people, or very large damage, from a single incident.

Larger frontier developers have extra duties. They must develop, implement and publish comprehensive AI safety frameworks, file quarterly assessments of catastrophic risks, and register with the state office that runs the law. Anthropic, Google, Meta, Microsoft, OpenAI and SpaceX have already registered, the governor's office said. Starting in 2028, the office will publish annual reports summarising the incident reports it received.

The state attorney general can bring civil actions against large frontier developers that fail to submit required reporting or make false statements. This is a reporting and transparency law. It does not ban any model, and it does not cover ordinary AI errors or customer complaints.

## What it means for you

A Bangladeshi business that only uses AI tools has nothing to file under this law. But the direction matters: big AI companies must now explain their safety work in public and report serious incidents fast. When you choose an AI provider for customer data, published safety frameworks are one more real thing you can read and compare.

Source: [Channel News Asia](https://www.channelnewsasia.com/business/new-yorks-ai-safety-law-takes-effect-requiring-developers-report-critical-incidents-within-72-hours-6745791)$aj$,$aj$images/new-york-raise-act-ai-safety-law-effect.png$aj$,$aj$Channel News Asia$aj$,$aj$https://www.channelnewsasia.com/business/new-yorks-ai-safety-law-takes-effect-requiring-developers-report-critical-incidents-within-72-hours-6745791$aj$,$aj$published$aj$,false,$aj$2027-01-02T12:00:00Z$aj$),
($aj$plaud-recordings-transcripts-breach$aj$,$aj$Plaud Breach Exposed Some Users' Recordings and Transcripts$aj$,$aj$AI note-taking firm Plaud says an unauthorised actor accessed some customers' recordings, transcriptions and AI summaries in its cloud storage. It has not said how many people were affected.$aj$,$aj$AI News$aj$,$aj$AutoJukti Team$aj$,$aj$AI note-taking company Plaud has reported a cybersecurity incident in which some customers' voice recordings, transcriptions and AI summaries were accessed by an unauthorised actor, Channel News Asia reported on 1 January 2027. Plaud makes small recorders and wearables that turn conversations into written notes with AI.

The company said in a notice on 31 December that it detected potential unauthorised activity in a limited portion of its Amazon Web Services cloud storage on 15 December. On 31 December it found that certain files belonging to some customer workspaces were affected. The information affected varies by individual, and Plaud said it has no evidence so far that the data has been misused.

Plaud said it shut down the unauthorised access, notified law enforcement and hired independent cybersecurity experts. It told Channel News Asia that its global operations are undisrupted, its devices remain secure, and the unauthorised access has been remediated. Customers will receive an email confirming whether their information was affected.

Important details are still missing. Plaud did not say how many customers were affected, how the unauthorised access happened, or how long it lasted. It also warned customers to be careful with unexpected emails, calls or messages about the incident, saying it will never ask for a password, verification code or full payment details.

## What it means for you

A recording is more sensitive than a note, because it holds real voices and everything said around the main point. If you record meetings or classes with any AI tool, ask where the audio is stored, who can open it, and how you delete it. Keep truly private conversations out of cloud recorders, and delete old recordings you no longer need.

Source: [Channel News Asia](https://www.channelnewsasia.com/singapore/plaud-ai-start-up-cybersecurity-incident-6745676)$aj$,$aj$images/plaud-recordings-transcripts-breach.png$aj$,$aj$Channel News Asia$aj$,$aj$https://www.channelnewsasia.com/singapore/plaud-ai-start-up-cybersecurity-incident-6745676$aj$,$aj$published$aj$,false,$aj$2027-01-02T12:00:00Z$aj$),
($aj$arcee-neo-flash-neo-lite-open-models$aj$,$aj$Arcee Releases Two Large Open-Weight Models, Neo Flash and Neo Lite$aj$,$aj$US startup Arcee AI released Neo-Flash-Base and Neo-Lite-Base on 1 January 2027, open-weight base models with 426 billion and 206 billion parameters. They are not chat assistants yet.$aj$,$aj$AI Models$aj$,$aj$AutoJukti Team$aj$,$aj$US artificial intelligence startup Arcee AI released two large open-weight language models on 1 January 2027, TMCnet Insight reported. Neo-Flash-Base and Neo-Lite-Base are the first members of Arcee's second generation of pretrained models, and both are available for download through Hugging Face.

Neo-Flash-Base contains 426 billion parameters but activates only about 7 billion during a single pass through its layers. Its unusual design is layer looping: the middle layers run three times for every token, so the model does more computation without storing more weights. Arcee trained it on 18 trillion tokens in about 19 days. Neo-Lite-Base is smaller at 206 billion parameters, with about 4 billion active per token, but Arcee says it was trained on 65 trillion tokens, which the company calls the largest publicly reported training token budget for an open-weight model. That is a company claim, not an independent measurement.

Both models support context windows of more than half a million tokens, and both are released under the OpenMDW 1.1 licence, which permits commercial use, modification and redistribution subject to its conditions.

The honest limit: these are base models. They have not been instruction-tuned, so they continue text rather than hold a conversation or follow commands like a finished assistant. Arcee plans a technical report and post-trained versions, but has given no dates. The downloads are also hundreds of gigabytes, so they need serious server hardware, not a home laptop.

## What it means for you

Open-weight models matter for Bangladesh because they can eventually run inside a company's own systems, keeping customer data at home. For now, wait for the post-trained versions and independent tests. When any open model appears, read the licence first and judge it on your own real tasks, not on parameter size alone.

Source: [TMCnet Insight](https://insight.tmcnet.com/insight/two-open-ai-models-mark-arcees-next-bet-on-efficient-training-de7af9)$aj$,$aj$images/arcee-neo-flash-neo-lite-open-models.png$aj$,$aj$TMCnet Insight$aj$,$aj$https://insight.tmcnet.com/insight/two-open-ai-models-mark-arcees-next-bet-on-efficient-training-de7af9$aj$,$aj$published$aj$,false,$aj$2027-01-02T12:00:00Z$aj$)
on conflict (slug) do nothing;
