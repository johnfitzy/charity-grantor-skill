# charity-grantor-skill

Takes the charity search script from [charity-finder](https://github.com/johnfitzy/charity-finder) and flips the pattern: instead of a standalone script you run, it becomes a **Claude skill** — invokable directly from Claude CLI or Claude Coworker without any manual scripting.

## What it does

Given a CSV of NZ charity names, evaluates which are likely to make philanthropic grants to a target organisation (default: Outward Bound NZ) by querying the NZ Charities Register API and reasoning over each charity's activities, sectors, and beneficiaries.

## Install

```bash
ln -s /path/to/charity-grantor-skill ~/.claude/skills/charity-grantor-skill
```

Restart Claude CLI. The skill `charity-grantor-finder` will be available in any session.

**Dependency:** `pip install httpx`

## Example input

`prospects.csv` contains a minimal single-column input — just charity names:

```
Name
The Gore High School Foundation
Lions Club of Alexandra Charitable Trust
P H Vickery Charitable Trust
The Otago Youth Adventure Trust/Rotary Club Of Milton Tramping Club Incorporated
```

Any CSV with a `Name` column (case-insensitive) works as input. The skill looks up each charity on the NZ Charities Register and evaluates grant-making alignment.

## Example output

| Charity | Likely Donor | Confidence | Notes |
|---|---|---|---|
| The Gore High School Foundation | uncertain | medium | Makes grants to youth/education, explicitly mentions outdoor education; very small (~$42K income) |
| Lions Club of Alexandra Charitable Trust | yes | medium | Explicit leadership & vocational skills focus for youth; active grant-maker |
| P H Vickery Charitable Trust | no | high | Wealthy (~$16M assets) but strictly restricted to aged persons in Southland — incompatible |
| Otago Youth Adventure Trust / Rotary Club of Milton Tramping Club | yes | high | Youth outdoor adventure, sport/recreation, makes grants to organisations — direct mission overlap |
