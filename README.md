<p align="center">
  <img src="./assets/bug-oracle-banner.svg" alt="Bug Oracle: a clairvoyant CLI that predicts bugs with dramatic flair" width="100%">
</p>

<p align="center">
  <strong>Three omens. Four severities. One hopeful verdict. No actual code reading.</strong>
</p>

<p align="center">
  <a href="https://github.com/SaadEddine-ware/Bug-Oracle"><img alt="Repository" src="https://img.shields.io/badge/repo-Bug--Oracle-0d1117?style=for-the-badge&labelColor=161b22"></a>
  <a href="https://www.python.org/downloads/"><img alt="Python 3.9+" src="https://img.shields.io/badge/python-3.9%2B-b967ff?style=for-the-badge&labelColor=0d1117"></a>
  <a href="https://github.com/SaadEddine-ware/Bug-Oracle/blob/main/pyproject.toml"><img alt="Version 1.0.0" src="https://img.shields.io/badge/version-1.0.0-28c840?style=for-the-badge&labelColor=0d1117"></a>
  <a href="https://github.com/SaadEddine-ware/Bug-Oracle/blob/main/pyproject.toml"><img alt="License GPL-3.0-or-later" src="https://img.shields.io/badge/license-GPL--3.0--or--later-ff2e88?style=for-the-badge&labelColor=0d1117"></a>
  <a href="#what-it-does"><img alt="Entertainment only" src="https://img.shields.io/badge/mode-entertainment-ffb86c?style=for-the-badge&labelColor=0d1117"></a>
</p>

<p align="center">
  <a href="#what-it-does">What it does</a> •
  <a href="#why">Why</a> •
  <a href="#install">Install</a> •
  <a href="#usage">Usage</a> •
  <a href="#how-it-works">How it works</a> •
  <a href="#python-api">Python API</a> •
  <a href="#development">Development</a> •
  <a href="#license">License</a>
</p>

---

**Bug Oracle** is a clairvoyant CLI that predicts bugs with dramatic flair. It prints a theatrical reading made of three randomly drawn omens, random severities, and one hopeful closing line. It is a joke utility for terminal entertainment, not a linter, analyzer, or tester.

<p align="center">
  <img src="./assets/bug-oracle-demo.svg" alt="Terminal demo of a Bug Oracle reading" width="900">
</p>

<details>
<summary><strong>Text transcript</strong></summary>

```text
$ bug-oracle --target src/main.py

The Bug Oracle gazes into src/main.py...
Consulting the celestial debugger...
The spirits of deprecated APIs stir...

  [~] The first omen:
      A stray semicolon haunts the void...

  [!!] The second omen:
      I see an off-by-one error in your future...

  [!] The third omen:
      The alignment of your brackets is cursed...

The Oracle has spoken.

  Yet there is hope: The stars smile upon your test coverage...
```

</details>

## What it does

- **Gazes into a target** - displays the given file, module, or project name in the opening line.
- **Draws three omens** - samples three distinct bug omens from a pool of 15.
- **Assigns severity** - labels each omen as `minor`, `moderate`, `severe`, or `catastrophic`.
- **Types dramatically** - prints with a slow typewriter effect by default.
- **Ends with hope** - picks one of five good omens as the final verdict.
- **Supports quick mode** - prints instantly with `-q`.

## Why

- **Break the ice** - a harmless terminal trick for demos and standups.
- **Mood lighting** - add theatre to a debugging session.
- **Tiny Python package** - no services, config, or external dependencies.
- **Predictable structure** - same three-omen shape every run, different content.

> **Do not use Bug Oracle for code review.** It does not open, parse, lint, compile, or test the target. The `--target` value is only displayed in the reading.

## How it works

```mermaid
%%{init: {"theme": "base", "themeVariables": {"background": "#0d1117", "primaryColor": "#11171d", "primaryTextColor": "#e0e0e0", "primaryBorderColor": "#b967ff", "lineColor": "#8b949e", "secondaryColor": "#12121f", "tertiaryColor": "#0f171c"}}}%%
flowchart LR
    A["CLI args"] --> B["Reading(target)"]
    B --> C["Type intro lines"]
    C --> D["Omens.draw(3)"]
    D --> E["Random severity per omen"]
    E --> F["Type three omens"]
    F --> G["Omens.good_omen()"]
    G --> H["Final verdict"]
```

## Install

### Requirements

| Requirement | Details |
|---|---|
| Python | 3.9+ |
| Dependencies | None beyond the standard library |

From PyPI:

```bash
pip install bug-oracle
```

From source:

```bash
git clone https://github.com/SaadEddine-ware/Bug-Oracle.git
cd Bug-Oracle
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
bug-oracle --help
```

## Usage

```bash
# Gaze into your entire codebase
bug-oracle

# Focus on a specific file
bug-oracle -t main.py

# Use the long form
bug-oracle --target src/main.py

# Skip the typewriter effect
bug-oracle -q
```

### Options

| Option | Default | Meaning |
|---|---|---|
| `--target`, `-t` | `your codebase` | Label shown in the opening line |
| `--quick`, `-q` | off | Skip the typewriter effect |

## Omen data

| Pool | Count | Behavior |
|---|---:|---|
| Bug omens | 15 | Three distinct omens chosen with `random.sample` |
| Severities | 4 | One chosen independently for each omen |
| Good omens | 5 | One chosen for the final verdict |

Severity markers:

| Severity | Marker |
|---|---|
| `minor` | `~` |
| `moderate` | `!` |
| `severe` | `!!` |
| `catastrophic` | `!!!` |

## Python API

```python
from bug_oracle.omens import Omens
from bug_oracle.readings import Reading

omens = Omens.draw(3)
print(omens)

good = Omens.good_omen()
print(good)

Reading(target="src/main.py").cast()
```

## Behavior notes

- `Reading(target=None)` uses `your codebase` as the default label.
- The target is never read from disk.
- Omens are chosen without replacement; severities are random with replacement.
- Default mode sleeps between lines and writes characters one at a time.
- `--quick` replaces the typing method with a direct `print`.

## Troubleshooting

<details>
<summary><strong>The command is slow</strong></summary>

Use `bug-oracle -q`. The default typewriter effect intentionally sleeps between characters and sections.

</details>

<details>
<summary><strong>The reading mentions my file but says nothing specific about it</strong></summary>

Expected. `--target` is a display label only. Bug Oracle does not inspect source code.

</details>

## Development

```bash
git clone https://github.com/SaadEddine-ware/Bug-Oracle.git
cd Bug-Oracle
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m pytest -q
```

Layout:

```text
src/bug_oracle/
  __init__.py   Public API
  cli.py        Argument parsing and quick mode
  readings.py   Casting sequence and typewriter output
  omens.py      Omen pools and random draws
```

## License

GPL-3.0-or-later. See the license declaration in [pyproject.toml](pyproject.toml).
