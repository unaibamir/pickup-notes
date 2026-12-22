<p align="center">
  <img src="assets/banner.svg" alt="pickup-notes: save where a coding session stopped, pick it up again in a new chat" width="100%">
</p>

<h1 align="center">pickup-notes</h1>

<p align="center">Keep context between AI coding sessions, in plain text files you can read.</p>

<p align="center">
  <a href="https://github.com/unaibamir/pickup-notes/releases"><img src="https://img.shields.io/github/v/release/unaibamir/pickup-notes?label=version" alt="Latest version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/unaibamir/pickup-notes" alt="MIT licence"></a>
  <a href="https://github.com/unaibamir/pickup-notes/actions/workflows/check.yml"><img src="https://github.com/unaibamir/pickup-notes/actions/workflows/check.yml/badge.svg?branch=main" alt="Skill file check"></a>
  <a href="#works-with"><img src="https://img.shields.io/badge/tested_in-Claude_Code_%7C_Codex-2f6f5e" alt="Tested in Claude Code and Codex"></a>
  <a href="https://github.com/unaibamir/pickup-notes"><img src="https://img.shields.io/github/stars/unaibamir/pickup-notes" alt="GitHub stars"></a>
</p>

An AI coding agent starts every new chat without the last one. pickup-notes is two free skills that hand a session over to the next: one saves where you stopped, the other reads it back.

- `save-notes` saves what you did, what you decided and what is left as short notes in your project, by default in its `docs` folder.
- `recall-notes` reads those notes in a new chat, checks them against your files and tells you where you stopped.

You start both yourself, and nothing keeps running in between. They are a simple alternative to memory plugins, for people who use Claude Code, Codex or a similar agent in a project folder on their own computer.

## Quick start

