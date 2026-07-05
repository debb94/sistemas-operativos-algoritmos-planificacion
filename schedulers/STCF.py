from schedulers.Scheduler import Scheduler

class STCF(Scheduler):

    def execute(self, processes, current_time):

        completed = 0
        n = len(processes)

        while completed < n:

            ready = [
                p for p in processes
                if p.at <= current_time and p.remaining > 0
            ]

            if not ready:
                current_time += 1
                continue

            p = min(
                ready,
                key=lambda x: x.remaining
            )

            if p.start is None:
                p.start = current_time

            p.remaining -= 1
            current_time += 1

            if p.remaining == 0:

                completed += 1

                p.finish = current_time

                p.rt = p.start - p.at
                p.tat = p.finish - p.at
                p.wt = p.tat - p.bt

        return current_time