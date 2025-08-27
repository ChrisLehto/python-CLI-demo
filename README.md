# Mini CLI (Python argparse)

A simple, single-file Python CLI that demonstrates **subcommands** and **function dispatch** using the standard library’s `argparse`.

- **Subcommands:** `greet`, `add`, `repeat`
- **No dependencies:** pure stdlib
- **Python:** 3.8+

---

## Quickstart

```bash
# Run directly after cloning
python mini_cli.py --help

# greet
python mini_cli.py greet
python mini_cli.py greet -n Chris
python mini_cli.py greet -m "Welcome" -n Alice -e

# add
python mini_cli.py add 2 3
python mini_cli.py add 2 3 -v

# repeat
python mini_cli.py repeat "Echo..." -t 5
