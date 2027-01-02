---
title: "Claude Chat Titles Were Sent to an Outside Vendor for Over Two Years"
description: "Anthropic says Claude chat, project and artifact titles were unintentionally sent to fraud-detection vendor Sift from June 2024 to December 2026. Full conversations were not shared, it says."
category: "AI Safety"
date: 2027-01-02
author: "AutoJukti Team"
image: images/anthropic-claude-chat-titles-sent-to-sift.png
source_name: "Engadget"
source_url: "https://www.engadget.com/2361715/anthropic-claude-user-data-unintentionally-sent-to-a-fraud-detection-vendor/"
---
Anthropic has revealed a second privacy problem in a week. In a support article, the company said it recently discovered that chat, project and artifact titles from Claude were unintentionally sent to Sift, a vendor it uses for fraud detection, Engadget reported on 1 January 2027. In some limited cases, mobile location data was shared too.

The affected areas are Claude on the web and Claude Desktop on all plans, from June 2024 to December 2026, plus Claude Code on the web and in Desktop during 2026, and Claude Duet in late 2026. Anthropic said titles were not shared from the Claude API, Amazon Bedrock, Google Vertex AI, Microsoft Foundry, Claude Code in the terminal, or Claude for Government. Full conversations were not shared, according to the company.

A title sounds harmless, but it can still reveal a lot. Claude usually writes a short summary as the title, yet Anthropic notes titles can quote a prompt word for word, and users can edit them. Page addresses from links with a pre-filled prompt were also shared, and those addresses can contain the prompt itself. Location data may have been collected between September 2025 and July 2026 where a user had given the mobile app location access.

Anthropic said Sift does not need this data and should not have received it. Sift assured the company the titles were not used to train its models, and is working to delete the data. Anthropic is auditing what it shares with all its other vendors. It has not said how many users were affected.

## What it means for you

If you use Claude for client work in Bangladesh, refresh your web tabs, restart Claude Desktop and update the mobile app, as Anthropic advises. Then read your own chat titles like an outsider would. A simple habit helps everywhere: never put a client name, password or private detail in a chat title, a file name or a shared link.

Source: [Engadget](https://www.engadget.com/2361715/anthropic-claude-user-data-unintentionally-sent-to-a-fraud-detection-vendor/)
