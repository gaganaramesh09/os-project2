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

# A thread-safe queue holding IDs of tellers that are available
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
    print(f"Teller {t_id} []: ready to serve")

    while True:
        print(f"Teller {t_id} []: waiting for a customer")
        idle_tellers.put(t_id)

        # 2. Wait for a customer to approach
        t.customer_approached.acquire()

        with customers_served_lock:
            if customers_served >= NUM_CUSTOMERS:
                break

        c_id = t.c_id

        # Teller acknowledges customer
        print(f"Teller {t_id} [Customer {c_id}]: serving a customer")

        # 3. When signaled by customer, asks for the transaction
        print(f"Teller {t_id} [Customer {c_id}]: asks for transaction")
        t.teller_asks.release()

        # 4. Wait until customer gives transaction
        t.customer_gives.acquire()

        trans = t.transaction.lower()
        print(f"Teller {t_id} [Customer {c_id}]: handling {trans} transaction")

        # 5. If Withdraw, go to manager
        if t.transaction == "Withdrawal":
            print(f"Teller {t_id} [Customer {c_id}]: going to the manager")
            manager_sem.acquire()
            print(f"Teller {t_id} [Customer {c_id}]: getting manager's permission")
            time.sleep(random.uniform(0.005, 0.030))
            manager_sem.release()
            print(f"Teller {t_id} [Customer {c_id}]: got manager's permission")

        # 6. Go to the safe
        print(f"Teller {t_id} [Customer {c_id}]: going to safe")
        safe_sem.acquire()
        # 7. In the safe, physically perform transaction
        print(f"Teller {t_id} [Customer {c_id}]: enter safe")
        time.sleep(random.uniform(0.010, 0.050))
        safe_sem.release()
        print(f"Teller {t_id} [Customer {c_id}]: leaving safe")

        # 8. Go back and inform customer the transaction is done
        print(f"Teller {t_id} [Customer {c_id}]: finishes {trans} transaction.")
        t.teller_completes.release()

        # 9. Wait for customer to leave teller
        print(f"Teller {t_id} [Customer {c_id}]: wait for customer to leave.")
        t.customer_leaves.acquire()

    print(f"Teller {t_id} []: leaving for the day")

def customer_thread(c_id):
    global customers_served

    # 1. Customer decides transaction
    transaction = random.choice(["deposit", "withdrawal"])
    print(f"Customer {c_id} []: wants to perform a {transaction} transaction")

    # 2. wait between 0 - 100ms
    time.sleep(random.uniform(0, 0.100))

    # 3. Enter the bank
    print(f"Customer {c_id} []: going to bank.")
    bank_door_sem.acquire()
    print(f"Customer {c_id} []: entering bank.")

    # 4. Get in line
    print(f"Customer {c_id} []: getting in line.")
    print(f"Customer {c_id} []: selecting a teller.")

    # If no tellers ready, wait until called. Otherwise immediately go to ready teller
    t_id = idle_tellers.get()

    t = tellers[t_id]
    t.c_id = c_id

    # 5. Introduce itself
    print(f"Customer {c_id} [Teller {t_id}]: selects teller")
    print(f"Customer {c_id} [Teller {t_id}] introduces itself")
    t.customer_approached.release()

    # 6. Wait for teller to ask
    t.teller_asks.acquire()

    # 7. Tell teller the transaction
    print(f"Customer {c_id} [Teller {t_id}]: asks for {transaction} transaction")
    t.transaction = "Withdrawal" if transaction == "withdrawal" else "Deposit"
    t.customer_gives.release()

    # 8. Wait for teller to complete
    t.teller_completes.acquire()
    print(f"Customer {c_id} [Teller {t_id}]: leaves teller")
    t.customer_leaves.release()

    # 9. Leave bank
    print(f"Customer {c_id} []: goes to door")
    print(f"Customer {c_id} []: leaves the bank")
    bank_door_sem.release()

    with customers_served_lock:
        customers_served += 1
        if customers_served >= NUM_CUSTOMERS:
            # Wake up any blocked tellers to exit gracefully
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

    print("The bank closes for the day.")

if __name__ == "__main__":
    main()
