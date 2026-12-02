# adventofcode

Personal Advent of Code solutions (Python 3.13), one folder per year (`adventofcodeYYYY/`).

## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync --group test --group fancy   # deps + pytest/ruff + streamlit (optional)
source .venv/bin/activate
```

### Get your AoC session token

1. Log in on [adventofcode.com](https://adventofcode.com).
2. Open the browser dev tools (`F12` or `Cmd+Option+I`).
3. Chrome/Edge: **Application** tab → **Cookies** → `https://adventofcode.com`.
   Firefox: **Storage** tab → **Cookies**. Safari: **Storage** tab → **Cookies**.
4. Copy the value of the `session` cookie (a long hex string).

Put it in `.env` (git-ignored) and load it **before each session** (it is not loaded automatically):

```bash
echo 'export AOC_SESSION_TOKEN=<your token>' > .env
source .env
```

The token expires after about a month; if input download fails (empty input file), grab a fresh one.
Never commit it or share it.

## Usage

Run everything from the repo root:

```bash
python handler.py --year 2025 --day 5 --part 1 --input TEST
python handler.py --year 2025 --day 5 --part 2 --input REAL --submit
```

| Flag       | Description                              | Default       |
|------------|------------------------------------------|---------------|
| `--year`   | Puzzle year                              | current year  |
| `--day`    | Puzzle day (1-25)                        | current day   |
| `--part`   | 1 or 2                                   | 1             |
| `--input`  | `TEST` or `REAL`                         | `TEST`        |
| `--submit` | Prompt for an answer and submit it to AoC| off           |

If `adventofcodeYYYY/scripts/dayN.py` doesn't exist yet, `handler.py` creates it from `commons/template_script.py`
and downloads the input into `adventofcodeYYYY/inputs/` (needs `AOC_SESSION_TOKEN`). Then it opens the script in VS Code.

## Layout

```
adventofcodeYYYY/
  inputs/    input_dayN.txt, test_dayN.txt
  scripts/   dayN.py
commons/     AoC client, Grid, Graph helpers, script template
tests/       pytest tests
```

## Tests & lint

```bash
pytest
ruff check .
```
