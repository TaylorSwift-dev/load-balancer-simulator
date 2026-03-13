import matplotlib.pyplot as plt
import numpy as np

plt.ion()


class VisualSimulator:

    def __init__(self, ring):

        self.ring = ring

        self.fig, self.ax = plt.subplots()

    def draw_ring(self):

        self.ax.clear()

        # draw ring
        circle = plt.Circle((0, 0), 1, fill=False, linewidth=2)
        self.ax.add_artist(circle)

        # draw servers
        for pos, server in self.ring.nodes.items():

            angle = np.deg2rad(pos)

            x = np.cos(angle)
            y = np.sin(angle)

            self.ax.scatter(x, y, s=120)

            self.ax.text(x, y, server.name,
                         horizontalalignment='center',
                         verticalalignment='center')

        # important fixes
        self.ax.set_xlim(-1.5, 1.5)
        self.ax.set_ylim(-1.5, 1.5)

        self.ax.set_aspect('equal')

        self.ax.set_title("Consistent Hash Ring")

        plt.draw()
        plt.pause(0.01)

    def animate_request(self, key):

        server = self.ring.get(key)

        if not server:
            return

        angle = np.deg2rad(hash(key) % 360)

        x = np.cos(angle)
        y = np.sin(angle)

        self.ax.scatter(x, y, color="red", s=60)

        plt.draw()
        plt.pause(0.03)

        server.handle()

    def show_load(self):

        names = []
        loads = []

        seen = set()

        for srv in self.ring.nodes.values():

            if srv.name not in seen:
                names.append(srv.name)
                loads.append(srv.load)
                seen.add(srv.name)

        plt.figure()

        plt.bar(names, loads)

        plt.title("Server Load")

        plt.show()