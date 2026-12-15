-- SPDX-License-Identifier: MIT
import Std

/- A signed cut has equal total positive and negative magnitudes after a
   conditional-probability denominator is cleared. Each entry holds its
   magnitude and its weighted residual. All rationals can share a denominator. -/
namespace ScenarioEdges

abbrev Block := List (Int × Int)
def mass (a : Block) : Int := (a.map Prod.fst).sum
def guardSum (a : Block) : Int := (a.map Prod.snd).sum

private theorem oneAgainst (p : Int × Int) (ns : Block)
    (pairs : ∀ n ∈ ns, n.1*p.2 + p.1*n.2 ≤ 0) :
    mass ns*p.2 + p.1*guardSum ns ≤ 0 := by
  induction ns with
  | nil => simp [mass, guardSum]
  | cons n ns ih =>
    have head := pairs n (by simp)
    have tail := ih (fun x hx => pairs x (by simp [hx]))
    simp only [mass, guardSum, List.map_cons, List.sum_cons, Int.add_mul, Int.mul_add] at *
    omega

theorem crossingPairs (ps ns : Block)
    (pairs : ∀ p ∈ ps, ∀ n ∈ ns, n.1*p.2 + p.1*n.2 ≤ 0) :
    mass ns*guardSum ps + mass ps*guardSum ns ≤ 0 := by
  induction ps with
  | nil => simp [mass, guardSum]
  | cons p ps ih =>
    have head := oneAgainst p ns (pairs p (by simp))
    have tail := ih (fun x hx => pairs x (by simp [hx]))
    simp only [mass, guardSum, List.map_cons, List.sum_cons, Int.add_mul, Int.mul_add] at *
    omega

/-- Cross-pair safety and safety on the zero slice imply safety of the
    whole mixture. Input magnitudes in this step include their mixture weights. -/
theorem balancedSlice (ps ns : Block) (neutral : Int) (zeroOK : neutral ≤ 0)
    (balanced : mass ns = mass ps) (positive : 0 < mass ps)
    (pairs : ∀ p ∈ ps, ∀ n ∈ ns, n.1*p.2 + p.1*n.2 ≤ 0) :
    guardSum ps + guardSum ns + neutral ≤ 0 := by
  have bound := crossingPairs ps ns pairs
  rw [balanced, ← Int.mul_add] at bound
  by_cases pos : 0 < guardSum ps + guardSum ns
  · have := Int.mul_pos positive pos
    omega
  · omega

/-- A violating mixture with no violating neutral atom has a violating cross pair. -/
theorem crossingWitness (ps ns : Block) (neutral : Int) (zeroOK : neutral ≤ 0)
    (balanced : mass ns = mass ps) (positive : 0 < mass ps)
    (bad : 0 < guardSum ps + guardSum ns + neutral) :
    ∃ p ∈ ps, ∃ n ∈ ns, 0 < n.1*p.2 + p.1*n.2 := by
  apply Classical.byContradiction
  intro absent
  have pairs : ∀ p ∈ ps, ∀ n ∈ ns, n.1*p.2+p.1*n.2 ≤ 0 := by
    intro p hp n hn
    by_cases h : 0 < n.1*p.2+p.1*n.2
    · exact False.elim (absent ⟨p,hp,n,hn,h⟩)
    · omega
  have := balancedSlice ps ns neutral zeroOK balanced positive pairs
  omega

/-- A positive first-half coordinate lies beyond the conditional fine cap:
    the cleared guard has sign t*(1-2*t). -/
theorem lowerHole (a n : Int) (positive : 0 < a) (half : 2*a < n) :
    0 < a*(n-2*a) := Int.mul_pos positive (by omega)

/-- The upper half violates the reverse withholding cap. -/
theorem upperHole (a n : Int) (half : n < 2*a) (less : a < n) :
    0 < (n-a)*(2*a-n) := Int.mul_pos (by omega) (by omega)

