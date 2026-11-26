import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

plt.rcParams['font.size'] = 10
fig, ax = plt.subplots(figsize=(7.0, 4.4), dpi=220)
ax.set_facecolor('#f8fafc')
fig.patch.set_facecolor('#ffffff')

# Node coordinates
pos = {
    "Old_Town_Epicenter": (1.2, 2.2),
    "Market_Square": (3.2, 2.8),
    "Rescue_HQ": (5.2, 2.8),
    "Central_Hospital": (5.2, 1.0),
    "River_Bridge_Zone": (2.2, 0.8),
    "North_Shelter": (3.2, 4.3),
    "Hilltop_Village": (6.6, 4.3),
}

labels = {
    "Old_Town_Epicenter": "Old Town\n(Epicenter)\nSev: 9/10",
    "Market_Square": "Market\nSquare\nSev: 8/10",
    "Rescue_HQ": "Rescue\nHQ\nHub",
    "Central_Hospital": "Central\nHospital\nCap: 250",
    "River_Bridge_Zone": "River Bridge\nZone\nSev: 7/10",
    "North_Shelter": "North\nShelter\nCap: 500",
    "Hilltop_Village": "Hilltop\nVillage\nSev: 9/10",
}

node_colors = {
    "Old_Town_Epicenter": "#dc2626",  # Red - Epicenter
    "Market_Square": "#ea580c",       # Orange - Damaged
    "River_Bridge_Zone": "#ea580c",   # Orange - Damaged
    "Hilltop_Village": "#991b1b",     # Dark Red - Isolated Critical
    "Rescue_HQ": "#2563eb",           # Blue - Rescue Hub
    "Central_Hospital": "#059669",    # Green - Hospital
    "North_Shelter": "#059669",       # Green - Shelter
}

# Edges: (u, v, status)
edges = [
    ("Old_Town_Epicenter", "Market_Square", "bfs"),
    ("Market_Square", "North_Shelter", "bfs"),
    ("Market_Square", "Rescue_HQ", "open"),
    ("Rescue_HQ", "Central_Hospital", "open"),
    ("River_Bridge_Zone", "Central_Hospital", "open"),
    ("Old_Town_Epicenter", "River_Bridge_Zone", "blocked"),
    ("Hilltop_Village", "North_Shelter", "blocked"),
]

for u, v, status in edges:
    x1, y1 = pos[u]
    x2, y2 = pos[v]
    if status == "bfs":
        ax.plot([x1, x2], [y1, y2], color="#16a34a", linewidth=3.4, zorder=1)
    elif status == "open":
        ax.plot([x1, x2], [y1, y2], color="#64748b", linewidth=2.0, zorder=1)
    elif status == "blocked":
        ax.plot([x1, x2], [y1, y2], color="#dc2626", linewidth=2.0, linestyle="--", zorder=1)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mx, my, "X", color="#dc2626", fontsize=12, fontweight="bold",
                ha="center", va="center",
                bbox=dict(boxstyle="circle,pad=0.15", facecolor="#fee2e2", edgecolor="#dc2626", lw=1))

# Draw nodes
for name, (x, y) in pos.items():
    circle = mpatches.FancyBboxPatch(
        (x - 0.62, y - 0.42), 1.24, 0.84,
        boxstyle="round,pad=0.08,rounding_size=0.18",
        facecolor=node_colors[name], edgecolor="#ffffff", linewidth=2.0, zorder=3
    )
    ax.add_patch(circle)
    ax.text(x, y, labels[name], color="#ffffff", fontsize=8.2, fontweight="bold",
            ha="center", va="center", zorder=4)

# Legend
legend_handles = [
    mpatches.Patch(color="#dc2626", label="Damaged / Epicenter"),
    mpatches.Patch(color="#059669", label="Hospital / Safe Shelter"),
    mpatches.Patch(color="#2563eb", label="Rescue Hub"),
    mpatches.Patch(color="#991b1b", label="Isolated Zone (DFS Alert)"),
    plt.Line2D([0], [0], color="#16a34a", lw=3, label="BFS Shortest Evacuation Path"),
    plt.Line2D([0], [0], color="#dc2626", lw=2, ls="--", label="Collapsed / Blocked Road"),
]
ax.legend(handles=legend_handles, loc="lower center", bbox_to_anchor=(0.5, -0.18),
          ncol=3, frameon=True, facecolor="#ffffff", edgecolor="#cbd5e1", fontsize=8.2)

ax.set_title("City Earthquake Disaster Network Graph (7 Zones, 7 Roads)",
             fontsize=11.5, fontweight="bold", color="#1e3a5f", pad=10)
ax.set_xlim(0.2, 7.6)
ax.set_ylim(0.1, 5.1)
ax.axis("off")

plt.tight_layout()
plt.savefig("assets/graph_network.png", dpi=220, bbox_inches="tight")
print("Saved graph_network.png")
