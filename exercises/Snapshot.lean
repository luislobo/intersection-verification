-- A lamp is green when its field is true. East comes first.
structure Lamps where
  east : Bool
  south : Bool

def Safe (s : Lamps) : Prop := s.east = false ∨ s.south = false

-- Read the goal, then replace skip with a proof that at least one lamp is red.
theorem east_only_safe : Safe ⟨true, false⟩ := by
  skip
