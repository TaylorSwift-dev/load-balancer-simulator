from hash_ring import HashRing
from server import Server
from visual_simulator import VisualSimulator

ring = HashRing()

servers = {}

sim = VisualSimulator(ring)

print("Visual Consistent Hash Load Balancer")

print("""
Commands

add <name>
remove <name>
ring
request <key>
simulate <number>
load
exit
""")

while True:

    cmd = input("> ").split()

    if not cmd:
        continue

    if cmd[0] == "add":

        name = cmd[1]

        if name in servers:
            print("Server already exists")
            continue

        srv = Server(name)

        servers[name] = srv

        ring.add(srv)

        sim.draw_ring()

        print("server added")

    elif cmd[0] == "remove":

        name = cmd[1]

        ring.remove(name)

        if name in servers:
            del servers[name]

        sim.draw_ring()

        print("server removed")

    elif cmd[0] == "ring":

        sim.draw_ring()

    elif cmd[0] == "request":

        sim.animate_request(cmd[1])

    elif cmd[0] == "simulate":

        n = int(cmd[1])

        for i in range(n):

            sim.animate_request(f"user{i}")

        print("simulation done")

    elif cmd[0] == "load":

        sim.show_load()

    elif cmd[0] == "exit":

        break