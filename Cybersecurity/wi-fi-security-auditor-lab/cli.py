"""Offline-first CLI for the authorized Wi-Fi lab toolkit; never runs attack tools."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from command_reference import CommandReferenceDB
from dependency_checker import check_all_dependencies
from help_system import get_framework_help
from interface_info import get_detailed_interface_info
from lab_config import LabConfigManager
from report_generator import generate_html_report, generate_json_report, generate_markdown_report
from result_analyzer import analyze_generic_log
from session_manager import SessionManager


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Offline, defensive Wi-Fi assessment helper")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("help", help="show scope and safety details")
    sub.add_parser("dependencies", help="check whether reference binaries are present; do not run them")
    sub.add_parser("interfaces", help="passively inspect local interface metadata")
    refs = sub.add_parser("reference", help="search the local command reference (display only)")
    refs.add_argument("query", nargs="?", default="", help="search term")
    analyze = sub.add_parser("analyze", help="parse an existing local log file; no capture is started")
    analyze.add_argument("log_file", type=Path)
    analyze.add_argument("--report", type=Path, help="write JSON analysis to this path")
    analyze.add_argument("--session", action="store_true", help="save the report in a new local session")
    config = sub.add_parser("config", help="show the local lab configuration")
    config.add_argument("--path", type=Path, help="optional alternate configuration file")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "help":
        print(get_framework_help())
        print("\nSafety: only inspect networks you own or are authorized to assess. This CLI parses files and never launches wireless tools.")
        return 0
    if args.command == "dependencies":
        print(json.dumps(check_all_dependencies(), indent=2))
        return 0
    if args.command == "interfaces":
        print(json.dumps(get_detailed_interface_info(), indent=2))
        return 0
    if args.command == "reference":
        db = CommandReferenceDB()
        matches = db.search_commands(args.query) if args.query else db.get_all_commands()
        print(json.dumps(matches, indent=2))
        return 0 if matches else 1
    if args.command == "config":
        manager = LabConfigManager(str(args.path) if args.path else None) if args.path else LabConfigManager()
        print(json.dumps(manager.config, indent=2))
        return 0
    if args.command == "analyze":
        result = analyze_generic_log(str(args.log_file))
        if result.get("error"):
            print(json.dumps(result, indent=2))
            return 2
        output = args.report
        if args.session:
            session = SessionManager()
            session_id = session.create_session("wifi-log-review")
            saved = session.save_raw_output(args.log_file.name + ".analysis.json", json.dumps(result, indent=2))
            output = Path(saved)
            result["session_id"] = session_id
        if output:
            output.parent.mkdir(parents=True, exist_ok=True)
            generate_json_report({"analysis_results": result}, str(output))
            print(f"Wrote offline analysis: {output}")
        else:
            print(json.dumps(result, indent=2))
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

