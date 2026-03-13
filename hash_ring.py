import hashlib
import bisect


def hash_value(key):
    return int(hashlib.md5(key.encode()).hexdigest(), 16) % 360


class HashRing:

    def __init__(self):
        self.positions = []
        self.nodes = {}

    def add(self, server):

        h = hash_value(server.name)

        bisect.insort(self.positions, h)

        self.nodes[h] = server

    def remove(self, name):

        for pos, srv in list(self.nodes.items()):
            if srv.name == name:
                self.positions.remove(pos)
                del self.nodes[pos]

    def get(self, key):

        if not self.positions:
            return None

        h = hash_value(key)

        index = bisect.bisect(self.positions, h)

        if index == len(self.positions):
            index = 0

        return self.nodes[self.positions[index]]