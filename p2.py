import threading
import time

NUM_CUSTOMERS = 50
NUM_TELLERS = 3

def teller_thread(t_id):
    print(f"Teller {t_id}: is ready to serve")
    print(f"Teller {t_id}: is closing")

def customer_thread(c_id):
    print(f"Customer {c_id}: enters the bank")
    print(f"Customer {c_id}: is leaving the bank")

def main():
    threads = []
    for i in range(NUM_TELLERS):
        th = threading.Thread(target=teller_thread, args=(i,))
        threads.append(th)
        th.start()
    for i in range(NUM_CUSTOMERS):
        th = threading.Thread(target=customer_thread, args=(i,))
        threads.append(th)
        th.start()
    for th in threads:
        th.join()
    print("The bank is now closed")

if __name__ == "__main__":
    main()
