"""Check the skill files. Standard library only: python3 .github/check_skills.py"""
import json, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
SPEC = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
EXTRA = {"argument-hint", "disable-model-invocation", "disallowed-tools"}  # not in the open spec, read by some agents
errors = []

def check(ok, message):
    if not ok:
        errors.append(message)

skills = sorted(root.glob("skills/*/SKILL.md"))
check([s.parent.name for s in skills] == ["recall-notes", "save-notes"], "expected exactly the two skills")
for path in skills:
    where, text = path.parent.name, path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n(.+)", text, re.S)
    if not match:
        errors.append(f"{where}: no frontmatter or no instructions")
        continue
    fields = dict(line.split(": ", 1) for line in match[1].splitlines())
    name, about = fields.get("name", ""), fields.get("description", "")
    check(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) and len(name) <= 64, f"{where}: bad name")
    check(name == where, f"{where}: name differs from the folder")
    check(0 < len(about) <= 1024 and ": " not in about, f"{where}: bad description")
    check(set(fields) <= SPEC | EXTRA, f"{where}: unknown fields {set(fields) - SPEC - EXTRA}")
    check(fields.get("disable-model-invocation") == "true", f"{where}: must start by hand only (Claude Code)")
    codex = (path.parent / "agents/openai.yaml").read_text(encoding="utf-8")
    check("allow_implicit_invocation: false" in codex, f"{where}: must start by hand only (Codex)")
for file in ("plugin", "marketplace"):
    check(json.loads((root / f".claude-plugin/{file}.json").read_text(encoding="utf-8")).get("name") == "pickup-notes", f"{file}.json: bad name")

print("\n".join(errors) or "Skill files are fine.")
sys.exit(bool(errors))
