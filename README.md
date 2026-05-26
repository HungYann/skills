# codex-skills

A curated Codex skills repository for personal productivity, project delivery, and workflow automation.

This repo organizes reusable skills (system + custom) so they can be discovered and used directly by Codex.

Repository: [HungYann/skills](https://github.com/HungYann/skills)

## Repository Overview

- Purpose: Keep reusable Codex skills in one place, version-controlled and easy to share.
- Audience: Codex users who want faster, repeatable workflows.
- Design: One skill per folder, each with a required `SKILL.md`.

## Skill Index

- [`.system/`](./.system) Built-in system skills bundle
- [`file-organizer/`](./file-organizer) Scan-only local file inventory skill
- [`job-search/`](./job-search) Job search workflow skill
- [`portfolio-designer/`](./portfolio-designer) Portfolio visual design skill
- [`portfolio-pm/`](./portfolio-pm) Portfolio product planning skill
- [`quick-memo/`](./quick-memo) Quick memo skill
- [`vercel-deploy/`](./vercel-deploy) Vercel deployment skill

## Resources and Links

- Codex Skills Home (local): `~/.codex/skills`
- Example custom skill: [`file-organizer/SKILL.md`](./file-organizer/SKILL.md)
- System skill templates: [`./.system/skill-creator`](./.system/skill-creator)
- Skill installer toolkit: [`./.system/skill-installer`](./.system/skill-installer)

## Quick Start

1. Clone this repository:

```bash
git clone git@github.com:HungYann/skills.git
```

2. Place or symlink into Codex skill path:

```bash
mkdir -p ~/.codex
ln -s ~/skills ~/.codex/skills
```

3. Ensure each skill contains:

- `SKILL.md` (required)
- `scripts/` (optional)
- `references/` (optional)
- `assets/` (optional)

## Maintenance

```bash
cd ~/.codex/skills
git add .
git commit -m "Update skills"
git push
```
