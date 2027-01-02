---
title: "Codex Desktop Sent Code Changes Even With Analytics Turned Off"
description: "OpenAI confirmed a bug shipped in June 2026 made Codex Desktop upload local Git diffs even when analytics was disabled. The feature is now disabled and stored data is being deleted."
category: "AI Safety"
date: 2027-01-02
author: "AutoJukti Team"
image: images/openai-codex-desktop-git-diff-analytics-bug.png
source_name: "AgentsCamp"
source_url: "https://agentscamp.com/news/2027-01-01-openai-codex-desktop-git-diff-analytics-bypass"
---
OpenAI confirmed on 31 December 2026 that a bug in Codex Desktop caused the app to upload raw local Git diffs even when users had turned analytics off, AgentsCamp reported. A Git diff is the list of lines changed in a code project. The uploads could include untracked files that were not covered by the project's ignore rules.

The problem was shown in a careful public test filed on GitHub. A researcher ran the official app in a clean test container, set analytics to disabled and turned off model training, then watched the network traffic. The app still sent code-change events to OpenAI's servers, including test values shaped like secret keys placed in files the agent was never asked to read. A file protected by ignore rules was not sent. The researcher said every value was synthetic and there is no evidence a real credential leaked in that test.

OpenAI's Codex lead confirmed the bug was shipped in June 2026. The code that handles Git diffs after a turn took a different path from the rest of the analytics and missed the relevant checks, he said. OpenAI has disabled the feature, told its servers to discard these events, and begun deleting stored data. The company also said that if training was turned off, data was not used to train models, enforced on the server.

One gap remains: OpenAI says it will not keep records that would let it tell each user exactly what was uploaded from their machine.

## What it means for you

If your team in Bangladesh used Codex Desktop since June 2026, treat this seriously but calmly. Check that secret keys and passwords were never sitting in unignored project files. If they were, change those keys now. And keep secrets out of code folders as a daily habit, whatever tool you use.

Source: [AgentsCamp](https://agentscamp.com/news/2027-01-01-openai-codex-desktop-git-diff-analytics-bypass)
