import threading
import time
import random
import queue

NUM_CUSTOMERS = 50
NUM_TELLERS = 3

bank_open = threading.Event()
bank_door_sem = threading.Semaphore(2)

safe_sem = threading.Semaphore(2)
manager_sem = threading.Semaphore(1)

idle_tellers = queue.Queue()

customers_served = 0
customers_served_lock = threading.Lock()

class TellerData:
    def __init__(self):
        self.customer_approached = threading.Semaphore(0)
        self.teller_asks = threading.Semaphore(0)
        self.customer_gives = threading.Semaphore(0)
        self.teller_completes = threading.Semaphore(0)
        self.customer_leaves = threading.Semaphore(0)
        self.transaction = None
        self.c_id = None

tellers = [TellerData() for _ in range(NUM_TELLERS)]

def teller_thread(t_id):
    global customers_served
    t = tellers[t_id]

    bank_open.wait()
    print(f"Teller {t_id}: is ready to serve")

    while True:
        idle_tellers.put(t_id)
        t.customer_approached.acquire()

        with customers_served_lock:
            if customers_served >= NUM_CUSTOMERS:
                break

        c_id = t.c_id

        print(f"Teller {t_id} [Customer {c_id}]: asks for transaction")
        t.teller_asks.release()

        t.customer_gives.acquire()

        if t.transaction == "Withdraw":
            print(f"Teller {t_id}: is going to the manager")
            manager_sem.acquire()
            print(f"Teller {t_id}: is getting manager permission")
            time.sleep(random.uniform(0.005, 0.030))
            manager_sem.release()
            print(f"Teller {t_id}: is done with the manager")

        print(f"Teller {t_id}: is going to the safe")
        safe_sem.acquire()
        print(f"Teller {t_id}: is in the safe")
        time.sleep(random.uniform(0.010, 0.050))
        safe_sem.release()
        print(f"Teller {t_id}: is done with the safe")

        print(f"Teller {t_id} [Customer {c_id}]: informs transaction is done")
        t.teller_completes.release()
        t.customer_leaves.acquire()

def customer_thread(c_id):
    global customers_served
    transaction = random.choice(["Deposit", "Withdraw"])
    time.sleep(random.uniform(0, 0.100))

    print(f"Customer {c_id}: is going to the bank")
    bank_door_sem.acquire()
    print(f"Customer {c_id}: enters the bank")
    print(f"Customer {c_id}: gets in line")

    if idle_tellers.empty():
        print(f"Customer {c_id}: waits until called")

    t_id = idle_tellers.get()
    t = tellers[t_id]
    t.c_id = c_id

    print(f"Customer {c_id} [Teller {t_id}]: gives its id to teller")
    t.customer_approached.release()

    t.teller_asks.acquire()
    print(f"Customer {c_id} [Teller {t_id}]: gives {transaction} transaction")
    t.transaction = transaction
    t.customer_gives.release()

    t.teller_completes.acquire()
    print(f"Customer {c_id} [Teller {t_id}]: leaves the teller")
    t.customer_leaves.release()

    print(f"Customer {c_id}: is leaving the bank")
    bank_door_sem.release()

    with customers_served_lock:
        customers_served += 1
        if customers_served >= NUM_CUSTOMERS:
            for _ in range(NUM_TELLERS + 5):
                idle_tellers.put(-1)
            for t_idx in range(NUM_TELLERS):
                tellers[t_idx].customer_approached.release()

def main():
    threads = []

    for i in range(NUM_TELLERS):
        th = threading.Thread(target=teller_thread, args=(i,))
        threads.append(th)
        th.start()

    bank_open.set()

    for i in range(NUM_CUSTOMERS):
        th = threading.Thread(target=customer_thread, args=(i,))
        threads.append(th)
        th.start()

    for th in threads:
        th.join()

    print("The bank is now closed")

if __name__ == "__main__":
    main()
