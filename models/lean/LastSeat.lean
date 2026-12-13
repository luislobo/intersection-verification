-- Claim is one atomic operation. The Boolean means a new confirmation.
def claim (owner : Option String) (customer : String) : Option String × Bool :=
  if owner.isSome then (owner, false) else (some customer, true)

theorem first_buyer (a : String) : claim none a = (some a, true) := by
  simp [claim]

theorem second_buyer (a b : String) :
    claim (some a) b = (some a, false) := by
  simp [claim]

#print axioms first_buyer
#print axioms second_buyer