With [Node.js](https://nodejs.org) installed, run this in a terminal:

```sh
npx skills add unaibamir/pickup-notes -g -a claude-code codex -y
```

If it asks to install the `skills` package first, answer `y`. No Node.js? [Copy the files by hand](#install-by-hand), or [install the Claude Code plugin](#install-as-a-claude-code-plugin).

Used leftoff before? Read [Upgrading from leftoff](#upgrading-from-leftoff) first.

Then start a new session in your project:

| | Claude Code | Codex |
| --- | --- | --- |
| Save, before you close the chat | `/save-notes` | `$save-notes` |
| Read it back, in a new chat | `/recall-notes` | `$recall-notes` |

You can add a topic, for example `/save-notes the database decision` or `$recall-notes the contact form`. In the ChatGPT desktop app, type `@` and pick the skill.

### Three ways to save

| Type | What is saved |
| --- | --- |
| `/save-notes` | everything, into `NEXT.md`, `DECISIONS.md` and `JOURNAL.md` |
| `/save-notes video` | only the video part, quickly |
| `/save-notes plus video` | everything, plus `docs/video.md` with the full video detail, linked from `NEXT.md` |

Plain words work, so speech-to-text is fine: "everything plus a video file" does the same as `plus video`, and `plus video plus pricing` makes one file each. In Codex, start with `$` instead of `/`.

## Where your notes are saved

In your project, as normal files. `docs/` is the default place:

```text
your-project/
└── docs/
    ├── NEXT.md
    ├── DECISIONS.md
    ├── JOURNAL.md
    ├── video.md
    └── archive/
        └── NEXT-2026-03-04.md
```

| File | What goes in it | On the next save |
| --- | --- | --- |
| `docs/NEXT.md` | where things stand, the exact next action, skills to load if any, questions waiting on you, the next steps, and the date, git branch and commit of the last full save | the current state is rewritten, finished steps are removed |
| `docs/DECISIONS.md` | what you decided and why | new decisions are added, a replaced one is marked but not deleted |
| `docs/JOURNAL.md` | what was done on each date, and lessons learned | a new entry is added, old ones are not rewritten |
| `docs/video.md` | full detail on one subject, only when you ask for it with `plus video` | updated, not duplicated; `NEXT.md` keeps one line linking to it |
| `docs/archive/` | older text, moved there word for word when a note gets long | new files are added, named after the note and the date |

- Each file is created the first time there is something to put in it. There is no `archive` folder until a note gets long.
- If you add `plus` and a subject, `save-notes` is told to do a full save and also keep that subject in its own file, named after it. `recall-notes` is told to open that file only for your topic or the "Start here" step.
- If you name one topic without `plus`, `save-notes` is told to record only that. Nothing is moved, and the date and commit of the last full save stay as they were.
- If your project already keeps notes elsewhere or under other names, both skills are told to use those. The `archive` folder is then next to them.
- If one repository holds several projects, start the chat in the folder of the project you work on. The skills use the nearest notes in that folder or above it, up to the top of the repository.
- `save-notes` is told to end with the full path of each file it created or changed.
- `recall-notes` saves nothing.
- Everything above stays inside your project, unless you [add your own steps](#add-your-own-steps).

### When a note gets long

A full save with something to record checks the size of the notes first:

| Note | Limit | What moves to `docs/archive/` |
| --- | --- | --- |
| `NEXT.md` | 150 lines or 20 KB, or more than one current state | the whole file. A short new one is started, with the steps that are still open and a link to the old one |
| `DECISIONS.md` | 300 lines or 40 KB | decisions that were replaced; the ones that still apply stay |
| `JOURNAL.md` and subject files | 300 lines or 40 KB | the oldest entries |

The agent reads the old `NEXT.md` to find steps that are still open. With a very long file it can miss some, so check the new list against the archive once.

Decisions that still apply always stay in `DECISIONS.md`, however long it gets. If the move is not safe or fails, the note stays where it is, the session is still saved, and you get a warning.

### Add your own steps

Without instructions from you, the skills are told to write only inside your project. If you want something extra after each save, add it to your own global instructions, `~/.claude/CLAUDE.md` for Claude Code or `~/.codex/AGENTS.md` for Codex. For example:

```markdown
After `save-notes`, also copy the project's `docs` folder to `my-notes-backup` in my home folder.
```

`save-notes` is told to do this after the notes are saved and to list it in its report. If the extra step comes from a file inside the project, someone else may have written it, so `save-notes` is told to show you the command and ask first. Extra steps may not use the network, commit or push.

### What else is stored

The skills have no database, no background process and no server of their own. Your AI tool still processes the chat and the notes under its own terms, and it may keep its own session history or memory. These skills do not control that.

The notes go into git only if you commit them. If you publish the project, committed notes are public too. To keep them private, add these lines to `.gitignore` before the first commit, plus one for each subject file such as `docs/video.md`, or just `docs/` if that folder holds nothing else:

```gitignore
docs/NEXT.md
docs/DECISIONS.md
docs/JOURNAL.md
docs/video.md
docs/archive/
```

If git ignores a note but not `docs/archive/`, `save-notes` is told to leave that note where it is and to ask you to add that line.

## Example

This project is made up. You type `/save-notes`, and `docs/NEXT.md` could look like this:

```markdown
# Next

## Current state

Last full save: 2026-03-04, branch `main`, commit `1a2b3c4`, uncommitted: `contact.html`

**Start here:** create `send.php` to receive the form in `contact.html`, then run `php -S localhost:8000` and send a test message.

- `contact.html` has a form that posts to `/send.php`. Not opened in a browser.
- There is no backend yet, so messages sent from the form reach no one.

**Waiting on you:**
- Which address should the messages go to?

## Next steps

1. Create `send.php`.
2. Do not publish the contact page until sending works.
```

The next day you open a new chat and type `/recall-notes`. The answer is along these lines:

> **Waiting on you:** which address should the messages go to?
>
> **Where it stands** (notes from 2026-03-04): the contact form is built, but sending does not work yet. One commit since then, which adds the page.
>
> **Decisions that matter now:** a plain HTML form instead of a form service, because the club does not want a monthly fee.
>
> **What is next:** start with `send.php`, test it, then publish the page.
>
> **Not confirmed:** nobody has opened the form in a browser.
>
> **Read:** the three notes and `contact.html`. **Not read:** `README.md`.

## How it works

1. **Save.** `save-notes` goes through the whole chat, lists what matters, and writes it into the notes. It is told to leave out passwords, keys and personal details such as emails, to link to specs and commits instead of copying them, and not to commit or push. A note that has grown too long is moved to `docs/archive/` first.
2. **Close the chat.** The notes are ordinary files, so nothing depends on the chat, the tool or the computer you used.
3. **Pick up again.** `recall-notes` reads the current state, then only the decisions and journal entries that matter for the next steps or your topic. It shows the questions waiting on you first, treats recorded decisions as settled, lists what changed in git since the last full save, says what is out of date and what it did not read, and waits for you to choose what to do.

Your tool may ask before it writes a file or runs a command, such as one that lists your files. Check what it wants to do, then allow it. AI tools make mistakes, so read the notes before you rely on them or share them.

## Works with

The skills use the open [Agent Skills](https://agentskills.io) format. The folders below are for all your projects.

| Agent | Folder | How to start it | Starts only when you ask | Status |
| --- | --- | --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills` | `/save-notes` | yes | Tested |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills` | `$save-notes` | yes | Tested |
| [Cursor](https://cursor.com/docs/skills) | `~/.cursor/skills` or `~/.agents/skills` | `/save-notes` | yes | Should work, from its docs |
| [GitHub Copilot in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills) | `~/.copilot/skills` | `/save-notes` | yes | Should work, from its docs |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) | `~/.copilot/skills` or `~/.agents/skills` | `/save-notes` in your prompt | not documented | Should work, from its docs |
| [OpenCode](https://opencode.ai/docs/skills/) | `~/.agents/skills` | `@save-notes` in your prompt | yes | Should work, from its docs |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.gemini/skills` or `~/.agents/skills` | ask it to use `save-notes` | no, but it asks you first | Should work, from its docs |
| [Cline](https://docs.cline.bot/customization/skills) | `~/.cline/skills` | `/save-notes` | not documented | Should work, from its docs |
| [goose](https://goose-docs.ai/docs/guides/context-engineering/using-skills) | `~/.agents/skills` | `/skills save-notes` | not documented | Should work, from its docs |
| [Devin Desktop](https://docs.windsurf.com/windsurf/cascade/skills) | `~/.config/devin/skills` or `~/.agents/skills` | `/save-notes` | not documented | Should work, from its docs |

If your agent does not support skills, open [`save-notes/SKILL.md`](skills/save-notes/SKILL.md) or [`recall-notes/SKILL.md`](skills/recall-notes/SKILL.md) and paste the text into the chat, or keep the file in your project and ask the agent to follow it.

If you try one of the untested agents, please [say how it went](https://github.com/unaibamir/pickup-notes/issues).

## Other ways to install

### Install by hand

[Download the ZIP](https://github.com/unaibamir/pickup-notes/archive/refs/heads/main.zip), unzip it, and open a terminal in the unzipped folder, the one that contains `skills`. If it is in your Downloads folder, that is `cd ~/Downloads/pickup-notes-main`. On Windows it can be one level deeper: `cd ~\Downloads\pickup-notes-main\pickup-notes-main`.

If you already have skills with these names, rename yours first, because these would replace them.

macOS and Linux:

```sh
# Claude Code
mkdir -p ~/.claude/skills
cp -R skills/save-notes skills/recall-notes ~/.claude/skills/
# Codex
mkdir -p ~/.agents/skills
cp -R skills/save-notes skills/recall-notes ~/.agents/skills/
```

Windows (PowerShell):

```powershell
# Claude Code
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills"
Copy-Item skills\save-notes, skills\recall-notes "$env:USERPROFILE\.claude\skills\" -Recurse -Force
# Codex
New-Item -ItemType Directory -Force "$env:USERPROFILE\.agents\skills"
Copy-Item skills\save-notes, skills\recall-notes "$env:USERPROFILE\.agents\skills\" -Recurse -Force
```

For another agent, copy the two folders into its folder from the table above. For one project only, copy them into `.claude/skills` (Claude Code) or `.agents/skills` (Codex) inside that project. Inside WSL on Windows, follow the Linux steps.

### Install as a Claude Code plugin

Type these inside Claude Code:

```text
/plugin marketplace add unaibamir/pickup-notes
/plugin install pickup-notes@pickup-notes
```

Plugin skills carry the plugin's name, so you type `/pickup-notes:save-notes` and `/pickup-notes:recall-notes`.

### What each way puts on your computer

| | Files |
| --- | --- |
| `npx skills` | the skills in `~/.agents/skills`, links to them in `~/.claude/skills`, a list of installed skills in `~/.agents/.skill-lock.json`, and npm's usual cache in `~/.npm` |
| By hand | only the two folders you copy |
| Claude Code plugin | a copy and its records in `~/.claude/plugins`, and an entry in `~/.claude/settings.json` |

The [`skills` installer](https://github.com/vercel-labs/skills) is a separate open source tool from Vercel. It sends anonymous usage data, which you can turn off by setting `DISABLE_TELEMETRY=1`. Keep the `-a claude-code codex` part and list only the agents you use. Without that list, `-y` adds folders for every agent it knows. The installer replaces skills that have the same names.

### Remove

Your notes stay in your projects. Use the way you installed:

```sh
npx skills remove save-notes recall-notes -g -y
```

By hand on macOS and Linux:

```sh
# Claude Code
rm -r ~/.claude/skills/save-notes ~/.claude/skills/recall-notes
# Codex
rm -r ~/.agents/skills/save-notes ~/.agents/skills/recall-notes
```

By hand on Windows (PowerShell):

```powershell
# Claude Code
Remove-Item -Recurse "$env:USERPROFILE\.claude\skills\save-notes", "$env:USERPROFILE\.claude\skills\recall-notes"
# Codex
Remove-Item -Recurse "$env:USERPROFILE\.agents\skills\save-notes", "$env:USERPROFILE\.agents\skills\recall-notes"
```

As a plugin, inside Claude Code: `/plugin uninstall pickup-notes@pickup-notes`.

## Upgrading from leftoff

Before version 2.0.0 this project was called leftoff, and the skills were `sync-docs` and `recall-memory`. They are now `save-notes` and `recall-notes`. What they do has not changed.

Remove the old skills the way you installed them, then install the new ones with the [Quick start](#quick-start). First check that the folders below hold the leftoff skills and not skills of your own with the same names.

```sh
npx skills remove sync-docs recall-memory -g -y
```

By hand on macOS and Linux:

```sh
# Claude Code
rm -r ~/.claude/skills/sync-docs ~/.claude/skills/recall-memory
# Codex
rm -r ~/.agents/skills/sync-docs ~/.agents/skills/recall-memory
```

By hand on Windows (PowerShell):

```powershell
# Claude Code
Remove-Item -Recurse "$env:USERPROFILE\.claude\skills\sync-docs", "$env:USERPROFILE\.claude\skills\recall-memory"
# Codex
Remove-Item -Recurse "$env:USERPROFILE\.agents\skills\sync-docs", "$env:USERPROFILE\.agents\skills\recall-memory"
```

As a plugin, inside Claude Code: `/plugin marketplace remove leftoff`. This also uninstalls the leftoff plugin. Then follow [Install as a Claude Code plugin](#install-as-a-claude-code-plugin).

Notes you already saved keep working. They are the same files in the same places, so `recall-notes` reads them and `save-notes` adds to them.

## FAQ

### How is this different from resuming a session?

Resuming reopens the old chat in the tool where you had it. pickup-notes leaves short notes that you can read, correct, commit, and open in a different tool.

### Is this the same as AGENTS.md or CLAUDE.md?

No. Those files hold standing instructions for the agent. These notes hold what changes: where the work stands, what you decided, and what is next. `recall-notes` starts with the notes and opens those files only when it needs them.

### Can I save in Claude Code and continue in Codex?

Yes. Both read and write the same files, and this was tested in both directions.

### When should I save?

Before you close or clear a chat, or when a long session is about to run out of room. A save covers only what is still in the chat.

### Can it start by itself?

Not in the agents marked "yes" in the table. In the others the agent might choose a skill on its own. The skill descriptions ask it not to.

### Can `recall-notes` change my files?

It is told not to. Claude Code also turns off its file editing tools while the skill runs. Other agents depend on the instructions.

### Does it work without git?

Yes. The notes then carry only the date of the last full save, and `recall-notes` checks them against your files.

### Does it cost anything?

The skills are free. Each run counts towards the normal usage of your AI tool.

## Contributing

[Open an issue](https://github.com/unaibamir/pickup-notes/issues) if something is wrong or unclear, and name the agent and its version. For a change to a skill, try it once in a real project and run `python3 .github/check_skills.py` before you send a pull request.

## Licence

[MIT](LICENSE), copyright 2026 Unaib Amir. This is a personal project. It is not made or endorsed by the makers of the tools named here.

Made by Unaib Amir: [unaib.com](https://unaib.com), [GitHub](https://github.com/unaibamir), [YouTube](https://www.youtube.com/@unaibamir), [Instagram](https://www.instagram.com/unaibamir/).
