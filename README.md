# Earthquake Emergency Response Planner

A **Data Structures (U24CS302)** academic project modeling post-earthquake urban road networks as an undirected **Graph** and applying **Breadth-First Search (BFS)** and **Depth-First Search (DFS)** for disaster-management routing and isolated-sector detection.

**Institution:** Department of Information Technology, Lords Institute of Engineering and Technology (UGC Autonomous), Hyderabad  
**Academic Year:** 2026–27 | **Class:** B.E. – I.T. – II Year (`INF`)

---

## Team Members

| Roll Number | Student Name |
| :--- | :--- |
| `160925737018` | **Taha Ullah** |
| `160925737017` | **Mohammed Abdul Anas Khan** |
| `160925737016` | **Arfath Bin Akram** |
| `160925737019` | **Shaik Salman Kaif** |
| `160925737020` | **Mohammed Haseeb Ali** |

---

## Overview

When an earthquake strikes, collapsed bridges and landslides fragment a city's road network. This system:
1. Models city zones and roads as an **Adjacency List Graph** with a **blocked-road set** (`frozenset` edge pairs) for non-destructive hazard tracking.
2. Stores zone metadata (type, severity score `0–10`, and hospital/shelter capacity) in a **Hash Map** (`dict`) for $O(1)$ lookup.
3. Runs **BFS** (`collections.deque`) to find the shortest passable evacuation route from each damaged zone to the nearest operational `Hospital` or `Shelter`, and computes hop-distance reachability layers from the epicenter.
4. Runs **DFS** across open roads to identify connected components and flag isolated sectors with no ground access to any facility for immediate helicopter airlift.

---

## Data Structures & Complexity

| Component | Purpose | Time Complexity | Space Complexity |
| :--- | :--- | :--- | :--- |
| **Graph (Adjacency List)** | Represents zones and bidirectional roads | $O(1)$ edge/zone add | $O(V + E)$ |
| **Hash Map (`dict`)** | Zone type, severity, and capacity lookup | $O(1)$ average | $O(V)$ |
| **BFS (`collections.deque`)** | Shortest-hop evacuation path & epicenter layers | $O(V + E)$ | $O(V)$ |
| **DFS (Recursion)** | Connected-component & isolated-sector detection | $O(V + E)$ | $O(V)$ |

---

## Repository Structure

```text
earthquake-emergency-response-planner/
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── earthquake_response_planner.py   # Core Graph + BFS/DFS planner
│   └── visualize_network.py             # Generates network graph diagram
├── tests/
│   ├── __init__.py
│   └── test_planner.py                  # Automated unit tests
├── docs/
│   ├── README.md
│   ├── Earthquake_Emergency_Response_Planner_Report.pdf
│   └── Earthquake_Emergency_Response_Planner_Report.docx
└── assets/
    ├── graph_network.png                # 7-zone city disaster network diagram
    └── system_flowchart.png             # System flowchart
```

---

## Getting Started

### Prerequisites
- Python 3.9+
- `matplotlib` (optional, only needed to regenerate `assets/graph_network.png`)
- `pytest` (optional, for running tests with `pytest`; `unittest` also works out of the box)

### Installation

```bash
git clone https://github.com/<your-username>/earthquake-emergency-response-planner.git
cd earthquake-emergency-response-planner
pip install -r requirements.txt
```

### Run the Planner

```bash
python3 src/earthquake_response_planner.py
```

### Regenerate the Network Diagram

```bash
python3 src/visualize_network.py
```

### Run Tests

```bash
python3 -m unittest discover -s tests -v
```

---

## Sample Output

```text
================================================================
      EARTHQUAKE EMERGENCY RESPONSE PLANNER (GRAPH + BFS/DFS)
================================================================

[1] SHORTEST EVACUATION & MEDICAL DISPATCH ROUTES (BFS)
----------------------------------------------------------------
Zone: Old_Town_Epicenter (Severity 9/10)
  -> Nearest Shelter: North_Shelter (2 hops)
  -> Route: Old_Town_Epicenter -> Market_Square -> North_Shelter
Zone: Market_Square (Severity 8/10)
  -> Nearest Shelter: North_Shelter (1 hops)
  -> Route: Market_Square -> North_Shelter
Zone: River_Bridge_Zone (Severity 7/10)
  -> Nearest Hospital: Central_Hospital (1 hops)
  -> Route: River_Bridge_Zone -> Central_Hospital
Zone: Hilltop_Village (Severity 9/10)
  -> ALERT: NO GROUND ROUTE AVAILABLE! Dispatch Airlift/Helicopter.

[2] IMPACT REACHABILITY LAYERS FROM EPICENTER (BFS)
----------------------------------------------------------------
  Hop 0: Old_Town_Epicenter
  Hop 1: Market_Square
  Hop 2: Rescue_HQ, North_Shelter
  Hop 3: Central_Hospital
  Hop 4: River_Bridge_Zone

[3] ISOLATED SECTOR & CONNECTED COMPONENT ANALYSIS (DFS)
----------------------------------------------------------------
  Sector 1: Old_Town_Epicenter, Market_Square, Rescue_HQ, Central_Hospital, River_Bridge_Zone, North_Shelter
    Status: OPERATIONAL (Has Shelter/Hospital)
  Sector 2: Hilltop_Village
    Status: CRITICAL ISOLATED SECTOR (Airlift Required)
================================================================
```

---

## UN SDG Alignment

- **SDG 11 – Sustainable Cities and Communities (Target 11.5):** Reduces disaster-related losses by enabling rapid evacuation routing and identifying cut-off communities.
- **SDG 9 – Industry, Innovation and Infrastructure:** Demonstrates resilient infrastructure assessment using graph algorithms.

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
