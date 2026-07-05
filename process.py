class Process:

    def __init__(self, name, bt, at, queue, priority):
        self.name = name
        self.bt = bt
        self.at = at
        self.queue = queue
        self.priority = priority

        self.remaining = bt

        self.start = None
        self.finish = None

        self.rt = 0
        self.wt = 0
        self.tat = 0