theorem scalarSafeNecessity (a n : Int) (lo : 0 ≤ a) (hi : a ≤ n)
    (fine : a*(n-2*a) ≤ 0) (hold : (n-a)*(2*a-n) ≤ 0) :
    a = 0 ∨ 2*a = n ∨ a = n := by
  by_cases a = 0
  · exact Or.inl (by assumption)
  by_cases a = n
  · exact Or.inr (Or.inr (by assumption))
  by_cases 2*a < n
  · have := lowerHole a n (by omega) (by omega)
    omega
  by_cases n < 2*a
  · have := upperHole a n (by omega) (by omega)
    omega
  omega

/-- Constant world ratios on both branches of a binary prefix force either
    equal world rates or state-independent rates. Denominator-free form. -/
theorem proportionalBoth (n r₀ r₁ d₀ d₁ : Int) (nn : n ≠ 0)
    (yes : r₀*d₁ = r₁*d₀)
    (no : (n-r₀)*(n-d₁) = (n-r₁)*(n-d₀)) :
    (r₀=d₀ ∧ r₁=d₁) ∨ (r₀=r₁ ∧ d₀=d₁) := by
  have h : n*(r₀+d₁) = n*(r₁+d₀) := by
    simp only [Int.sub_mul, Int.mul_sub, Int.mul_comm r₀ n, Int.mul_comm r₁ n] at no
    simp only [Int.mul_add]
    omega
  have sums := Int.eq_of_mul_eq_mul_left nn h
  have sub : r₁ = r₀+d₁-d₀ := by omega
  rw [sub] at yes
  have z : (r₀-d₀)*(d₁-d₀)=0 := by
    simp only [Int.sub_mul, Int.add_mul, Int.mul_sub, Int.mul_comm d₁ d₀] at *
    omega
  rcases Int.mul_eq_zero.mp z with a | b
  · left; omega
  · right; omega

/-- Opposed truth caps force service at most c in each stratum/world when
    both first-round branches must have a constant likelihood ratio. -/
theorem balanceCostBound (n c r₀ r₁ d₀ d₁ : Int) (nn : n ≠ 0)
    (lowKeep : r₀ ≤ c) (lowDrop : d₁ ≤ c) (yes : r₀*d₁ = r₁*d₀)
    (no : (n-r₀)*(n-d₁) = (n-r₁)*(n-d₀)) :
    r₀+r₁+d₀+d₁ ≤ 4*c := by
  rcases proportionalBoth n r₀ r₁ d₀ d₁ nn yes no with h | h <;> omega

/-- Strict two-sided odds for positive branch masses with the same denominator. -/
def strictTwo (r d : Nat) : Bool := decide (r < 2*d ∧ d < 2*r)

/-- Direct transcript probabilities of the full-support two-stage construction.
    The units are 1/(192*n), with t=a/n. The two conditional checks use
    cross-multiplication. All six leaf or prefix masses are positive for n>0. -/
def smoothStrict (a n : Nat) : Bool :=
  let rStop := 139*(n-a)+94*a
  let dStop := 94*(n-a)+139*a
  let rHold := 49*(n-a)+4*a
  let dHold := 94*(n-a)+4*a
  let rFine := 4*(n-a)+94*a
  let dFine := 4*(n-a)+49*a
  let r := rHold+rFine
  let d := dHold+dFine
  strictTwo rStop dStop && strictTwo r d && strictTwo rHold dHold &&
    strictTwo rFine dFine && strictTwo (rHold*d) (dHold*r) &&
    strictTwo (rFine*d) (dFine*r)

theorem safeCenters :
    smoothStrict 0 4 = true ∧ smoothStrict 2 4 = true ∧
    smoothStrict 4 4 = true := by decide

/-- At one quarter fine exceeds the ordinary, weak cap. At three quarters
    the reverse bound on holding fails. The inputs have no zero leaf masses. -/
theorem strictSeparators :
    (2*(4*3+49)*(53*3+98) < (4*3+94)*(98*3+53)) ∧
    (2*(49+4*3)*(98+53*3) < (94+4*3)*(53+98*3)) := by decide

