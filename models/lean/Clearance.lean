namespace Clearance

inductive Move where
  | east | west | north | south | left
  deriving DecidableEq

inductive Group where
  | ew | ns | turn

def routes (twoWayNS : Bool) : Group → List Move
  | .ew => [.east, .west]
  | .ns => if twoWayNS then [.north, .south] else [.south]
  | .turn => if twoWayNS then [.left] else []

def following (twoWayNS : Bool) : Group → Group
  | .ew => .ns
  | .ns => if twoWayNS then .turn else .ew
  | .turn => .ew

def Compatible (a b : Move) : Prop :=
  a = b ∨
  (a = .east ∧ b = .west) ∨ (a = .west ∧ b = .east) ∨
  (a = .north ∧ b = .south) ∨ (a = .south ∧ b = .north)

structure State where
  group : Group
  draining : Bool
  inside : List Move

def initial : State := ⟨.ew, false, []⟩

def green (twoWayNS : Bool) (s : State) : List Move :=
  if s.draining then [] else routes twoWayNS s.group

inductive Step (twoWayNS : Bool) : State → State → Prop where
  | enter {g : Group} {xs : List Move} {m : Move}
      (greenForMove : m ∈ routes twoWayNS g) (outside : m ∉ xs) :
      Step twoWayNS ⟨g, false, xs⟩ ⟨g, false, m :: xs⟩
  | leave {g : Group} {d : Bool} {xs : List Move} {m : Move} (present : m ∈ xs) :
      Step twoWayNS ⟨g, d, xs⟩ ⟨g, d, xs.erase m⟩
  | close {g : Group} {xs : List Move} :
      Step twoWayNS ⟨g, false, xs⟩ ⟨g, true, xs⟩
  | advance {g : Group} : Step twoWayNS ⟨g, true, []⟩ ⟨following twoWayNS g, false, []⟩

inductive Reachable (twoWayNS : Bool) : State → Prop where
  | start : Reachable twoWayNS initial
  | next {s t : State} : Reachable twoWayNS s → Step twoWayNS s t → Reachable twoWayNS t

def InsideMatchesGroup (twoWayNS : Bool) (s : State) : Prop :=
  ∀ m ∈ s.inside, m ∈ routes twoWayNS s.group

theorem step_preserves_inside {twoWayNS : Bool} {s t : State}
    (prior : InsideMatchesGroup twoWayNS s) (step : Step twoWayNS s t) :
    InsideMatchesGroup twoWayNS t := by
  cases step with
  | enter greenForMove _ =>
      intro m inside
      simp only [List.mem_cons] at inside
      rcases inside with same | before
      · exact same ▸ greenForMove
      · exact prior m before
  | leave _ =>
      intro m inside
      exact prior m (List.mem_of_mem_erase inside)
  | close => exact prior
  | advance => simp [InsideMatchesGroup]

theorem reachable_inside {twoWayNS : Bool} {s : State} (path : Reachable twoWayNS s) :
    InsideMatchesGroup twoWayNS s := by
  induction path with
  | start => simp [InsideMatchesGroup, initial]
  | next _ step prior => exact step_preserves_inside prior step

theorem routes_compatible {twoWayNS : Bool} {g : Group} {a b : Move}
    (first : a ∈ routes twoWayNS g) (second : b ∈ routes twoWayNS g) :
    Compatible a b := by
  cases twoWayNS <;> cases g <;> cases a <;> cases b <;>
    simp_all [routes, Compatible]

def Safe (twoWayNS : Bool) (s : State) : Prop :=
  ∀ a ∈ green twoWayNS s ++ s.inside,
    ∀ b ∈ green twoWayNS s ++ s.inside, Compatible a b

theorem active_matches_group {twoWayNS : Bool} {s : State} {m : Move}
    (insideMatches : InsideMatchesGroup twoWayNS s)
    (active : m ∈ green twoWayNS s ++ s.inside) : m ∈ routes twoWayNS s.group := by
  rcases List.mem_append.mp active with permitted | inside
  · unfold green at permitted
    split at permitted
    · simp at permitted
    · exact permitted
  · exact insideMatches m inside

theorem no_conflicting_traffic {twoWayNS : Bool} {s : State} (path : Reachable twoWayNS s) :
    Safe twoWayNS s := by
  have inside := reachable_inside path
  intro a activeA b activeB
  exact routes_compatible (active_matches_group inside activeA)
    (active_matches_group inside activeB)

theorem mixed_safe {s : State} (path : Reachable false s) : Safe false s :=
  no_conflicting_traffic path

theorem two_way_safe {s : State} (path : Reachable true s) : Safe true s :=
  no_conflicting_traffic path

#print axioms mixed_safe
#print axioms two_way_safe

end Clearance
