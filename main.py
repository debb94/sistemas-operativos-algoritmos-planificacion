import os

from utils.read_and_write_files import read_file_process, write_file_result
from schedulers.MLQ_Scheduler import MLQ_Scheduler

DIR = os.path.dirname(__file__)

def main():
    processes = read_file_process(os.path.join(DIR, "test"), "mlq001.txt")

    scheduler = MLQ_Scheduler()

    scheduler.execute(processes)

    write_file_result(processes, os.path.join(DIR, "outputs"), "mlq001.txt")


if __name__ == "__main__":
    main()