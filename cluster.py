import statistics
from server import Server
from hash_ring import HashRing


class Cluster:

    def __init__(self):

        self.ring = HashRing()
        self.servers = {}
        self.all_keys = set()

    def add_server(self, name):

        if name in self.servers:
            print("Server already exists")
            return

        server = Server(name)
        self.servers[name] = server
        self.ring.add_node(server)

        print(f"Server {name} joined cluster")

    def remove_server(self, name):

        if name not in self.servers:
            print("Server not found")
            return

        server = self.servers[name]

        migrating = list(server.keys)

        self.ring.remove_node(server)

        del self.servers[name]

        print(f"\nServer {name} removed")
        print(f"Migrating {len(migrating)} keys")

        for key in migrating:

            new_server = self.ring.get_node(key)

            if new_server:
                new_server.add_key(key)

        print("Migration complete")

    def route(self, key):

        server = self.ring.get_node(key)

        if server:
            server.add_key(key)
            self.all_keys.add(key)

        return server

    def simulate(self, n):

        print(f"\nSimulating {n} requests")

        for i in range(n):
            key = f"user{i}"
            self.route(key)

        print("Simulation complete")

    def show_ring(self):

        print("\nHASH RING PARTITIONS\n")

        if not self.ring.ring:
            print("Ring empty")
            return

        positions = sorted(self.ring.ring)

        prev = 0

        for pos in positions:

            server = self.ring.nodes[pos].name

            print(f"{prev:3}° – {pos:3}° → {server}")

            prev = pos

        last_server = self.ring.nodes[positions[0]].name

        print(f"{positions[-1]:3}° – 360° → {last_server}")

    def stats(self):

        print("\nSERVER LOAD\n")

        loads = []

        for server in self.servers.values():

            load = server.load()

            loads.append(load)

            bar = "█" * (load // 10)

            print(f"{server.name:5} | {bar} {load}")

        if loads:

            print("\nStatistics")

            print("Average:", round(statistics.mean(loads),2))
            print("Max:", max(loads))
            print("Min:", min(loads))

            if len(loads) > 1:
                print("Std Dev:", round(statistics.stdev(loads),2))