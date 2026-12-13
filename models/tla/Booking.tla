----------------------------- MODULE Booking -----------------------------
\* Inspired by Malcolm Featonby's retry article. See REFERENCES.md.
EXTENDS Naturals
CONSTANT Fault
Keys == 1..2
VARIABLES active, nextKey, issued, replied, released
vars == <<active, nextKey, issued, replied, released>>

Init == /\ active = 0
        /\ nextKey = 1
        /\ issued = [k \in Keys |-> 0]
        /\ replied = {}
        /\ released = {}

Hold == /\ active = 0
        /\ nextKey \in Keys
        /\ active' = nextKey
        /\ nextKey' = nextKey + 1
        /\ UNCHANGED <<issued, replied, released>>

Expire(k) == /\ active = k /\ issued[k] = 0
             /\ active' = 0
             /\ released' = released \cup {k}
             /\ UNCHANGED <<nextKey, issued, replied>>

\* Commit the ticket before any reply is observed.
Commit(k) == /\ active = k /\ issued[k] = 0
             /\ issued' = [issued EXCEPT ![k] = 1]
             /\ UNCHANGED <<active, nextKey, replied, released>>

Retry(k) == /\ issued[k] = 1 /\ k \notin replied
            /\ replied' = replied \cup {k}
            /\ issued' = IF Fault = "duplicate"
                         THEN [issued EXCEPT ![k] = 2] ELSE issued
            /\ UNCHANGED <<active, nextKey, released>>

\* A message can arrive again after this reservation was released.
Cancel(k) == /\ issued[k] = 1
             /\ released' = released \cup {k}
             /\ active' = IF active = k \/ Fault = "stale" THEN 0 ELSE active
             /\ UNCHANGED <<nextKey, issued, replied>>

Next == Hold
        \/ (\E k \in Keys : Expire(k) \/ Commit(k) \/ Retry(k) \/ Cancel(k))
        \/ (released = Keys /\ UNCHANGED vars)
Spec == Init /\ [][Next]_vars
AtMostOnce == \A k \in Keys : issued[k] <= 1
KeepCurrent == \A k \in Keys : (k < nextKey /\ k \notin released) => active = k
=============================================================================
