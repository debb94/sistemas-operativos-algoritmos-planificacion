from schedulers.Scheduler import Scheduler

class Priority(Scheduler):

    def execute(self, processes, current_time):

        ready = sorted(
            processes,
            key=lambda p: (-p.priority, p.at)
        )

        for p in ready:

            if current_time < p.at:
                current_time = p.at

            p.start = current_time

            current_time += p.bt

            p.remaining = 0
            p.finish = current_time

            p.rt = p.start - p.at
            p.tat = p.finish - p.at
            p.wt = p.tat - p.bt

        return current_time