---
title: "Telegram's TinyASR Turns Speech to Text Offline in 75 Languages"
description: "Telegram Messenger published TinyASR, an offline speech recognition library with small models of about 30 to 38 MiB per language pack covering 75 languages, now under the Apache 2.0 licence."
category: "AI Tools"
date: 2026-12-30
author: "AutoJukti Team"
image: images/telegram-tinyasr-offline-speech-75-languages.png
source_name: "explainx.ai"
source_url: "https://explainx.ai/blog/telegram-tinyasr-on-device-speech-recognition-30-mb-75-languages-gpl-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog"
---
Telegram Messenger has published TinyASR, an offline speech recognition library that turns spoken words into text directly on a device, with no internet connection needed. Its model card on Hugging Face says the models are small — about 30 to 38 MiB per language pack — and run on mobile phones, desktop computers and in the browser through WebAssembly, explainx.ai reported.

TinyASR is not one giant model. It is a library plus a set of 38 language packs covering 75 languages and script variants, so an app downloads only the languages it needs. A separate small model called tinylid identifies which of 78 languages someone is speaking. The library is written in Rust, and the project also ships a live web demo where anyone can test transcription in the browser.

There was an important change this week. The code and models were first released under the GPL-3.0 licence, which would have required apps using them to open-source their own code. On 29 December the licence changed to Apache 2.0, a permissive licence that lets commercial apps use the library and models much more freely, according to the updated model card.

Be careful with accuracy claims. The benchmark numbers come mainly from the project's own benchmark page, covering 73 languages, rather than from a fully independent test. Real accuracy will depend on the language, the microphone and background noise, so test it on your own recordings before building a product on it.

## What it means for you

Offline speech-to-text is valuable where internet is slow, costly or private. A Bangladeshi app could let users dictate Bangla notes, search by voice, or caption videos without sending audio to a foreign server — if the Bangla pack proves accurate enough in testing. Small models like this are a reminder that useful AI does not always need a huge cloud bill.

Source: [explainx.ai](https://explainx.ai/blog/telegram-tinyasr-on-device-speech-recognition-30-mb-75-languages-gpl-december-2026?utm_source=rss&utm_medium=feed&utm_campaign=blog)
