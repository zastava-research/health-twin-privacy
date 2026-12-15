-- SPDX-License-Identifier: MIT
import Std

namespace TwoRequests

/-- All masses have the same unit. a,b,d are retained L, retained H and
    deleted confirmation masses. In particular W is more likely in L. -/
theorem parent_slack (a b d : Nat)
    (eligibility : 7*a ≤ 2*b) (cap : b ≤ 2*d) (low : d ≤ 2*a) :
    a ≤ d ∧ d ≤ b ∧ 3*(b-d) ≤ 7*(d-a) := by omega

/-- wD = N - d. A bin lower endpoint is p / q. -/
theorem slack_bin (a b d wD p q : Nat)
    (slack : 3*(b-d) ≤ 7*(d-a)) (bin : p*wD ≤ q*(b-d)) :
    3*(p*wD) ≤ 7*(q*(d-a)) := by
  have t := Nat.mul_le_mul_left q slack
  rw [Nat.mul_left_comm q 3, Nat.mul_left_comm q 7] at t
  omega

/-- wL,wD are withholding masses. l,e are WA masses.
    The local reverse cap implies the first linear cut. -/
theorem low_cut (wL wD l e p q : Nat) (pos : 0 < wD)
    (localCap : e*wL ≤ 2*l*wD)
    (bin : (7*q+3*p)*wD ≤ (7*q)*wL) :
    (7*q+3*p)*e ≤ (14*q)*l := by
  have t := Nat.mul_le_mul_left e bin
  rw [Nat.mul_left_comm e (7*q+3*p), Nat.mul_left_comm e (7*q)] at t
  have u := Nat.le_trans t (Nat.mul_le_mul_left (7*q) localCap)
  rw [← Nat.mul_assoc, ← Nat.mul_assoc, ← Nat.mul_assoc,
      show 7*q*2 = 14*q by omega] at u
  apply Classical.byContradiction
  intro bad
  exact (Nat.not_lt_of_le u) (Nat.mul_lt_mul_of_pos_right (Nat.lt_of_not_ge bad) pos)

/-- wH,wD are withholding masses. h,e are WA masses.
    r / q is one minus the lower endpoint of the bin. -/
theorem high_cut (wH wD h e r q : Nat) (pos : 0 < wD)
    (localCap : h*wD ≤ 2*e*wH) (bin : q*wH ≤ r*wD) :
    q*h ≤ 2*r*e := by
  have t := Nat.mul_le_mul_left q localCap
  rw [Nat.mul_left_comm q (2*e)] at t
  have u := Nat.le_trans t (Nat.mul_le_mul_left (2*e) bin)
  rw [← Nat.mul_assoc, ← Nat.mul_assoc, Nat.mul_right_comm 2 e r] at u
  apply Classical.byContradiction
  intro bad
  exact (Nat.not_lt_of_le u) (Nat.mul_lt_mul_of_pos_right (Nat.lt_of_not_ge bad) pos)

/-- If the external certificate establishes these rounded brackets, the
    gain is strictly between 0.18 and 0.62 percentage points. -/
theorem gain (raw summary unit : Nat) (pos : 0 < unit)
    (rl : 55587*unit ≤ 1000000*raw) (ru : 1000000*raw ≤ 56284*unit)
    (sl : 58134*unit ≤ 1000000*summary) (su : 1000000*summary ≤ 61736*unit) :
    18*unit < 10000*(summary-raw) ∧ 10000*(summary-raw) < 62*unit := by omega

end TwoRequests
