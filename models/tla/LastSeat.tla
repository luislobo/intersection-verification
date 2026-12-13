---------------------------- MODULE LastSeat ----------------------------
\* Scenario adapted from Prisma cinema reservations. See REFERENCES.md.
EXTENDS FiniteSets, Naturals
CONSTANT Recheck
Buyers == {"Ana", "Ben"}
VARIABLES owner, readFree, done, confirmed
vars == <<owner, readFree, done, confirmed>>
Init == /\ owner = "-"
        /\ readFree = {}
        /\ done = {}
        /\ confirmed = {}
Read(b) == /\ b \notin readFree \cup done
           /\ IF owner = "-" THEN readFree' = readFree \cup {b} /\ UNCHANGED done
              ELSE done' = done \cup {b} /\ UNCHANGED readFree
           /\ UNCHANGED <<owner, confirmed>>
Claim(b) == /\ b \in readFree
            /\ readFree' = readFree \ {b}
            /\ done' = done \cup {b}
            /\ IF ~Recheck \/ owner = "-"
               THEN owner' = b /\ confirmed' = confirmed \cup {b}
               ELSE UNCHANGED <<owner, confirmed>>
Next == (\E b \in Buyers : Read(b) \/ Claim(b)) \/ (done = Buyers /\ UNCHANGED vars)
Spec == Init /\ [][Next]_vars
OneOwnerField == owner \in Buyers \cup {"-"}
OneConfirmation == Cardinality(confirmed) <= 1
SoldWhenFinished == done = Buyers => Cardinality(confirmed) = 1
=============================================================================
