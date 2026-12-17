"""ANSI terminal live-updating dashboard: progress bars, sparklines, tables."""

from __future__ import annotations

_BLOCKS = " ▁▂▃▄▅▆▇█"


def sparkline(values):
    vals = [float(v) for v in values or []]
    if not vals:
        return ""
    low, high = min(vals), max(vals)
    if high == low:
        return _BLOCKS[4] * len(vals)
    out = []
    for value in vals:
        scaled = (value - low) / (high - low)
        out.append(_BLOCKS[min(len(_BLOCKS) - 1, int(scaled * (len(_BLOCKS) - 1)))])
    return "".join(out)


def progress_bar(fraction, width=30, label=""):
    fraction = max(0.0, min(1.0, float(fraction)))
    filled = int(round(fraction * width))
    bar = "█" * filled + "░" * (width - filled)
    pct = round(fraction * 100)
    return f"{label}{bar} {pct}%" if label else f"{bar} {pct}%"


def render_table(headers, rows):
    headers = [str(h) for h in headers or []]
    rows = [[str(c) for c in row] for row in rows or []]
    widths = []
    for i, header in enumerate(headers):
        width = len(header)
        for row in rows:
            if i < len(row):
                width = max(width, len(row[i]))
        widths.append(width)
    lines = []
    lines.append(" | ".join(h.ljust(w) for h, w in zip(headers, widths, strict=True)))
    lines.append("-+-".join("-" * w for w in widths))
    for row in rows:
        cells = [(row[i] if i < len(row) else "").ljust(w) for i, w in enumerate(widths)]
        lines.append(" | ".join(cells))
    return "\n".join(lines)


class Dashboard:
    def __init__(self, title="Status"):
        self.title = str(title)
        self._bars = {}
        self._series = {}
        self._tables = {}

    def set_progress(self, name, fraction):
        self._bars[str(name)] = float(fraction)

    def push_series(self, name, value):
        self._series.setdefault(str(name), []).append(float(value))

    def set_table(self, name, headers, rows):
        self._tables[str(name)] = (headers, rows)

    def render(self, width=60):
        lines = [f"== {self.title} =="]
        for name in sorted(self._bars):
            lines.append(progress_bar(self._bars[name], width=30, label=f"{name}: "))
        for name in sorted(self._series):
            lines.append(f"{name}: {sparkline(self._series[name])}")
        for name in sorted(self._tables):
            headers, rows = self._tables[name]
            lines.append(f"[{name}]")
            lines.append(render_table(headers, rows))
        out = "\n".join(lines)
        return out[: width * 100] if width else out

    def render_frame(self):
        return "\x1b[H\x1b[2J" + self.render()
