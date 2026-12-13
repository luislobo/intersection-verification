-- The durable ticket record is indexed by one immutable request key.
def issue (count : Nat) : Nat := if count = 0 then 1 else count

theorem first_issue : issue 0 = 1 := by rfl

theorem retry_once (count : Nat) : issue (issue count) = issue count := by
  cases count <;> simp [issue]

def cancel (active : Option Nat) (key : Nat) : Option Nat :=
  if active = some key then none else active

theorem old_cancel (current key : Nat) (different : current ≠ key) :
    cancel (some current) key = some current := by
  simp [cancel, different]

#print axioms first_issue
#print axioms retry_once
#print axioms old_cancel
