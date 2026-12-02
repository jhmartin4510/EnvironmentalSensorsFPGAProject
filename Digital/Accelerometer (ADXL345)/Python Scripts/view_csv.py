import os, sys, csv, argparse, statistics
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec


def load_csv(path):
    t, gx, gy, gz = [], [], [], []
    with open(path, "r", newline="", encoding="utf-8") as fp:
        rd = csv.DictReader(fp)
        for row in rd:
            t.append(float(row["elapsed_s"]))
            gx.append(float(row["gx"]))
            gy.append(float(row["gy"]))
            gz.append(float(row["gz"]))
    return t, gx, gy, gz


def draw_hist(ax, vals, title, col, show_y=False):
    n = len(vals)
    mu = statistics.mean(vals)
    sd = statistics.stdev(vals) if n > 1 else 0.0

    ax.hist(vals, bins="auto", color=col, alpha=0.75, edgecolor="black", linewidth=0.6)
    ax.axvline(mu, color="black", linestyle="--", linewidth=1.3)
    ax.margins(y=0.25)

    txt = "N=%d\nMean=%+.4fg\nStd=%.4fg\nMin=%+.4fg\nMax=%+.4fg" % (n, mu, sd, min(vals), max(vals))
    box = {"boxstyle": "round", "facecolor": "#ffffff", "alpha": 0.85}
    ax.text(0.03, 0.95, txt, transform=ax.transAxes,
      verticalalignment="top", fontsize=8.5, family="monospace", bbox=box)

    ax.set_title(title)
    ax.set_xlabel("Acceleration (g)")
    if show_y:
        ax.set_ylabel("Sample Count")
    ax.grid(True, linestyle="--", alpha=0.4)


def main():
    p = argparse.ArgumentParser(description="View saved adxl345 csv data")
    p.add_argument("csv_file", help="Path to saved adxl345 csv file")
    args = p.parse_args()

    if not os.path.exists(args.csv_file):
        print("File not found: %s" % args.csv_file)
        sys.exit(1)

    t, gx, gy, gz = load_csv(args.csv_file)
    n = len(t)
    if n == 0:
        print("No samples found in %s" % args.csv_file)
        sys.exit(1)

    fname = os.path.basename(args.csv_file)

    fig = plt.figure(figsize=(13, 8))
    fig.canvas.manager.set_window_title("ADXL345 Dashboard (%s)" % fname)
    gs = gridspec.GridSpec(2, 3, height_ratios=[1.2, 1.0], hspace=0.35, wspace=0.22)

    ax_ts = fig.add_subplot(gs[0, :])
    ax_ts.plot(t, gx, label="X-Axis (g)", color="#d95f02", lw=1.6)
    ax_ts.plot(t, gy, label="Y-Axis (g)", color="#1b9e77", lw=1.6)
    ax_ts.plot(t, gz, label="Z-Axis (g)", color="#7570b3", lw=1.6)
    ax_ts.set_title("Time Series - %s (%d samples, %.2fs)" % (fname, n, t[-1] - t[0]))
    ax_ts.set_xlabel("Elapsed Time (s)")
    ax_ts.set_ylabel("Acceleration (g)")
    ax_ts.grid(True, linestyle="--", alpha=0.5)
    ax_ts.legend(loc="upper right")

    ax_x = fig.add_subplot(gs[1, 0])
    ax_y = fig.add_subplot(gs[1, 1])
    ax_z = fig.add_subplot(gs[1, 2])

    draw_hist(ax_x, gx, "X-Axis Distribution", "#d95f02", True)
    draw_hist(ax_y, gy, "Y-Axis Distribution", "#1b9e77", False)
    draw_hist(ax_z, gz, "Z-Axis Distribution", "#7570b3", False)

    plt.subplots_adjust(left=0.07, right=0.97, top=0.93, bottom=0.08)
    plt.show()


if __name__ == "__main__":
    main()