import os
import sys
from process import Process

def read_file_process(directory, filename):
    processes = []
    path = os.path.join(directory, filename)

    with open(path) as f:

        for line in f:

            line = line.strip()

            if not line or line.startswith("#"):
                continue

            name, bt, at, q, pr = [x.strip() for x in line.split(";")]

            processes.append(
                Process(
                    name,
                    int(bt),
                    int(at),
                    int(q),
                    int(pr)
                )
            )

    return processes


def write_file_result(processes, directory, filename):
    if not os.path.exists(directory):
        os.makedirs(directory)
    path = os.path.join(directory, filename)
    with open(path, "w") as f:

        f.write("# etiqueta; BT; AT; Q; Pr; WT; CT; RT; TAT\n")

        for p in processes:

            f.write(
                f"{p.name};"
                f"{p.bt};"
                f"{p.at};"
                f"{p.queue};"
                f"{p.priority};"
                f"{p.wt};"
                f"{p.finish};"
                f"{p.rt};"
                f"{p.tat}\n"
            )



