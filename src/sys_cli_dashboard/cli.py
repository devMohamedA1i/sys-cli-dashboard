"""CLI for sys-cli-dashboard."""

from __future__ import annotations

import argparse
import json

from . import __version__
from .core import Dashboard


def build_parser():
    p = argparse.ArgumentParser(prog="sys-cli-dashboard", description="Dashboard demo.")
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    dash = Dashboard("Build Status")
    dash.set_progress("tests", 0.8)
    dash.set_progress("docs", 0.25)
    for value in [1, 3, 2, 5, 4, 8]:
        dash.push_series("load", value)
    dash.set_table("jobs", ["name", "state"], [["alpha", "done"], ["beta", "running"]])
    payload = {"rendered": dash.render()}
    print(json.dumps(payload, indent=2) if args.json else payload["rendered"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
