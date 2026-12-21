# Beginner's guide to CIZEN GitHub bots

This is your starter manual. You do not need to know Git or programming to run the safe tools.

## First: GitHub vocabulary

| Word | Meaning |
| --- | --- |
| Repository (repo) | A project folder stored on GitHub. Your profile repo is `Cizen-glitch/Cizen-glitch`. |
| README | The document GitHub displays on your profile. |
| Commit | A saved version of files. |
| Issue | A task, bug report, or idea. |
| Pull request (PR) | A proposed change to review before it is merged. |
| Action | GitHub's system for running scripts on a hosted computer. |
| Workflow / bot | An automated recipe described in `.github/workflows/`. |
| Run | One execution of a workflow. Green means success; red means the job failed. |
| Artifact | A file produced by a bot that you can download from its completed run. |

## 1. Visit your bot control center

Open https://github.com/Cizen-glitch/Cizen-glitch/actions

On the left you will see workflow names. Click one workflow to view its history and results.

**To run a manually enabled bot:**

1. Choose a workflow from the left sidebar.
2. Click **Run workflow** at the top right of its workflow history (on desktop).
3. Choose **Branch: main**.
4. If inputs appear, select them.
5. Click the green **Run workflow** button.
6. Refresh the page if needed, open the newest run, and click the job name to view logs and the **Summary**.
7. If a workflow produces a ZIP or CSV artifact, scroll down to **Artifacts** on that run page and download it.

Only workflows containing `workflow_dispatch` display **Run workflow**. Other bots start from events.

## 2. Your new No-AI Emergency Toolkit

Open https://github.com/Cizen-glitch/Cizen-glitch/actions/workflows/no-ai-toolkit.yml

Choose:
- **task = utm** — Generate a tagged product link and downloadable CSV, great for sharing and measuring traffic.
- **task = audit** — Examine a public product homepage: response, final URL, title, meta description, heading, canonical and basic robots/sitemap availability.
- **task = starter** — Generate a **downloadable ZIP containing HTML, CSS and instructions** for a clean starter landing page. It is not automatically published.

**product** can be `progressxp`, `dlc`, `elite` or `property`. `campaign` can be `launch2026`, `instagram_reel`, `github_profile` etc. `source` can be `github`, `instagram` or another simple word.

Use only public, non-sensitive input values. This is a **public repository**; workflow inputs and logs can be visible.

For ProgressXP:
- task: **utm**
- product: **progressxp**
- campaign: **github_profile**
- source: **github**

After the run, the link will be in the run's **Summary**, and a CSV is available under **Artifacts**.

If you want to generate a basic landing page without AI:
- task: **starter**
- product: **progressxp**
- campaign: **landing_demo**

After the run, click the artifact to download a ZIP; extract the inner landing-page ZIP, edit the content and deploy it manually.

The toolkit never purchases services, processes payments or changes the production websites.

## 3. Try Website Sentry

Go to https://github.com/Cizen-glitch/Cizen-glitch/actions/workflows/website-sentry.yml

Click **Run workflow → main → Run workflow**. After it finishes, open the run's **Summary** and read the HTTP status of ProgressXP, DLC, Elite and Property Suraksha.

A blocked bot request doesn't necessarily mean a site is down.

## 4. Try Profile Engine

Go to https://github.com/Cizen-glitch/Cizen-glitch/actions/workflows/profile-engine.yml

Click **Run workflow**. It reads public GitHub activity and updates `assets/stats.svg` and `assets/activity.svg` only when the data changes.

## 5. Issue Router

Go to https://github.com/Cizen-glitch/Cizen-glitch/issues and click **New issue**. Try a small genuine task such as "Bug: portfolio link is incorrect". The Issue Router will attempt to add a `bug` label. No automatic code fixing occurs.

## 6. CI Guardian, Accessibility Scout and PR Guard

These typically work without you clicking anything:
- CI Guardian checks changed code and portfolio source after commits and PRs.
- Accessibility Scout checks simple accessibility rules when the portfolio changes.
- PR Guard scans changed filenames in PRs for suspicious sensitive files.

Open the **Actions** tab and the relevant run to see green or red status and job logs.

## 7. Weekly Digest and Maintenance Scout

- Weekly Digest: https://github.com/Cizen-glitch/Cizen-glitch/actions/workflows/weekly-digest.yml
  Run manually or see its Friday result. It summarizes activity in this GitHub repository, not all of your website analytics.
- Maintenance Scout: https://github.com/Cizen-glitch/Cizen-glitch/actions/workflows/maintenance-scout.yml
  Run manually or let it label old issues for review. It will never close or delete them.

## 8. Dependabot

Open https://github.com/Cizen-glitch/Cizen-glitch/pulls

Dependency updates appear as PRs. Click a PR, inspect **Files changed** and CI checks, then choose to merge only after verifying it. Never blindly merge changes from bots.

## 9. Release Notes Assistant

The Release Notes Assistant records a basic digest in an Actions run when a GitHub release is published. It does not generate marketing copy or publish releases automatically.

## 10. What are the 12 AI specialists?

See https://github.com/Cizen-glitch/Cizen-glitch/tree/main/.github/agents

These are Markdown instruction files for compatible GitHub Copilot environments, **not twelve independent AI services**. They require Copilot or another compatible model runtime with available access and usage quota. If AI is down, the non-AI workflows keep working as long as GitHub Actions and internet access are available.

## 11. How to run the toolbox locally when AI is down

Download your repository as a ZIP from the green **Code → Download ZIP** button, then extract it. Install Python 3 on your computer if needed.

Open a terminal in the extracted repository directory. On Windows, run:

```powershell
py scripts/no_ai_toolkit.py --task utm --product progressxp --campaign local_demo --source github
py scripts/no_ai_toolkit.py --task starter --product progressxp --campaign local_demo
```

Results are saved to `toolkit_output/`. These two modes work **without internet**, once the files and Python are installed. The audit mode needs internet to contact public websites.

## 12. Free GitHub Pages website

Your separate portfolio is in `docs/`. To publish it once, open:
https://github.com/Cizen-glitch/Cizen-glitch/settings/pages

Choose **Deploy from a branch → main → /docs → Save**. Pages may take a little time to deploy. This is different from the profile README.

## Cost and safety

Standard GitHub-hosted runners in public repositories are currently free. We only use short standard Ubuntu jobs and free Python standard-library utilities. The artifact has a short 3-day retention period. No external AI API is connected or billed.

Do not turn on paid larger runners, paid AI overage, paid GitHub Marketplace apps, or paid plans just to run this repository.
