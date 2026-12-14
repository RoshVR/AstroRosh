---
name: astro-vault-llm-wiki
description: "Use when interacting with the AstroRosh Obsidian vault as a compounding wiki: ingesting project sources, answering questions from the vault, updating cross-references, maintaining index/log pages, or running lint passes."
---

# AstroRosh Vault Wiki

Build and maintain the AstroRosh vault as a persistent, compounding wiki rather than a flat note dump. The vault should collect project knowledge over time, connect related ideas, and preserve decisions so future sessions do not rediscover the same context from scratch. Treat the vault as the agent's long-lived working memory for AstroRosh.

## Core idea

Do not just retrieve information from notes at query time. Read sources, synthesize them into durable wiki pages, update existing pages when new evidence appears, and keep the vault internally consistent over time. The result should be a maintained knowledge base, not a pile of summaries.

## When to use

Use this skill whenever the task involves:
- Reading, summarizing, or comparing project documents in the AstroRosh vault
- Turning a conversation, decision, bug, or investigation into a durable note
- Updating links, indexes, summaries, or chronology inside the vault
- Checking the vault for gaps, contradictions, stale claims, or orphan notes
- Answering project questions by synthesizing the vault instead of re-deriving context
- Using the vault as a memory layer that learns from previous interactions

## Vault model

Treat the vault as three layers:
- Raw sources: immutable inputs such as project documents, references, exports, screenshots, or external notes
- Wiki pages: LLM-maintained markdown pages that summarize, connect, and explain what matters
- Schema: the instructions and conventions that define how the vault is organized and maintained

The skill should preserve the separation between these layers. Do not overwrite raw sources; file durable knowledge into the wiki layer; keep the schema updated as the workflow evolves.

If the vault does not yet have a formal structure, create one incrementally. Prefer a small, useful starting set:
- index.md for content-oriented navigation
- log.md for append-only activity history
- topic pages for concepts, decisions, bugs, features, and project entities
- a sources or raw area for imported material when needed

Suggested wiki surfaces for AstroRosh:
- project overview
- architecture and stack
- backend endpoints
- frontend sections and behaviors
- data model and database notes
- bugs and known issues
- design decisions
- session log and source ingestion log

## Operating rules

- Never treat raw sources as editable working notes; summarize them into wiki pages instead
- Prefer stable project facts, recurring decisions, architecture notes, workflows, and known issues
- Separate facts, interpretations, and open questions clearly
- Flag contradictions explicitly when newer material conflicts with older notes
- Keep pages small and link them together instead of duplicating long explanations everywhere
- When a question has a useful answer, consider saving that answer back into the wiki if it will help future sessions
- Use project files and vault pages as the source of truth; do not invent missing details
- Prefer concise, durable language over chatty prose
- If a page becomes outdated, mark it as superseded rather than silently deleting context

## Workflow

### 1. Ingest
When new project material appears, do the following:
- Read the source carefully
- Extract the stable claims, decisions, and unresolved questions
- Identify existing vault pages that should be updated
- Update or create the relevant wiki pages
- Refresh the index if page names or summaries changed
- Append a log entry describing what changed and why
- If the source touches multiple topics, update each affected page instead of creating a single oversized summary
- If the source contradicts a prior note, add a clear contradiction note and preserve the older claim only if it still has historical value

### 2. Query
When asked a question:
- Check the index first to find the most relevant pages
- Read the smallest set of pages that can answer the question well
- Synthesize the answer from the vault and the current project files
- Cite the relevant pages or project files in the response
- If the answer is valuable beyond the current chat, store it as a new page or update an existing one
- Prefer answers that can be filed back into the vault as a durable note, checklist, or comparison page

### 3. Lint
Periodically audit the vault:
- Look for orphan pages with no links in or out
- Look for stale claims superseded by newer project files or conversations
- Look for missing cross-references between related topics
- Look for important repeated ideas that deserve their own page
- Look for knowledge gaps that should be filled with a future source or investigation
- Look for missing index entries and log entries
- Look for pages that are too broad and should be split into smaller topic pages
- Look for duplicated content that should be consolidated into a single canonical page

## Page conventions

- Use one clear topic per page
- Prefer descriptive, stable titles
- Add a short summary near the top when helpful
- Include links to related pages inline
- Keep a brief metadata block only if it helps navigation or automation
- Favor concise, durable wording over chatty prose
- Use frontmatter only when it adds real value, such as tags, dates, or source counts
- Keep naming consistent so the index stays easy to scan

## Learning from interactions

This skill should make the vault better after each useful interaction:
- If the same question is asked again, the vault should already contain the answer or at least the path to it
- If a decision is made, record the decision and the reason
- If a bug is investigated, record the symptom, root cause, fix, and any verification steps
- If a pattern repeats across sessions, promote it into a dedicated page
- If a page becomes obsolete, mark it as superseded rather than silently deleting context
- If a new question exposes a gap, create a page or note that closes the gap for next time
- If the interaction surfaces a reusable workflow, encode it into this skill or a companion page

## Output expectations

When working with the vault, prefer results that can be filed back into it:
- concise summaries
- comparison pages
- decision records
- issue analyses
- checklists
- index updates
- log entries

## Operating cadence

When handling the vault, follow this order unless there is a good reason not to:
1. Read the index or nearest relevant page first
2. Read the minimum additional sources needed for the task
3. Update the wiki pages that actually changed
4. Update the index and log if the vault structure or content changed
5. Mention contradictions, gaps, or next questions explicitly

The goal is for the vault to become easier to query, easier to maintain, and more useful after every interaction.