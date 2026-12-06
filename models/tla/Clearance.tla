---------------------------- MODULE Clearance -----------------------------
CONSTANTS TwoWayNorthSouth, Fault
VARIABLES group, draining, inside

vars == <<group, draining, inside>>

Movements ==
    IF TwoWayNorthSouth THEN {"East", "West", "North", "South", "Left"}
    ELSE {"East", "West", "South"}

Routes(g) ==
    CASE g = "EW" -> {"East", "West"}
      [] g = "NS" -> IF TwoWayNorthSouth THEN {"North", "South"} ELSE {"South"}
      [] OTHER    -> IF TwoWayNorthSouth
                     THEN (IF Fault = "turn" THEN {"Left", "West"} ELSE {"Left"})
                     ELSE {}

Following(g) ==
    CASE g = "EW" -> "NS"
      [] g = "NS" /\ TwoWayNorthSouth -> "Turn"
      [] OTHER -> "EW"

Green == IF draining THEN {} ELSE Routes(group)

Init ==
    /\ group = "EW"
    /\ draining = FALSE
    /\ inside = {}

Enter(m) ==
    /\ m \in Green \ inside
    /\ inside' = inside \cup {m}
    /\ UNCHANGED <<group, draining>>

Leave(m) ==
    /\ m \in inside
    /\ inside' = inside \ {m}
    /\ UNCHANGED <<group, draining>>

Close ==
    /\ ~draining
    /\ draining' = TRUE
    /\ UNCHANGED <<group, inside>>

Advance ==
    /\ draining
    /\ (inside = {} \/ Fault = "early")
    /\ group' = Following(group)
    /\ draining' = FALSE
    /\ UNCHANGED inside

Next ==
    \/ \E m \in Movements: Enter(m)
    \/ \E m \in Movements: Leave(m)
    \/ Close
    \/ Advance

Spec == Init /\ [][Next]_vars

Compatible(a, b) ==
    \/ a = b
    \/ {a, b} \in {{"East", "West"}, {"North", "South"}}

NoConflictingTraffic ==
    \A a, b \in Green \cup inside: Compatible(a, b)
=============================================================================
