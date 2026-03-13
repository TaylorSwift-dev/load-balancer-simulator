class Server:

    def __init__(self, name):
        self.name = name
        self.load = 0

    def handle(self):
        self.load += 1