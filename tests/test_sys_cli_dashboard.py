import json

from sys_cli_dashboard import Dashboard, progress_bar, render_table, sparkline
from sys_cli_dashboard.cli import main


def test_sparkline_and_progress():
    line = sparkline([0, 5, 10])
    assert len(line) == 3
    bar = progress_bar(0.5, width=10)
    assert bar.endswith("50%")
    assert "█" in bar and "░" in bar
    assert progress_bar(2.0).endswith("100%")


def test_table_and_dashboard_render():
    table = render_table(["name", "state"], [["alpha", "done"]])
    assert "name" in table and "alpha" in table
    dash = Dashboard("Demo")
    dash.set_progress("build", 0.75)
    dash.push_series("cpu", 1)
    dash.push_series("cpu", 2)
    dash.push_series("cpu", 3)
    rendered = dash.render()
    assert "Demo" in rendered and "75%" in rendered


def test_cli(capsys):
    assert main(["--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert "Build Status" in payload["rendered"]
