# Project 2 Write Up

**Author:** Gagana Ramesh (gxb210015)  
**Professor:** Salazar  
**Date:** 17 April 2026  
**Time:** 12:00 PM

**Thoughts so far:**
Session 1: Read over the project instructions. Setting up the base structure for threads. Currently, the customers just enter the bank all at once.

**Plan for this session:**
Create basic thread loops for tellers and customers to verify they launch correctly.

---

**Date:** 17 April 2026  
**Time:** 1:00 PM

**Thoughts so far:**
Session 2: Added door capacity limitation and entry sleep randomizations. The bank door now only allows 2 customers in at a time, which matches the spec. Next, need to figure out how to match Customers to idle Tellers without breaking things.

**Plan for this session:**
Limit bank entry to 2 customers concurrently using semaphores. Add random wait durations before customers enter the bank.

---

**Date:** 17 April 2026  
**Time:** 2:00 PM

**Thoughts so far:**
Session 3: Implemented the Teller-Customer synchronization handshake. This was the most complex part so far. I created a TellerData class that holds per-teller semaphores for each step of the interaction (customer_approached, teller_asks, customer_gives, teller_completes, customer_leaves). Customers pick an idle teller from a thread-safe queue. The interaction flows well now — no deadlocks so far with 50 customers.

**Plan for this session:**
Establish queue for idle tellers, and block customers from proceeding until a teller is available. Implement the full sequence of the teller-customer conversation using semaphores.

---

**Date:** 17 April 2026  
**Time:** 3:00 PM

**Thoughts so far:**
Session 4: Added shared resource constraints for the Safe and Manager. The safe allows at most 2 tellers inside at a time (Semaphore(2)), and the manager allows only 1 teller interaction at a time (Semaphore(1)). Using random sleep timings per the instructions — manager interaction is 5-30ms, safe transaction is 10-50ms. The teller now has three print lines for each shared resource: going to, inside/interacting, and done. Almost there — just need to polish output formatting.

**Plan for this session:**
Include Manager (1 at a time) and Safe (2 at a time) semaphores for Tellers with correct random sleep durations.

---

**Date:** 17 April 2026  
**Time:** 4:00 PM

**Thoughts so far:**
Session 5: Polished output formatting strings to exact prompt specifications. Made sure tellers wake up and exit gracefully when all 50 customers have been served. I added comments throughout the code explaining each step of the teller and customer workflows. The simulation runs perfectly without deadlocks across multiple test runs. Ready to submit.

**Plan for this session:**
Finalize code. Ensure string output strictly matches `THREAD_TYPE ID [THREAD_TYPE ID]: MSG` format. Check edge-case thread deadlocks at simulation close. Add code comments.