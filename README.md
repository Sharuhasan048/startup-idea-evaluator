# Startup Idea Evaluator

An AI skill for founders deciding which assumptions to test before building. The agent asks about customers, pricing and distribution, compares business risks with local case notes, assesses six dimensions and proposes seven-day experiments and 90-day stop criteria. For a historical lookup it skips the founder interview.

## Install

Copy the inner [startup-idea-evaluator](startup-idea-evaluator/) folder into your agent's skills directory. Keep SKILL.md, scripts/ and data/ together. For a host that accepts ZIP uploads, zip the inner folder with startup-idea-evaluator/SKILL.md inside the archive.

Example installation paths for agents configured to discover skills there include

- Claude Code project skills at `.claude/skills/startup-idea-evaluator/`
- Copilot project skills at `.github/skills/startup-idea-evaluator/`
- Gemini project skills at `.gemini/skills/startup-idea-evaluator/`
- Shared personal skills at `~/.agents/skills/startup-idea-evaluator/`

Try asking the agent to evaluate a subscription service that rents warehouse robots to small manufacturers. Include any customer commitments, delivery costs and sales data you have.

## Search the case notes

From the repository root, use Python 3.10 or newer with no external dependencies.

~~~sh
python startup-idea-evaluator/scripts/search_graveyard.py "AI hardware wearable latency" --top 3
python startup-idea-evaluator/scripts/search_graveyard.py "bookkeeping labor" --sector saas
~~~

The command retrieves candidate cases. The agent handles interviews, risk ratings and decisions. Without Python, use [the index](startup-idea-evaluator/data/index.tsv) to select one or two sector files.

The matcher sums exact keyword overlaps in names (4), sectors and subcategories (3), failure tags (2.5), and history and lessons (1.5). It splits camel case tags and ignores common stop words. Try synonyms for sparse results. The optional sector filter matches part of a filename stem. No matches is a valid result. Invalid arguments or malformed selected data produce an error.

## Evidence and limitations

The six sector files contain 83 unsourced case notes. They include acquisitions, product setbacks and shutdowns. Dates describe case periods. The original Raised field includes assets, estimates and acquisition amounts alongside funding. Verify claims independently before citing them. The notes cannot establish causal effects or predict a startup's chance of success.

The skill gives one of four judgments based on founder evidence and unresolved risks.

- DO NOT BUILD AS-IS
- INSUFFICIENT EVIDENCE
- CONDITIONAL GO
- READY FOR LEAN TEST

See [SKILL.md](startup-idea-evaluator/SKILL.md) for the decision rules. Ratings are qualitative judgments. A lean test still requires customer evidence.

## License

Released under the [MIT License](LICENSE).
