# Guide for agents

- `skills/humanizer-polyglot/SKILL.md` holds what is true in every language. `references/<lang>.md` holds the rest. Don't put language-specific wording in the core.
- **Word limits:** 1,900 for `SKILL.md`, 1,500 for each guide. The validator enforces them. A new line should earn its place.
- **New word or phrase:** measure it against human text first (`research/cand.py`). If people use it as often, list it under "Leave alone". Quote figures as AI, then human.
- **New language:** native examples, a "Leave alone" section, a "Final check", and a native reader. Add it to the table in `SKILL.md` and `README.md`.
- **Examples:** an "after" must not add or drop a fact, or change the form of address.
- Patterns keep the upstream numbers, so upstream changes are easy to compare. Port them by hand.
- Keep one version number in `SKILL.md`, `CHANGELOG.md` and the plugin manifests.
- Before publishing, run `python3 scripts/validate-package.py` and `python3 -m unittest discover tests`, then try [tests/edits.md](tests/edits.md) in a fresh session.
