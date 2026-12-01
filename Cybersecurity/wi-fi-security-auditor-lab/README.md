# Wi-Fi Security Auditor Lab

A Python mini-project for **authorized, offline review of wireless assessment artifacts**. It combines passive local interface inspection, PATH-based dependency checks, a read-only command reference, session notes, parsers for existing `airodump-ng` CSV / `wash` text / generic logs, and Markdown/JSON/HTML report writers. The CLI is an integration layer over those modules.

## Scope and safety

- `analyze` reads a log file supplied by the operator. It does not capture packets, change interface modes, connect to APs, run cracking tools, or transmit frames.
- `dependencies` only checks whether configured executable names exist in PATH; it does not run or install them.
- `reference` displays stored command text. Treat it as documentation, not as authorization to execute commands.
- Use only files and networks for which you have permission. Reports can contain MAC addresses, SSIDs, IPs, and notes; store and share them accordingly.

This is an educational helper, not a wireless scanner, intrusion detector, or production compliance auditor. The local command reference is curated data; source lectures/transcripts are not included to independently verify every citation.

## Requirements

- Python 3.10 or newer (standard library only for core functionality).
- Linux is needed for meaningful `/sys/class/net` and `iwconfig`/`ip` interface output. Offline parsing and report generation work on other platforms.
- Optional wireless utilities are checked only, never invoked by the program.

## Quick start

From this directory:

```sh
python cli.py help
python cli.py dependencies
python cli.py analyze examples/wash-sample.txt --report output/wash-analysis.json
python cli.py reference airodump
python -m unittest -v test_framework
```

The sample input is synthetic and contains no captured traffic. `analyze` without `--report` writes JSON to stdout. `--session` stores the analysis under a timestamped local session directory. Keep generated reports out of source control when they contain real assessment data.

## Commands

| Command | Behavior |
|---|---|
| `help` | Prints module map and safe-use scope. |
| `dependencies` | Reports PATH presence for the reference tool list; it does not execute those binaries. |
| `interfaces` | Reads available local interface metadata and attempts read-only `iwconfig` / `ip link show` queries. |
| `reference [query]` | Searches the bundled JSON reference records. |
| `analyze FILE [--report PATH] [--session]` | Parses an existing local log and optionally saves a JSON report/session artifact. |
| `config [--path PATH]` | Displays the local lab settings. |

## Architecture

`cli.py` composes `dependency_checker.py`, `interface_info.py`, `command_reference.py`, `result_analyzer.py`, `session_manager.py`, and `report_generator.py`. Parsers return structured data; the CLI chooses stdout or a file/session destination. No module starts an active wireless assessment.

## Tests and demo

`test_framework.py` uses Python's built-in `unittest` and temporary folders for generated files. Run it with the command above. The included sample WASH output and generated reports form the demonstration; no live Wi-Fi adapter is required for the offline workflow.

## Troubleshooting

- If the command reference is empty, check that `command_reference_db.json` is present beside `command_reference.py`.
- If a parser reports an empty result, check that the supplied file is the expected format; the WASH and airodump parsers handle specific output shapes.
- Empty interface data is expected off Linux or without wireless interfaces.
- A dependency marked missing means it was not found in PATH; this project does not install it.

## Current limitations

The command database contains potentially dual-use commands and its external source lectures are not bundled. Interface inspection is platform-limited. Parser results are syntactic and do not establish that an access point is vulnerable or that a captured artifact is complete. No active scan, RF operation, or exploit workflow is implemented.
