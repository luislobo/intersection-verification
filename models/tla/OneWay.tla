------------------------------ MODULE OneWay ------------------------------
CONSTANT Overlap
VARIABLE green

Init == green = {}

GrantEast ==
    /\ ("East" \notin green)
    /\ (Overlap \/ green = {})
    /\ green' = green \cup {"East"}

GrantSouth ==
    /\ ("South" \notin green)
    /\ (Overlap \/ green = {})
    /\ green' = green \cup {"South"}

Clear ==
    /\ green # {}
    /\ green' = {}

Next == GrantEast \/ GrantSouth \/ Clear
Spec == Init /\ [][Next]_green

NoConflictingGreen == ~({"East", "South"} \subseteq green)
=============================================================================
