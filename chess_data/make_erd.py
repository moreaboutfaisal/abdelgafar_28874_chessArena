import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

fig, ax = plt.subplots(figsize=(14, 8))
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis("off")

def box(x, y, w, h, title, lines):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6", linewidth=1.8, edgecolor="#1f4e78", facecolor="#f7fbff"))
    ax.add_patch(FancyBboxPatch((x, y + h - 5), w, 5, boxstyle="round,pad=0.6", linewidth=1.5, edgecolor="#1f4e78", facecolor="#1f4e78"))
    ax.text(x + w/2, y + h - 2.5, title, color="white", fontsize=10, fontweight="bold", ha="center", va="center")
    for i, line in enumerate(lines):
        ax.text(x + 1.2, y + h - 8.5 - i * 3.8, line, color="#111111", fontsize=8.5, ha="left", va="center")

box(4, 56, 26, 34, "TOURNAMENT", ["PK  tournament_id", "UQ  event_name"])
box(4, 10, 26, 34, "TIME_CONTROL", ["PK  time_control_id", "UQ  control_code"])
box(38, 42, 26, 48, "GAME", ["PK  game_id", "UQ  site_url", "FK  tournament_id", "FK  time_control_id", "    utc_date, utc_time", "    result, termination"])
box(71, 56, 25, 34, "PLAYER", ["PK  player_id", "UQ  username"])
box(71, 10, 25, 36, "GAME_PLAYER", ["PK,FK game_id", "PK    side (W/B)", "FK    player_id", "      elo_rating", "      rating_diff (opt)"])

ax.plot([30.6, 37.4], [73, 70], color="#1f4e78", lw=1.8)
ax.text(33.5, 74.5, "1..N", fontsize=8, fontweight="bold")
ax.plot([30.6, 37.4], [27, 56], color="#1f4e78", lw=1.8)
ax.text(32.5, 42, "1..N", fontsize=8, fontweight="bold")
ax.plot([64.6, 70.4], [62, 73], color="#1f4e78", lw=1.8)
ax.plot([64.6, 70.4], [52, 28], color="#1f4e78", lw=1.8)
ax.text(65.5, 38, "1..2", fontsize=8, fontweight="bold")
ax.plot([83.5, 83.5], [55.4, 46.6], color="#1f4e78", lw=1.8)
ax.text(84.5, 50.5, "1..N", fontsize=8, fontweight="bold")

ax.set_title("Logical ERD (3NF) - Chess Arena", fontsize=13, fontweight="bold", pad=12)
plt.tight_layout()
plt.savefig("docs/design/erd.png", dpi=200)
print("OK: docs/design/erd.png")
