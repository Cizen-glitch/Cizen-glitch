# CIZEN / free automation system

All workflows use standard GitHub-hosted Ubuntu runners in a **public repository**, with short execution limits and explicit token permissions. No paid model endpoint, subscription, or extra GitHub Marketplace app is needed.

| Workflow | Runs when | Can change |
| --- | --- | --- |
| CI Guardian | Commit / PR / manual | Nothing |
| Profile Engine | Mondays / script change / manual | Public SVG stats and verified contribution visualization |
| Issue Router | New/edited issue | Category labels |
| Maintenance Scout | Mondays / manual | Stale issue review label |
| Website Sentry | Wednesdays / manual | Nothing (Actions summary) |
| PR Guard | PR opened/updated | Nothing (Actions summary or failure) |
| Release Notes Assistant | Release / manual | Nothing (Actions summary) |
| Dependabot | Weekly | Opens action-update PRs for review |

## Safety

- No workflow automatically approves, merges, deploys, or changes production websites.
- Issue routing is keyword-based, not AI; it cannot understand arbitrary code.
- CI and PR guard are helpful checks, not comprehensive security certification.
- Website Sentry makes read-only checks of public links; it does not open issues or make server changes.
- Profile Engine uses public GitHub API data; it never invents commits or contribution activity. If GraphQL fails, it retains previous visual data.
- All bot changes remain subject to GitHub's normal permissions and policies.
- Bots cannot monitor or repair unrelated commercial repositories unless separately installed there.
- Scheduled workflows may be delayed or disabled by GitHub in inactive repositories.
- Only the built-in ephemeral GitHub Actions token is used. Never add payment details to any AI/Marketplace service for this setup.

## AI agents

Agent role definitions reside in .github/agents/. They are not continuously running workers. You can invoke them with compatible GitHub Copilot clients if free allowance is available. Free Copilot agent usage is limited; overages and paid upgrades are not authorized.

## Free website hosting

The website source is located under docs/. GitHub Pages must be enabled manually in Settings > Pages > Deploy from a branch > main > /docs. The connector cannot activate that repository setting.

## Disable automation

Actions > select a workflow > Disable workflow. Turn off Dependabot separately if desired.

## No-AI Emergency Toolkit

See [BOT-GUIDE.md](./BOT-GUIDE.md) for step-by-step instructions. This manual workflow builds UTMs, checks approved public project URLs or generates a downloadable static landing-page starter. It uses free Python and standard runners. It does not automate external client websites, purchase services, or require an AI model.
