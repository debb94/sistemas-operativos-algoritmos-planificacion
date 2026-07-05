import os

from utils.read_and_write_files import read_file_process, write_file_result
from schedulers.MLQ_Scheduler import MLQ_Scheduler

DIR = os.path.dirname(__file__)

def main():
    """ 
    En esta seccion se puede cambiar el archivo a ejecutar, dentro de la
    carpeta "test" se encuentran los archivos de prueba.
    processes = read_file_process(os.path.join(DIR, "test"), "mlq002.txt")
    processes = read_file_process(os.path.join(DIR, "test"), "mlq003.txt")
    """
    processes = read_file_process(os.path.join(DIR, "test"), "mlq001.txt")

    # Hago dinamica ejecucion de schedulers 
    # 1 [RR(1), RR(3), SJF]
    # 2 [RR(3), RR(5), Priority]
    # 3 [RR(2), RR(3), STCF]

    implementation = 2
    scheduler = MLQ_Scheduler(implementation)

    scheduler.execute(processes)

    write_file_result(processes, os.path.join(DIR, "outputs"), "mlq001.txt")


if __name__ == "__main__":
    main()