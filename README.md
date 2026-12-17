# sys-cli-dashboard

ANSI terminal live-updating status dashboard with progress bars, Unicode sparklines, and aligned tables. Written in Python for systems utilities, schedulers, and process management, it runs locally and its test suite is fully testable offline.

## Problem

Terminal status needs at-a-glance density: fractions, trends, rows. This renderer composes clamped progress bars, min/max-scaled sparklines, and padded tables into one frame.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Render the demo frame:

```bash
sys-cli-dashboard --json
```

3. Python API:

```bash
python3 -c "from sys_cli_dashboard import Dashboard; d=Dashboard(); d.set_progress('build', 0.5); print(d.render())"
```

## Architecture

Bars clamp fractions to [0,1] with block chars; sparklines scale each series to its own min/max across 9 block levels (flat series use mid blocks). `render_frame` prepends ANSI clear-home for live redraws.

## Usage

```python
from sys_cli_dashboard import Dashboard

dash = Dashboard("Build")
dash.set_progress("tests", 0.8)
dash.push_series("load", 42)
print(dash.render())
```

CLI flags: `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
