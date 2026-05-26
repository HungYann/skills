# codex-skills

Personal Codex skills collection.

This repository contains reusable skills for Codex, including system skills and custom skills (for example: `file-organizer`, `job-search`, `portfolio-designer`).

## Structure

- `.system/` Built-in/system skills
- `file-organizer/` Scan-only local file inventory skill
- `job-search/` Job search workflow skill
- `portfolio-designer/` Portfolio visual design skill
- `portfolio-pm/` Portfolio product planning skill
- `quick-memo/` Quick memo skill
- `vercel-deploy/` Vercel deployment skill

## Use in Codex

Place this repo (or selected skill folders) under:

```bash
~/.codex/skills
```

Each skill folder should contain `SKILL.md` (and optional `scripts/`, `references/`, `assets/`).

## Push to GitHub

```bash
cd ~/.codex/skills
git add README.md
git commit -m "Add repository README"
git push -u origin main
```
