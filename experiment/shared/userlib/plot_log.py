from __future__ import annotations

import os
from pathlib import Path
from threading import RLock

_mpl_config_dir = Path(os.getenv("TMPDIR", "/tmp")) / "mccoder_matplotlib"
_mpl_config_dir.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", str(_mpl_config_dir))
# Evaluation plotting runs inside task worker threads and only writes PNG
# files. Force a non-GUI backend before importing pyplot so macOS never tries
# to create an AppKit NSWindow outside the main thread.
os.environ["MPLBACKEND"] = "Agg"

import matplotlib
matplotlib.use("Agg", force=True)
import matplotlib.pyplot as plt
import pandas as pd


plt.rcParams["lines.antialiased"] = True
_PLOT_LOCK = RLock()


def _read_log_table(log_file_path):
    """Read a remote WMX3 CSV artifact or a CorrectAnswerSet-style WMX log."""
    path = Path(log_file_path)
    if not path.exists():
        print(f"File not found: {log_file_path}")
        return None

    try:
        if path.suffix.lower() == ".csv":
            data = pd.read_csv(path)
        else:
            data = pd.read_csv(path, sep=r"\s+", engine="python")
    except Exception as exc:
        print(f"Error reading file {log_file_path}: {exc}")
        return None

    if data.empty:
        print(f"File is empty: {log_file_path}")
        return None

    return data


def _x_axis(data):
    """Return x values and label for remote timestamp CSV."""
    if "timestamp" in data.columns:
        timestamps = pd.to_datetime(data["timestamp"], errors="coerce", utc=True)
        if timestamps.notnull().any():
            seconds = (timestamps - timestamps.iloc[0]).dt.total_seconds()
            return seconds, "time (s)"

    for column in ("CYCLE", "cycle"):
        if column in data.columns:
            values = pd.to_numeric(data[column], errors="coerce")
            if values.notnull().any():
                return values, column

    return pd.Series(range(len(data))), "sample"


def _numeric_columns(data, exclude=None):
    exclude = set(exclude or [])
    numeric = []
    for column in data.columns:
        if column in exclude:
            continue
        values = pd.to_numeric(data[column], errors="coerce")
        if values.notnull().any():
            numeric.append(column)
    return numeric


def _trajectory_columns(data):
    preferred = [
        "actual_pos",
        "pos_cmd",
        "actual_velocity",
        "command_pos",
        "feedback_pos",
        "command_velocity",
        "feedback_velocity",
        "x",
        "y",
        "z",
    ]
    available = [column for column in preferred if column in data.columns]
    if len(available) >= 2:
        return available

    excluded_status = {
        "timestamp",
        "CYCLE",
        "cycle",
        "axis",
        "servo_on",
        "motion_complete",
        "amp_alarm",
        "following_error_alarm",
        "emergency_stop",
    }
    return _numeric_columns(data, exclude=excluded_status)


def read_and_plot(log_file_path):
    """Plot all numeric columns against timestamp or sample index."""
    data = _read_log_table(log_file_path)
    if data is None:
        return

    x_values, x_label = _x_axis(data)
    x_columns = {"timestamp", "CYCLE", "cycle"}
    numeric_columns = _numeric_columns(data, exclude=x_columns)
    if not numeric_columns:
        return

    plt.figure(figsize=(7, 5))
    for column in numeric_columns:
        y_values = pd.to_numeric(data[column], errors="coerce")
        if y_values.isnull().all():
            continue

        line, = plt.plot(x_values, y_values, linestyle="-", label=column, linewidth=2)
        first_valid = y_values.first_valid_index()
        last_valid = y_values.last_valid_index()
        if first_valid is not None:
            plt.text(x_values.iloc[first_valid], y_values.iloc[first_valid], f"{y_values.iloc[first_valid]:g}", ha="right", fontsize=9, color=line.get_color())
        if last_valid is not None:
            plt.text(x_values.iloc[last_valid], y_values.iloc[last_valid], f"{y_values.iloc[last_valid]:g}", ha="left", fontsize=9, color=line.get_color())

    plt.title("Log Plot", fontsize=16)
    plt.xlabel(x_label, fontsize=14)
    plt.ylabel("Values", fontsize=14)
    plt.legend()
    plt.grid(True)

    plot_path = _plot_stem(log_file_path) + "_plot.png"
    plt.savefig(plot_path, dpi=300, bbox_inches="tight", pad_inches=0.1)
    plt.close()


