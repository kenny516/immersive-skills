# Contributing to Immersive Skills

Thanks for helping. This plugin is only useful if Claude can trust what the skills say,
so the bar for content is high and the bar for everything else is low.

## The one rule: cite what you read

- Every number, setting, menu path, package name or best practice in a skill must come
  from a source you have read yourself, preferably the vendor's own documentation
  (Meta, Unity, Apple, Google, Khronos, W3C, Godot, Epic, a library's official docs).
- Add the source to the skill's `## References` section and to
  [docs/REFERENCES.md](docs/REFERENCES.md).
- If you are not sure, leave it out or add it to the "Open points" list in
  `docs/REFERENCES.md` instead of guessing.
- Write in your own words. Do not paste text from documentation, other plugins or blog
  posts, and respect the licence of anything you quote.

## Skill format

Each skill lives in `skills/<skill-name>/SKILL.md`:

```markdown
---
name: skill-name            # same as the folder, kebab-case
description: Use when ...   # when Claude should use it, with the words people actually type
---

# Title

Short steps, tables and checklists. Under 500 lines.

## References

- Publisher, page title: https://...
```

- Put long tables or examples in extra files next to `SKILL.md` and link them.
- The description decides when Claude loads the skill. Start it with "Use when" and
  list concrete triggers (tools, error messages, tasks), not a summary of the content.
- Keep the router table in `skills/using-immersive-skills/SKILL.md` up to date when you
  add or rename a skill, and the table in `README.md` too.

## Check your change

```bash
python3 scripts/check-skills.py .
python3 scripts/build-references.py .   # rebuilds docs/REFERENCES.md from the skills
claude plugin validate .
```

`build-references.py` keeps the "Open points" section of `docs/REFERENCES.md` as it is,
so add anything you could not confirm there by hand.

Then try it for real: add your local copy as a marketplace, install the plugin and ask
Claude a question your change should answer.

```bash
claude plugin marketplace add ./
claude plugin install immersive-skills@immersive-skills
```

## Pull requests

- One topic per pull request.
- Say what you changed, which sources you read, and how you tested it.
- Add a line to `CHANGELOG.md` under "Unreleased".

## Reporting a problem

Open an issue with the skill name, what Claude said, what the correct answer is, and a
link to the source that shows it.
