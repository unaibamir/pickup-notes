# leftoff

Two skills that save where a coding session stopped and pick it up again in a new chat. Plain text files, nothing runs in the background.

- `sync-docs` saves what you did, what you decided and what is left as short notes in your project's `docs` folder.
- `recall-memory` reads those notes back in a new chat, checks them against your files and tells you where you stopped.

They work in [Claude Code](https://code.claude.com/docs) and [Codex](https://developers.openai.com/codex). Both tools use the same notes, so you can save in one and continue in the other. They are a simple alternative to memory plugins.

## Install

Download this repository (Code, then Download ZIP), unzip it, and open a terminal in the unzipped folder. The skills are plain text, so you can read them first. If you already have skills with these names, rename yours before you copy, because these would replace them.

### Claude Code

macOS and Linux:

```sh
mkdir -p ~/.claude/skills
cp -R skills/sync-docs skills/recall-memory ~/.claude/skills/
```

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills"
Copy-Item skills\sync-docs, skills\recall-memory "$env:USERPROFILE\.claude\skills\" -Recurse -Force
```

### Codex

macOS and Linux:

```sh
mkdir -p ~/.agents/skills
cp -R skills/sync-docs skills/recall-memory ~/.agents/skills/
```

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.agents\skills"
Copy-Item skills\sync-docs, skills\recall-memory "$env:USERPROFILE\.agents\skills\" -Recurse -Force
```

Start a new session afterwards. These steps install the skills for all your projects. For one project only, copy the two folders into `.claude/skills` (Claude Code) or `.agents/skills` (Codex) inside that project.

## Use

| | Claude Code | Codex |
| --- | --- | --- |
| Save, before you close the chat | `/sync-docs` | `$sync-docs` |
| Read it back, in a new chat | `/recall-memory` | `$recall-memory` |

In Codex you can also type `/skills` and pick one from the list.

You can add a topic, for example `/sync-docs the database decision` or `$recall-memory the contact form`.

The first time you save, the skill creates the files it needs: `docs/NEXT.md` (where things stand and what is next), `docs/DECISIONS.md` (what you decided and why) and `docs/JOURNAL.md` (what you did, by date). If you already keep notes under other names, it is told to use those.

Your tool may ask before it writes a file or runs a command, such as one that lists your files. Check what it wants to do, then allow it.

## Good to know

- Both skills are set to start only when you call them by name. Claude Code reads that setting from `SKILL.md` and Codex reads it from `agents/openai.yaml`, so copy the whole folders.
- `recall-memory` is told not to change anything. Claude Code also turns off its file editing tools while the skill runs. Codex has no such setting in a skill, so there it depends on the instructions.
- `sync-docs` is told to write only inside your project, to leave out passwords and keys, and not to commit or push. AI tools make mistakes, so read the notes before you share the project.
- If your `docs` folder is public, the notes are public too.
- Your tool reads the notes the way it reads any other file in a chat, and each run counts towards your normal usage.

## Remove

Delete the two folders. Your notes stay in your projects.

macOS and Linux:

```sh
# Claude Code
rm -r ~/.claude/skills/sync-docs ~/.claude/skills/recall-memory
# Codex
rm -r ~/.agents/skills/sync-docs ~/.agents/skills/recall-memory
```

Windows (PowerShell):

```powershell
# Claude Code
Remove-Item -Recurse "$env:USERPROFILE\.claude\skills\sync-docs", "$env:USERPROFILE\.claude\skills\recall-memory"
# Codex
Remove-Item -Recurse "$env:USERPROFILE\.agents\skills\sync-docs", "$env:USERPROFILE\.agents\skills\recall-memory"
```

## Licence

MIT, copyright 2026 Unaib Amir. See `LICENSE`.

This is a personal project. It is not made or endorsed by Anthropic or OpenAI.
