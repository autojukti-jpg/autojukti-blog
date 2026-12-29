---
title: "AWS Now Runs OpenAI Codex Agents Inside Bedrock"
description: "Amazon Bedrock Managed Agents for OpenAI is in preview: AWS runs the Codex agent loop and session state, while commands and tools stay on compute you control."
category: "AI Tools"
date: 2026-12-29
author: "AutoJukti Team"
image: images/aws-bedrock-managed-agents-openai-preview.png
source_name: "Growth Engineer"
source_url: "https://growthengineer.ai/news/aws-opens-bedrock-managed-agents-for-openai-preview-in-four-regions"
---
Amazon Web Services has opened a preview of Amazon Bedrock Managed Agents for OpenAI, a service that runs OpenAI's Codex agent harness as a managed service on Amazon Bedrock, Growth Engineer reported from AWS's 28 December announcement. The harness is the software around a model that turns a request into finished work: it calls the model, runs the tool or command the model asks for, feeds the result back, and repeats until the turn is done.

The split of responsibility is the main idea. Inference and session state stay on Bedrock, so a conversation can carry context across turns, hours or days. Commands and local tools run in an execution environment the customer controls, reached through a small exec server that connects outward, so the customer's environment needs no inbound ports. Teams can choose no execution environment, a self-hosted machine, or AWS's AgentCore Runtime in their own account.

Access also follows AWS rules rather than OpenAI's. Requests are signed with AWS IAM credentials instead of an OpenAI API key, IAM users and the root user are refused, and calls can be recorded in AWS CloudTrail. The API follows OpenAI's Agents API patterns, so teams already building on OpenAI can reuse much of their approach. The preview is available in four AWS regions, including Asia Pacific (Mumbai).

AWS also published a safety warning with the launch: commands the model runs can reach whatever files, network and credentials the exec server can reach, so customers should limit what that environment can access, treat documents and tool results as untrusted input, and keep a person in the loop for actions with external effects. No general availability date was announced in the report.

## What it means for you

For agencies building AI agents for clients, managed agent loops remove a lot of plumbing: sessions, retries and context handling. The trade-off is trust and lock-in. Give any agent the smallest access that can do the job, keep a human approving anything that sends, spends or deletes, and test on your real workflow before committing.

Source: [Growth Engineer](https://growthengineer.ai/news/aws-opens-bedrock-managed-agents-for-openai-preview-in-four-regions)
