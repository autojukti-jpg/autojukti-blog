---
title: "Sand.ai Releases MAGI-2 Video Model Weights — With Strict Limits"
description: "MAGI-2 is a 482B-parameter model that generates video and sound together. The weights are downloadable, but commercial use needs a separate written licence."
category: "AI Models"
date: 2026-12-29
author: "AutoJukti Team"
image: images/sand-ai-magi-2-open-weights-video-audio.png
source_name: "Hugging Face — sand-ai/MAGI-2"
source_url: "https://huggingface.co/sand-ai/MAGI-2"
---
Sand.ai has published the weights of MAGI-2, an audio-video generation model with 482 billion parameters, about 27 billion of them active per token, according to its model card on Hugging Face. The model generates a video together with its sound in one pass: from a text prompt, from a prompt plus a first-frame image, or from a prompt plus reference images, videos and audio.

The downloadable version produces 540p or 720p output, at 25 or 12.5 frames per second, with stereo audio generated directly at that size. The model card lists a mixture-of-experts design with 40 layers, where video, audio and text tokens share one sequence on a common time axis. The diffusion transformer download alone is listed at 965 GB.

This is not a model for an ordinary computer. The model card says inference needs eight GPUs with about 240 GB of memory each, because every GPU holds a large share of the transformer and peak memory use is high. That puts running MAGI-2 yourself in research-cluster territory, not on a home PC or a single cloud card.

The licence matters just as much. The weights are released under the MAGI Model Community License Agreement v1.0. Non-commercial use is free: personal learning and creative work, non-profit teaching, academic research and non-profit open-source projects may download, run, modify and share it. Commercial use needs a separate written licence at any scale, including internal evaluation by a for-profit organisation and offering MAGI-2 as a hosted service. Using MAGI-2 or its outputs to train other models is also barred without written permission.

## What it means for you

For Bangladeshi creators, the headline is not the parameter count; it is the licence and the hardware. A downloadable model is not automatically free for business use. Always read the licence before using any AI model in client work, ads or a product you sell, and check the hardware requirement before planning around it.

Source: [Hugging Face — sand-ai/MAGI-2](https://huggingface.co/sand-ai/MAGI-2)
