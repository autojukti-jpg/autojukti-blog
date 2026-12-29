---
title: "Anthropic Switches Off Hidden Claude Desktop Device Check"
description: "Anthropic disabled an experimental device inspection module in Claude Desktop after a researcher found extensive system checks. The company says it did not read chats."
category: "AI Safety"
date: 2026-12-29
author: "AutoJukti Team"
image: images/anthropic-claude-desktop-umber-finch-check-off.png
source_name: "CyberInsider"
source_url: "https://cyberinsider.com/anthropic-claude-desktop-device-fingerprinting/"
---
Anthropic says it has disabled an experimental device inspection mechanism inside Claude Desktop, after a researcher uncovered extensive system checks involving hardware identifiers, network configuration, security software and user activity, CyberInsider reported. The findings were shared on 27 December by a researcher using the alias WildVariable01, who reverse-engineered the Windows and macOS versions of the app.

The mechanism was internally named Umber Finch. It included an encrypted component bundled with Claude Desktop that ran only when enabled by a remote feature flag and when certain account conditions were met. In an offline test, the decrypted program made 153 native system queries and produced a report containing 136 fields. That offline report shows what the module could collect; it does not prove exactly what an ordinary Claude session transmitted.

Anthropic's Addy Osmani confirmed the mechanism was an abuse-prevention experiment on some Claude Desktop accounts, aimed at detecting account farms and people reselling access to Claude in violation of company policy. He said it did not read users' chats and that the test has been turned off. The researcher also found no evidence that chat messages or actual keystrokes were read along the examined path.

Still, the story raised a trust question. The check was remotely controlled, there was no dedicated user-facing setting to disable it, and the component's presence in the app meant it could in principle be reactivated without a software update, according to the report. Questions about how many accounts were included remain unanswered in the reporting.

## What it means for you

AI desktop apps can see much more of your computer than a browser tab can. Before installing one for your business, check what permissions it asks for, keep it updated, and use the web version for sensitive work if you are unsure. Companies fighting fraud still owe users a clear explanation before, not after, a hidden check is found.

Source: [CyberInsider](https://cyberinsider.com/anthropic-claude-desktop-device-fingerprinting/)
