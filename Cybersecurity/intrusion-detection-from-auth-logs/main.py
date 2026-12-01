"""One-shot offline analysis command."""
import argparse
import json
from pathlib import Path
from api.detection.detection_engine import DetectionEngine
from api.parser.log_parser import LogParser


def main(argv=None):
    parser = argparse.ArgumentParser(description="Analyze an authorized, local authentication log")
    parser.add_argument("--log", type=Path, default=Path(__file__).parent / "logs" / "auth.log")
    parser.add_argument("--output", type=Path, default=Path(__file__).parent / "reports" / "alerts.json")
    parser.add_argument("--threshold", type=int, default=3, help="failed records per source IP for aggregate alert")
    args = parser.parse_args(argv)
    try:
        entries = LogParser(args.log).parse()
        alerts = DetectionEngine(entries, args.threshold).detect()
    except (FileNotFoundError, ValueError) as exc:
        parser.error(str(exc))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"entries": entries, "alerts": alerts}, indent=2), encoding="utf-8")
    print(f"Analyzed {len(entries)} entries; found {len(alerts)} rule matches. Report: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