def plot_2nd_and_3rd_columns(log_file_path):
    """Plot a 2D trajectory using the first two non-time numeric columns."""
    data = _read_log_table(log_file_path)
    if data is None:
        return

    numeric_columns = _trajectory_columns(data)
    if len(numeric_columns) < 2:
        return

    x_column, y_column = numeric_columns[0], numeric_columns[1]
    x_values = pd.to_numeric(data[x_column], errors="coerce")
    y_values = pd.to_numeric(data[y_column], errors="coerce")
    valid = x_values.notnull() & y_values.notnull()
    if not valid.any():
        return

    x_values = x_values[valid]
    y_values = y_values[valid]

    plt.figure(figsize=(6, 6))
    plt.plot(x_values, y_values, linestyle="-", label=f"{x_column} vs {y_column}", linewidth=2, color="red")

    start_x = x_values.iloc[0]
    start_y = y_values.iloc[0]
    end_x = x_values.iloc[-1]
    end_y = y_values.iloc[-1]
    plt.text(start_x, start_y, f"({start_x:g}, {start_y:g})", ha="right", fontsize=10, color="red")
    plt.text(end_x, end_y, f"({end_x:g}, {end_y:g})", ha="left", fontsize=10, color="red")

    plt.title(f"Log Plot - {x_column} vs {y_column}", fontsize=16)
    plt.xlabel(x_column, fontsize=14)
    plt.ylabel(y_column, fontsize=14)
    plt.legend()
    plt.grid(True)
    plt.axis("equal")

    plot_path = _plot_stem(log_file_path) + "_2d_plot.png"
    plt.savefig(plot_path, dpi=300, bbox_inches="tight", pad_inches=0.1)
    plt.close()


def plot_3d(log_file_path):
    """Plot a 3D trajectory using the first three non-time numeric columns."""
    data = _read_log_table(log_file_path)
    if data is None:
        return

    numeric_columns = _trajectory_columns(data)
    if len(numeric_columns) < 3:
        return

    x_column, y_column, z_column = numeric_columns[:3]
    x_values = pd.to_numeric(data[x_column], errors="coerce")
    y_values = pd.to_numeric(data[y_column], errors="coerce")
    z_values = pd.to_numeric(data[z_column], errors="coerce")
    valid = x_values.notnull() & y_values.notnull() & z_values.notnull()
    if not valid.any():
        return

    x_values = x_values[valid]
    y_values = y_values[valid]
    z_values = z_values[valid]

    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(111, projection="3d")
    ax.plot(x_values, y_values, z_values, linestyle="-", label=f"{x_column} vs {y_column} vs {z_column}", linewidth=2)

    ax.text(x_values.iloc[0], y_values.iloc[0], z_values.iloc[0], f"({x_values.iloc[0]:g}, {y_values.iloc[0]:g}, {z_values.iloc[0]:g})", color="red", fontsize=10)
    ax.text(x_values.iloc[-1], y_values.iloc[-1], z_values.iloc[-1], f"({x_values.iloc[-1]:g}, {y_values.iloc[-1]:g}, {z_values.iloc[-1]:g})", color="red", fontsize=10)

    ax.set_title(f"Log Plot - {x_column} vs {y_column} vs {z_column}", fontsize=16)
    ax.set_xlabel(x_column, fontsize=14)
    ax.set_ylabel(y_column, fontsize=14)
    ax.set_zlabel(z_column, fontsize=14)
    ax.legend()
    ax.set_box_aspect([1, 1, 1])

    plot_path = _plot_stem(log_file_path) + "_3d_plot.png"
    plt.savefig(plot_path, dpi=300, bbox_inches="tight", pad_inches=0.1)
    plt.close()


def plot_log(log_file_path):
    # pyplot owns process-global state and is not thread-safe. Serializing only
    # local plotting keeps concurrent task workers safe without holding WMX3.
    with _PLOT_LOCK:
        read_and_plot(log_file_path)
        plot_2nd_and_3rd_columns(log_file_path)
        plot_3d(log_file_path)


def _plot_stem(log_file_path):
    path = Path(log_file_path)
    if path.name == "wmx_log.txt":
        return str(path.with_name("log"))
    return os.path.splitext(log_file_path)[0]
