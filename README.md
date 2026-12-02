# spoken-client-report

Builds an audit or monthly deck that is read aloud on a call, with five tests every finding must pass and a text check.

A Claude Code skill. It is part of [cosmisk-skills](https://github.com/vishant-art/cosmisk-skills), a set of skills for running Meta ads for D2C brands. The lessons come from Smashed, our performance marketing agency. Published by [Cosmisk](https://cosmisk.com).

## Install

```bash
git clone https://github.com/vishant-art/spoken-client-report ~/.claude/skills/spoken-client-report
```

Start a new Claude Code session and the skill loads. To use it in one project only, clone it into that project's `.claude/skills/` folder.

## Needs

- Python 3 (standard library only) for the slide-text checker.
- Your numbers from the ad account and the store for named date ranges, and the client's break-even if they shared it.

## First run

```bash
cd ~/.claude/skills/spoken-client-report
python3 scripts/deck_text_check.py examples/sample_slides.txt
```

You should see 6 flags on the badly written example slide: a short month range, "vs", a breakdown that adds to 97%, "ROAS", a profit claim and a decimal in a sentence. The well-written slide below it has none. Then in Claude Code, say: "Turn this analysis into a deck I will read aloud to the client on a call."

## Inside

- `SKILL.md`: the method and the rules, with the reason for each.
- `scripts/`: helper scripts. Run any of them with `--help` first.

- `examples/`: sample data to try the scripts on.

## Use with care

Read the rules in SKILL.md and check what Claude produces before you use it. Example numbers are labelled as examples. Nothing here promises a result.

## Licence

MIT. See [LICENSE](LICENSE).
