# CIZEN architecture

- README.md: public GitHub profile.
- assets/: custom SVG header, status and verified activity visuals.
- docs/: dependency-free HTML/CSS/JS portfolio ready for free GitHub Pages hosting.
- scripts/: Python standard-library maintenance, checks and automated rendering.
- .github/workflows/: scheduled and event-triggered repository bots.
- .github/agents/: 12 custom agent role instructions, not continuously running paid AI processes.

Public GitHub data flows into the Profile Engine and then into SVG assets. GitHub issues are classified by the rule-based Issue Router. PRs receive read-only diagnostics and CI checks. No workflow modifies the linked commercial websites.

See AUTOMATION.md for permissions, limits and costs.
