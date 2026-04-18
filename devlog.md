# Project 2 Write Up

**Author:** Gagana Ramesh (gxb210015)  
**Professor:** Salazar  
**Date:** 17 April 2026  
**Time:** 12:00 PM

**Thoughts so far:**
Session 1: I read through the project instructions carefully. The project is a bank teller simulation where 3 teller threads and 50 customer threads interact using semaphores and shared resources. The key shared resources are the bank door (max 2 customers entering at a time), the bank manager (only 1 teller can interact at a time), and the safe (max 2 tellers inside at a time). The teller-customer interaction follows a strict sequence — the customer approaches, the teller asks for the transaction, the customer provides it, the teller processes it, and the customer leaves. I need to figure out the right semaphore design to coordinate all of this without deadlocks.

**Plan for this session:**
Create basic thread loops for tellers and customers to verify they launch correctly. I want to make sure the threading infrastructure works before adding any synchronization. I'll start with simple print statements to confirm all 53 threads (3 tellers + 50 customers) start and finish.

---

**Date:** 17 April 2026  
**Time:** 1:00 PM

**Thoughts so far:**
Session 2: I got the basic threads working in the last session. Now I need to control how customers enter the bank. According to the spec, the bank door only allows 2 customers to enter at a time. I'll use a Semaphore initialized to 2 for this. I also need to add a random wait of 0-100ms before each customer tries to enter, which simulates customers arriving at different times throughout the day. Without this delay, all 50 customers would rush the door simultaneously which wouldn't be realistic.

**Plan for this session:**
Limit bank entry to 2 customers concurrently using a semaphore. Add `random.uniform(0, 0.100)` sleep before each customer attempts to enter. Test that the door constraint actually works by checking that at most 2 customers are inside the entry sequence at any time.

---

**Date:** 17 April 2026  
**Time:** 2:00 PM

**Thoughts so far:**
Session 3: This was the hardest part of the project. I needed to figure out how to pair up customers with available tellers. My approach: I created a `TellerData` class that holds per-teller semaphores for each step of the interaction — `customer_approached`, `teller_asks`, `customer_gives`, `teller_completes`, and `customer_leaves`. Each semaphore is initialized to 0 so it acts as a blocking signal. Tellers push their ID into a thread-safe `queue.Queue` when they are idle. Customers call `queue.get()` which blocks if no tellers are free. This naturally handles the "wait in line" behavior. The five-step semaphore handshake ensures the teller and customer stay synchronized throughout the entire transaction. I tested with 50 customers and no deadlocks occurred.

**Plan for this session:**
Establish a queue for idle tellers, and block customers from proceeding until a teller is available. Implement the full sequence of the teller-customer conversation using semaphores. Each step of the interaction needs a signal from one side before the other can proceed.

---

**Date:** 17 April 2026  
**Time:** 3:00 PM

**Thoughts so far:**
Session 4: Now I need to add the actual transaction logic. For withdrawal transactions, the teller must visit the manager first (only 1 teller at a time can interact with the manager), and then go to the safe. For deposit transactions, the teller goes directly to the safe. The safe allows at most 2 tellers inside simultaneously. I'm using `Semaphore(1)` for the manager and `Semaphore(2)` for the safe. The random sleep durations are 5-30ms for the manager interaction and 10-50ms for the safe transaction, as specified in the instructions. I also need three print lines for each shared resource access: going to, inside, and leaving.

**Plan for this session:**
Include Manager (1 at a time) and Safe (2 at a time) semaphores for Tellers with correct random sleep durations. Add conditional logic so only withdrawal transactions visit the manager. Verify that the semaphore counts are enforced correctly.

---

**Date:** 17 April 2026  
**Time:** 4:00 PM

**Thoughts so far:**
Session 5: The synchronization logic is solid from the last two sessions. Now I need to focus on getting the output format exactly right. The spec requires `THREAD_TYPE ID [THREAD_TYPE ID]: MSG` format, with empty brackets `[]` for solo actions. I also need to make sure every blocking action has a before/after print, and shared resource access has three lines (going to, using, done). I added the graceful termination logic — when the last customer is served, I wake up all tellers by flooding the idle queue and releasing their approach semaphores so they can break out of their loops cleanly. Tested multiple runs and the program always terminates without hanging.

**Plan for this session:**
Finalize code. Ensure string output strictly matches `THREAD_TYPE ID [THREAD_TYPE ID]: MSG` format. Check edge-case thread deadlocks at simulation close. Add code comments for readability.

---

**Date:** 17 April 2026  
**Time:** 7:00 PM

**Thoughts so far:**
Session 6: I compared my output against the professor's sample-output.txt line by line. Found several differences: my solo-action lines were missing the empty `[]` brackets, the manager/safe prints didn't include the `[Customer X]` context, and I was missing some print lines like "selecting a teller", "introduces itself", "handling X transaction", "wait for customer to leave", "goes to door", and "leaving for the day". I also realized the sample uses lowercase "deposit"/"withdrawal" in the customer messages but capitalized "Deposit"/"Withdrawal" wasn't matching. Fixed all of these to exactly match the sample output format. Ran the program multiple times and the output now matches the expected format perfectly.

**Plan for this session:**
Fix all output formatting to exactly match the sample-output.txt provided by the professor. Add missing print statements for every action step. Verify by comparing output side-by-side with the sample.