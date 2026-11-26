"""
Earthquake Emergency Response Planner
Course: Data Structures (U24CS302)
Data Structures & Algorithms: Graph (Adjacency List), BFS, DFS
Domain: Disaster Management
"""

from collections import deque


class EarthquakeResponsePlanner:
    """Models a city road network as an undirected Graph for earthquake disaster management."""

    def __init__(self):
        # Adjacency list: node -> list of connected neighbor nodes
        self.graph = {}
        # Node metadata: node -> dict(type, severity, capacity)
        self.zones = {}
        # Track blocked/collapsed roads as frozenset pairs
        self.blocked_roads = set()

    def add_zone(self, name, zone_type="Residential", severity=0, capacity=0):
        """Register a city zone (e.g., Epicenter, Residential, Hospital, Shelter, RescueHub)."""
        if name not in self.graph:
            self.graph[name] = []
        self.zones[name] = {
            "type": zone_type,
            "severity": severity,   # 0 (Safe) to 10 (Critical)
            "capacity": capacity,   # Bed/shelter capacity if applicable
        }

    def add_road(self, zone_a, zone_b, is_blocked=False):
        """Add a bidirectional road between two zones; optionally mark it collapsed/blocked."""
        if zone_a not in self.graph:
            self.add_zone(zone_a)
        if zone_b not in self.graph:
            self.add_zone(zone_b)

        if zone_b not in self.graph[zone_a]:
            self.graph[zone_a].append(zone_b)
        if zone_a not in self.graph[zone_b]:
            self.graph[zone_b].append(zone_a)

        if is_blocked:
            self.blocked_roads.add(frozenset((zone_a, zone_b)))

    def is_road_open(self, zone_a, zone_b):
        """Return True if the road between zone_a and zone_b is passable."""
        return frozenset((zone_a, zone_b)) not in self.blocked_roads

    def bfs_nearest_facility(self, start_zone, target_types=("Hospital", "Shelter")):
        """
        Use Breadth-First Search (BFS) to find the shortest passable path
        from an affected zone to the nearest operational Hospital or Shelter.
        """
        if start_zone not in self.graph:
            return None, []

        visited = {start_zone}
        queue = deque([(start_zone, [start_zone])])

        while queue:
            current, path = queue.popleft()
            zone_info = self.zones[current]

            # Stop at the first reachable target facility (guaranteed shortest hop path)
            if current != start_zone and zone_info["type"] in target_types:
                return current, path

            for neighbor in self.graph[current]:
                if neighbor not in visited and self.is_road_open(current, neighbor):
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))

        return None, []

    def bfs_evacuation_layers(self, start_zone):
        """
        Use BFS to compute hop-distance layers from a starting zone
        (useful for staging rescue teams outward from the epicenter).
        """
        visited = {start_zone}
        queue = deque([(start_zone, 0)])
        layers = {}

        while queue:
            current, dist = queue.popleft()
            layers.setdefault(dist, []).append(current)

            for neighbor in self.graph[current]:
                if neighbor not in visited and self.is_road_open(current, neighbor):
                    visited.add(neighbor)
                    queue.append((neighbor, dist + 1))

        return layers

    def dfs_find_connected_components(self):
        """
        Use Depth-First Search (DFS) across all passable roads to identify
        connected sectors and detect isolated zones requiring airlift rescue.
        """
        visited = set()
        components = []

        def dfs(node, component):
            visited.add(node)
            component.append(node)
            for neighbor in self.graph[node]:
                if neighbor not in visited and self.is_road_open(node, neighbor):
                    dfs(neighbor, component)

        for zone in self.graph:
            if zone not in visited:
                comp = []
                dfs(zone, comp)
                components.append(comp)

        return components

    def generate_response_plan(self, affected_zones):
        """Generate a complete emergency response report using BFS and DFS."""
        print("=" * 64)
        print("      EARTHQUAKE EMERGENCY RESPONSE PLANNER (GRAPH + BFS/DFS)")
        print("=" * 64)

        print("\n[1] SHORTEST EVACUATION & MEDICAL DISPATCH ROUTES (BFS)")
        print("-" * 64)
        for zone in affected_zones:
            sev = self.zones[zone]["severity"]
            target, path = self.bfs_nearest_facility(zone, ("Hospital", "Shelter"))
            if target:
                t_type = self.zones[target]["type"]
                print(f"Zone: {zone} (Severity {sev}/10)")
                print(f"  -> Nearest {t_type}: {target} ({len(path) - 1} hops)")
                print(f"  -> Route: {' -> '.join(path)}")
            else:
                print(f"Zone: {zone} (Severity {sev}/10)")
                print("  -> ALERT: NO GROUND ROUTE AVAILABLE! Dispatch Airlift/Helicopter.")

        print("\n[2] IMPACT REACHABILITY LAYERS FROM EPICENTER (BFS)")
        print("-" * 64)
        layers = self.bfs_evacuation_layers(affected_zones[0])
        for dist, nodes in sorted(layers.items()):
            print(f"  Hop {dist}: {', '.join(nodes)}")

        print("\n[3] ISOLATED SECTOR & CONNECTED COMPONENT ANALYSIS (DFS)")
        print("-" * 64)
        components = self.dfs_find_connected_components()
        for idx, comp in enumerate(components, start=1):
            has_facility = any(
                self.zones[z]["type"] in ("Hospital", "Shelter") for z in comp
            )
            status = "OPERATIONAL (Has Shelter/Hospital)" if has_facility else "CRITICAL ISOLATED SECTOR (Airlift Required)"
            print(f"  Sector {idx}: {', '.join(comp)}")
            print(f"    Status: {status}")
        print("=" * 64)


def build_sample_city_network():
    planner = EarthquakeResponsePlanner()

    # Register city zones
    planner.add_zone("Old_Town_Epicenter", "Damaged", severity=9)
    planner.add_zone("Market_Square", "Damaged", severity=8)
    planner.add_zone("River_Bridge_Zone", "Damaged", severity=7)
    planner.add_zone("Central_Hospital", "Hospital", severity=1, capacity=250)
    planner.add_zone("North_Shelter", "Shelter", severity=0, capacity=500)
    planner.add_zone("Rescue_HQ", "RescueHub", severity=1)
    planner.add_zone("Hilltop_Village", "Damaged", severity=9)

    # Register road connections (some collapsed after the earthquake)
    planner.add_road("Old_Town_Epicenter", "Market_Square")
    planner.add_road("Old_Town_Epicenter", "River_Bridge_Zone", is_blocked=True)  # Collapsed bridge
    planner.add_road("Market_Square", "Rescue_HQ")
    planner.add_road("Rescue_HQ", "Central_Hospital")
    planner.add_road("Market_Square", "North_Shelter")
    planner.add_road("River_Bridge_Zone", "Central_Hospital")
    planner.add_road("Hilltop_Village", "North_Shelter", is_blocked=True)  # Landslide blocked road

    return planner


if __name__ == "__main__":
    city_planner = build_sample_city_network()
    affected = ["Old_Town_Epicenter", "Market_Square", "River_Bridge_Zone", "Hilltop_Village"]
    city_planner.generate_response_plan(affected)
