import matplotlib.pyplot as plt
import numpy as np

plt.ion()


class VisualSimulator:

    def __init__(self, ring):

        self.ring = ring

        self.fig, self.ax = plt.subplots()

    def draw_ring(self):

        self.ax.clear()

        circle = plt.Circle((0, 0), 1, fill=False)

        self.ax.add_artist(circle)

        for pos, server in self.ring.nodes.items():

            angle = np.deg2rad(pos)

            x = np.cos(angle)
            y = np.sin(angle)

            self.ax.scatter(x, y)

            self.ax.text(x, y, server.name)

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

        self.ax.scatter(x, y, color="red")

        plt.draw()

        plt.pause(0.05)

        server.handle()

    def show_load(self):

        names = []

        loads = []

        for srv in self.ring.nodes.values():

            names.append(srv.name)

            loads.append(srv.load)

        plt.figure()

        plt.bar(names, loads)

        plt.title("Server Load Distribution")

        plt.show()