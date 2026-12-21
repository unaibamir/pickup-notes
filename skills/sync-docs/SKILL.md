---
name: sync-docs
description: Save what this session did, decided and left open into plain text notes in the project's docs folder. Use only when the user asks for sync-docs by name, usually before closing a chat.
license: MIT
argument-hint: "[optional: one thing to record, e.g. 'the database decision']"
disable-model-invocation: true
disallowed-tools: Agent, WebFetch, WebSearch
---

Save what matters from this session, so that a new session can pick up where this one stopped. The failure to avoid is finishing while something important exists only in this chat.

If I named something to record when I started this skill, record only that. Otherwise record everything from this session worth keeping.

Limits:

- Write only inside this project's folder. Do not write to a memory folder of your own or anywhere else on the computer.
- Do not run anything in the background, use the network, or commit or push to git.
- Never write down passwords, keys, tokens or other secrets. If one matters, note where it is kept, not its value.

## 1. Find the notes

Work from the project's root folder. If it already keeps notes under other names (a journal, a changelog, a decisions file), use those and match their style. Otherwise use these, creating `docs/` and a file only when there is something to put in it:

- `docs/NEXT.md`: where the project stands and what comes next.
- `docs/DECISIONS.md`: what was decided and why.
- `docs/JOURNAL.md`: what was done on each date, and lessons learned.

Read the notes that exist before you write, so you do not repeat them and can see what is out of date.

## 2. List what happened

Go through the whole conversation, not only the end, and make a numbered list of:

- work finished, and work started but not finished
- decisions, with the reason, and what they replace
- problems hit, with the cause and the fix
- facts about the project that the code does not show
- what is left to do, in order

Check a claim against the actual files when you can. If something was not tested or confirmed, say so in the note. Skip details that the code or git history already shows. If there is nothing worth saving, say so and stop.

## 3. Write it down

- **`NEXT.md`** starts with a `## Current state` section: today's date, what works, what is in progress. On a full save, rewrite this section and keep what is still true. If I named one thing to record, change only the lines about it. Below it, keep the list of next steps, and remove or tick off anything now done.
- **`DECISIONS.md`**: add new decisions with the date and the reason. When one replaces an older one, mark the old one as replaced. Do not delete it.
- **`JOURNAL.md`**: add a short dated entry. Do not rewrite old entries.

Use real dates, not "today" or "last week". Write short, plain sentences that make sense to someone who never saw this chat. Change only what this session changed.

## 4. Check before you finish

For each item on your list, name the file it is now in. If an item has no place, write it. Then ask: if this chat were cleared now, would a new session know what is done, what was decided and what to do next? If not, fix the notes.

## 5. Report

End with the full path of every file you created or changed, one per line, each marked new or changed, with a few words on what went into it. If you used notes the project already kept under other names, say so. If you changed nothing, say that. Mention anything you left out on purpose.
