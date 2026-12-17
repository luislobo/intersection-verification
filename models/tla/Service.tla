------------------------------ MODULE Service ------------------------------
\* Constant demand on both roads. See REFERENCES.md for Hillel Wayne on fairness.
CONSTANT Alternate
VARIABLES green, turn
vars == <<green, turn>>
Init == green = {} /\ turn = "South"
Grant(d) == /\ green = {}
            /\ (~Alternate \/ d = turn)
            /\ green' = {d}
            /\ turn' = IF d = "South" THEN "East" ELSE "South"
Clear == /\ green # {}
         /\ green' = {}
         /\ UNCHANGED turn
Next == Grant("South") \/ Grant("East") \/ Clear
Base == Init /\ [][Next]_vars
Running == Base /\ WF_vars(Next)
Safe == ~({"East", "South"} \subseteq green)
ServeEast == []<>("East" \in green)
ServeSouth == []<>("South" \in green)
=============================================================================