/-- For eligible-issue rate t/n at p in [1/5,3/4], the low confirmation
    and high withholding guards already upper-bound the nominal decision score
    (t+2*q)/(4*n) by 9/22. Both bind at (t,q,n)=(10,4,11). -/
theorem widerBandDecisionLimit (t q n : Nat)
    (low : 5*q ≤ 2*t) (high : 3*t ≤ 2*n+2*q) :
    11*(t+2*q) ≤ 18*n := by omega

private theorem squareSum (a b : Int) : 4*(a*b) ≤ (a+b)*(a+b) := by
  have sq : 0 ≤ (a-b)*(a-b) := by
    by_cases h : 0 ≤ a-b
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_comm b a] at sq
  simp only [Int.add_mul, Int.mul_add, Int.mul_comm b a]
  omega

/-- On an edge with endpoint residuals -a,-b and middle coefficient m>0,
    this is the actual discriminant test used by the independent verifier.
    x,y are the two unnormalised nonnegative mixture weights. -/
theorem edgeDiscriminant (a b m : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) (hm : 0 < m) :
    (∀ x y : Int, 0 ≤ x → 0 ≤ y → m*x*y ≤ a*x*x+b*y*y) ↔ m*m ≤ 4*(a*b) := by
  constructor
  · intro all
    by_cases za : a=0
    · subst a
      have h := all (b+1) m (by omega) (by omega)
      simp only [Int.mul_add, Int.add_mul, Int.mul_one, Int.zero_mul, Int.zero_add] at h
      have eq : m*b*m = b*m*m := by ac_rfl
      have pos := Int.mul_pos hm hm
      simp only [Int.zero_mul, Int.mul_zero]
      omega
    · have h := all m (2*a) (by omega) (by omega)
      have e₁ : m*m*(2*a) = 2*(a*(m*m)) := by ac_rfl
      have e₂ : a*m*m = a*(m*m) := by ac_rfl
      have e₃ : b*(2*a)*(2*a) = a*(4*(a*b)) := by
        change b*(2*a)*(2*a) = a*((2*2)*(a*b))
        ac_rfl
      rw [e₁,e₂,e₃] at h
      by_cases good : m*m ≤ 4*(a*b)
      · exact good
      · have := Int.mul_lt_mul_of_pos_left (show 4*(a*b)<m*m by omega) (show 0<a by omega)
        omega
  · intro guard x y hx hy
    have xy := Int.mul_nonneg hx hy
    have nonneg := Int.add_nonneg (Int.mul_nonneg (Int.mul_nonneg ha hx) hx)
                                  (Int.mul_nonneg (Int.mul_nonneg hb hy) hy)
    have bound : (m*x*y)*(m*x*y) ≤ (a*x*x+b*y*y)*(a*x*x+b*y*y) := calc
      _ = (m*m)*((x*y)*(x*y)) := by ac_rfl
      _ ≤ (4*(a*b))*((x*y)*(x*y)) := Int.mul_le_mul_of_nonneg_right guard (Int.mul_nonneg xy xy)
      _ = 4*((a*x*x)*(b*y*y)) := by ac_rfl
      _ ≤ _ := squareSum _ _
    by_cases good : m*x*y ≤ a*x*x+b*y*y
    · exact good
    · have := Int.mul_self_lt_mul_self nonneg (show a*x*x+b*y*y < m*x*y by omega)
      omega

/-- Clear the common denominator n of the two band endpoints and the belief x/n.
    After removing its positive slope, the fine guard at any cap greater than one
    has this sign polynomial. -/
theorem prescribedGuard (n x lo hi : Int) :
    (n+x)*(2*n-x) - (2*n*n+lo*hi+(n-lo-hi)*x) = (x-lo)*(hi-x) := by
  have first : n*(2*n) = 2*(n*n) := by ac_rfl
  have cross : x*(2*n) = 2*(n*x) := by ac_rfl
  simp only [Int.add_mul, Int.sub_mul, Int.mul_sub]
  rw [first, cross, Int.mul_comm x hi]
  simp only [Int.mul_assoc]
  omega

