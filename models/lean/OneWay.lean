namespace OneWay

structure Lamps where
  east : Bool
  south : Bool

inductive Step : Lamps → Lamps → Prop where
  | grantEast : Step ⟨false, false⟩ ⟨true, false⟩
  | grantSouth : Step ⟨false, false⟩ ⟨false, true⟩
  | clear (s : Lamps) : Step s ⟨false, false⟩

inductive Reachable : Lamps → Prop where
  | start : Reachable ⟨false, false⟩
  | next {s t : Lamps} : Reachable s → Step s t → Reachable t

def Safe (s : Lamps) : Prop := s.east = false ∨ s.south = false

theorem step_safe {s t : Lamps} (step : Step s t) : Safe t := by
  cases step <;> simp [Safe]

theorem no_conflicting_green {s : Lamps} (path : Reachable s) : Safe s := by
  cases path with
  | start => exact Or.inl rfl
  | next _ step => exact step_safe step

#print axioms no_conflicting_green

end OneWay
