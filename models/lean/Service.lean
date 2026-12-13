-- A local obligation. Progress between grants is checked separately by TLC.
inductive Road where
  | east
  | south

def following : Road → Road
  | .south => .east
  | .east => .south

theorem switches (road : Road) : following road ≠ road := by
  cases road <;> simp [following]

#print axioms switches
