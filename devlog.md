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