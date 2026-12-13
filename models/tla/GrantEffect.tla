---------------------------- MODULE GrantEffect ----------------------------
\* One east grant, observed immediately. No later Clear or south grant.
CONSTANT Stuck
VARIABLES issued, green

Init == /\ issued = FALSE
        /\ green = {}

GrantEast ==
    /\ ~issued
    /\ issued' = TRUE
    /\ green' = IF Stuck THEN {} ELSE {"East"}

Hold == issued /\ UNCHANGED <<issued, green>>
Next == GrantEast \/ Hold
Spec == Init /\ [][Next]_<<issued, green>>

NoConflictingGreen == ~({"East", "South"} \subseteq green)
EastGrantWorks == issued => green = {"East"}
=============================================================================
