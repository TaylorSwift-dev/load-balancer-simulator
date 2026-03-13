import hashlib
import bisect
import math
import time
import statistics
from server import Server


def hash_value(key):
    return int(hashlib.md5(key.encode()).hexdigest(), 16) % 360


class ConsistentHash:

    def __init__(self, virtual_nodes=6):

        self.ring = []
        self.nodes = {}
        self.servers = {}
        self.virtual_nodes = virtual_nodes

    # --------------------------------
    # Add server
    # --------------------------------
    def add_server(self, name):

        if name in self.servers:
            print("Server already exists")
            return

        server = Server(name)
        self.servers[name] = server

        for i in range(self.virtual_nodes):

            vnode = f"{name}#{i}"
            pos = hash_value(vnode)

            while pos in self.nodes:
                pos = (pos + 1) % 360

            bisect.insort(self.ring, pos)
            self.nodes[pos] = server

        print(f"{name} joined cluster")

    # --------------------------------
    # Remove server
    # --------------------------------
    def remove_server(self, name):

        remove_positions = []

        for pos, server in self.nodes.items():

            if server.name == name:
                remove_positions.append(pos)

        for pos in remove_positions:
            self.ring.remove(pos)
            del self.nodes[pos]

        if name in self.servers:
            del self.servers[name]

        print(f"{name} removed")

    # --------------------------------
    # Get server
    # --------------------------------
    def get_server(self, key):

        if not self.ring:
            return None, None

        h = hash_value(key)

        index = bisect.bisect(self.ring, h)

        if index == len(self.ring):
            index = 0

        return self.nodes[self.ring[index]], h

    # --------------------------------
    # Add request
    # --------------------------------
    def add_request(self, key):

        server, h = self.get_server(key)

        if server:
            server.add_request(key)

        return server, h

    # --------------------------------
    # Ring table
    # --------------------------------
    def show_ring(self):

        print("\nHASH RING\n")

        prev = 0

        for pos in self.ring:

            server = self.nodes[pos].name

            print(f"{prev:3}° → {pos:3}°  owned by {server}")

            prev = pos

    # --------------------------------
    # Circular visualization
    # --------------------------------
    def visualize_ring(self):

        print("\nCONSISTENT HASH RING\n")

        size = 27
        grid = [[" " for _ in range(size)] for _ in range(size)]

        center = size // 2
        radius = size // 2 - 3

        for angle in range(360):

            rad = math.radians(angle)

            x = int(center + radius * math.cos(rad))
            y = int(center + radius * math.sin(rad))

            if 0 <= x < size and 0 <= y < size:
                grid[y][x] = "."

        for pos in self.ring:

            rad = math.radians(pos)

            x = int(center + radius * math.cos(rad))
            y = int(center + radius * math.sin(rad))

            if 0 <= x < size and 0 <= y < size:

                name = self.nodes[pos].name

                grid[y][x] = name[0]

        for row in grid:
            print("".join(row))

        print("\nLegend: letters = servers")

    # --------------------------------
    # Request animation
    # --------------------------------
    def visualize_request(self, key):

        server, h = self.get_server(key)

        print("\nREQUEST ROUTING\n")

        print(f"Key = {key}")
        print(f"Hash = {h}\n")

        for pos in self.ring:

            print(f"{h} → {pos}")
            time.sleep(0.15)

            if pos >= h:

                print(f"\nRequest handled by {server.name}\n")
                return

        print(f"\nRequest handled by {server.name}\n")

    # --------------------------------
    # Load stats
    # --------------------------------
    def show_stats(self):

        loads = []

        print("\nSERVER LOAD\n")

        for name, server in self.servers.items():

            load = server.load()
            loads.append(load)

            bar = "█" * load

            print(f"{name:6} | {bar} ({load})")

        if loads:

            print("\nLoad statistics")

            print("Average load :", round(statistics.mean(loads), 2))
            print("Max load     :", max(loads))
            print("Min load     :", min(loads))

    # --------------------------------
    # Simulation
    # --------------------------------
    def simulate(self, n):

        print(f"\nRunning simulation ({n} requests)\n")

        for i in range(n):

            key = f"user{i}"

            self.add_request(key)

        print("Simulation finished\n")