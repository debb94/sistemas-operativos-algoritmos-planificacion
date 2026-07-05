from collections import deque
from schedulers.Scheduler import Scheduler

class RoundRobin(Scheduler):

    def __init__(self, quantum):
        self.quantum = quantum

    def execute(self, processes, current_time):

        ready = deque(sorted(processes, key=lambda p: p.at))

        while ready:

            p = ready.popleft()

            if current_time < p.at:
                current_time = p.at

            if p.start is None:
                p.start = current_time

            execute = min(self.quantum, p.remaining)

            current_time += execute
            p.remaining -= execute

            if p.remaining == 0:

                p.finish = current_time
                p.tat = p.finish - p.at
                p.wt = p.tat - p.bt
                p.rt = p.start - p.at

            else:

                ready.append(p)

        return current_time