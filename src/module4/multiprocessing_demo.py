
import Threading_demo
import multiprocessing

if __name__ == "__main__":
    t1=multiprocessing.Process(target=Threading_demo.task1)
    t2=multiprocessing.Process(target=Threading_demo.task2)
    t1.start()
    t2.start()
    t1.join()
    t2.join()

    print("both process are completed")