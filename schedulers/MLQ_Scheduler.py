
from schedulers.RR import RoundRobin
from schedulers.Priority import Priority
from schedulers.SJF import SJF
from schedulers.STCF import STCF

class MLQ_Scheduler:
    def __init__(self):

        self.schedulers = {
            1: RoundRobin(3),
            2: RoundRobin(5),
            3: Priority()
        }

    def execute(self, processes):

        current_time = 0

        queues = {}

        for p in processes:
            queues.setdefault(p.queue, []).append(p)

        for q in sorted(queues.keys()):

            current_time = self.schedulers[q].execute(
                queues[q],
                current_time
            )