theorem insidePrescribedBand (n x lo hi : Int) (ordered : lo ≤ hi) :
    0 < (n+x)*(2*n-x) - (2*n*n+lo*hi+(n-lo-hi)*x) ↔ lo < x ∧ x < hi := by
  rw [prescribedGuard]
  constructor
  · intro bad
    by_cases left : lo < x
    · by_cases right : x < hi
      · exact ⟨left,right⟩
      · have := Int.mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ x-lo by omega) (show hi-x ≤ 0 by omega)
        omega
    · have := Int.mul_nonpos_of_nonpos_of_nonneg (show x-lo ≤ 0 by omega) (show 0 ≤ hi-x by omega)
      omega
  · rintro ⟨left,right⟩
    exact Int.mul_pos (by omega) (by omega)

/-- Complete rotated cone lift, including a nonpositive middle coefficient and
    either endpoint slack equal to zero. Rational data use a common denominator. -/
theorem rotatedEdge (a c m : Int) :
    (∀ x y : Int, 0 ≤ x → 0 ≤ y → m*x*y ≤ a*x*x+c*y*y) ↔
    0 ≤ a ∧ 0 ≤ c ∧ ∃ s : Int, 0 ≤ s ∧ m ≤ s ∧ s*s ≤ 4*(a*c) := by
  constructor
  · intro guard
    have ha := guard 1 0 (by decide) (by decide)
    have hc := guard 0 1 (by decide) (by decide)
    simp at ha hc
    refine ⟨ha,hc,?_⟩
    by_cases hm : 0 < m
    · exact ⟨m,by omega,by omega,(edgeDiscriminant a c m ha hc hm).mp guard⟩
    · have h := Int.mul_nonneg ha hc
      exact ⟨0,by decide,by omega,by omega⟩
  · rintro ⟨ha,hc,s,hs,hm,cone⟩ x y hx hy
    have mono : m*x*y ≤ s*x*y :=
      Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right hm hx) hy
    by_cases pos : 0 < s
    · exact Int.le_trans mono (((edgeDiscriminant a c s ha hc pos).mpr cone) x y hx hy)
    · have zero : s = 0 := by omega
      rw [zero] at mono
      have h := Int.add_nonneg (Int.mul_nonneg (Int.mul_nonneg ha hx) hx)
                               (Int.mul_nonneg (Int.mul_nonneg hc hy) hy)
      simp at mono
      omega

/-- Every finite union of disjoint transcript leaves inherits the deletion-side
    likelihood bound. The event may include an affirmative reply at any time. -/
theorem eventBound (rows : List (Nat × Nat)) (b : Nat)
    (cap : ∀ p ∈ rows, p.2 ≤ b*p.1) :
    (rows.map Prod.snd).sum ≤ b*(rows.map Prod.fst).sum := by
  induction rows with
  | nil => simp
  | cons p tail ih =>
    have head := cap p (by simp)
    have rest := ih (fun q hq => cap q (by simp [hq]))
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    omega

/-- On the registered binary decision workload, a low-law rate <= 1/4 bounds
    deletion at 1/2. For a known true/false state the truth cap is n or zero. -/
theorem affirmativeCeiling (n low del ret truth : Nat)
    (lowLaw : 4*low ≤ n) (eventCap : del ≤ 2*low) (truthful : ret ≤ truth) :
    2*(ret+del) ≤ 2*truth+n := by omega

/-- In normalized worlds, a forward cumulative child bound and reverse
    cumulative parent bound imply an incremental bound equal to their product. -/
theorem cumulativeImpliesNext (rc dc rh dh childCap parentCap : Nat)
    (child : rc ≤ childCap*dc) (parent : dh ≤ parentCap*rh) :
    rc*dh ≤ (childCap*parentCap)*(dc*rh) := by
  calc
    rc*dh ≤ (childCap*dc)*(parentCap*rh) := Nat.mul_le_mul child parent
    _ = _ := by ac_rfl

end ScenarioEdges
