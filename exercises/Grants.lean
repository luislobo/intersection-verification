structure Lamps where
  east : Bool
  south : Bool

def Safe (s : Lamps) : Prop := s.east = false ∨ s.south = false

-- Step before after lists all the ways to change the lamps.
inductive Step : Lamps → Lamps → Prop where
  | grantEast : Step ⟨false, false⟩ ⟨true, false⟩
  | grantSouth : Step ⟨false, false⟩ ⟨false, true⟩
  | clear (s : Lamps) : Step s ⟨false, false⟩

-- Replace skip. Which lamp is red after each possible step?
theorem step_safe {s t : Lamps} (step : Step s t) : Safe t := by
  skip
