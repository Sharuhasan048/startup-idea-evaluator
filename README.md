# Startup Idea Evaluator

A portable, low-token AI skill for evaluating, stress-testing, and validating startup ideas against historical startup failure post-mortems.

## What This Skill Does

1. **Phase 1 (The Grill):** Interrogates the founder with 5 to 7 sharp diagnostic questions tailored to the target sector before offering validation or solutions.
2. **Phase 2 (Graveyard Matching):** Retrieves similar historical startup failures and lessons using a zero-dependency local Python script or targeted sector dataset lookup.
3. **Phase 3 (Stress-Test Validation):** Scores 6 empirical failure vectors from 1 to 10 and delivers an explicit verdict (`DO NOT BUILD AS-IS`, `CONDITIONAL GO`, or `VALIDATED FOR LEAN TEST`).
4. **Phase 4 (Actionable Blueprint):** Provides concrete model/ICP fixes, a 7-day low-cost validation plan with numeric pass/fail thresholds, and 90-day early-warning kill metrics.

## Repository Structure

```text
startup-idea-evaluator/
├── LICENSE
├── README.md
└── startup-idea-evaluator/
    ├── SKILL.md
    ├── scripts/
    │   └── search_graveyard.py
    └── data/
        ├── index.tsv
        ├── saas_b2b.tsv
        ├── fintech_crypto.tsv
        ├── consumer_social.tsv
        ├── ecommerce_marketplace.tsv
        ├── hardware_robotics_mobility.tsv
        └── healthtech_edtech_ai.tsv
```

## Installation Across Agents & Editors

### Claude (Web, Desktop, and Mobile)
1. Download `startup-idea-evaluator.zip` from the repository or releases.
2. Ensure code execution / file creation capabilities are enabled in Claude settings.
3. Upload `startup-idea-evaluator.zip` under **Customize > Skills** (or **Settings > Skills**).

### Claude Code & CLI Agents
Copy or link `startup-idea-evaluator/` into your skills directory:

- Personal: `~/.claude/skills/startup-idea-evaluator`
- Project: `.claude/skills/startup-idea-evaluator`

### VS Code (Copilot Agent Skills) & Universal Agent Skills
Place `startup-idea-evaluator/` in:

- VS Code project skills: `.github/skills/startup-idea-evaluator`
- Personal agent skills: `~/.copilot/skills/startup-idea-evaluator` or `~/.agents/skills/startup-idea-evaluator`

### Gemini CLI & Workspace Agents
Place `startup-idea-evaluator/` in:

- User skills: `~/.gemini/skills/startup-idea-evaluator` or `~/.agents/skills/startup-idea-evaluator`
- Project/workspace skills: `.gemini/skills/startup-idea-evaluator` or `.agents/skills/startup-idea-evaluator`

## License

Released under the [MIT License](LICENSE).
