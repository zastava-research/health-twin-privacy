-- SPDX-License-Identifier: MIT
import Std

namespace LateChoice

/- T,F,norm are expected counts scaled by a common denominator.
   D is the sum of deleted confirmation rates multiplied by 16 and
   the same denominator. The worst-index score is at most
   (4*T + F + D) / (32*n*norm). -/

theorem required_selectivity (T F D : Nat)
    (low : D ≤ 2*(4*T + F)) (high : 14*(T+F) ≤ 2*D) :
    5*F ≤ T := by omega

theorem raw_bound (T F D norm : Nat)
    (low : D ≤ 2*(4*T + F)) (high : 14*(T+F) ≤ 2*D)
    (support : 2*T ≤ norm + 2*F) :
    8*(4*T + F + D) ≤ 63*norm := by omega

theorem summary_bound (T F D norm : Nat)
    (low : D ≤ 2*(4*T + F)) (high : 14*(T+F) ≤ 2*D)
    (support : 2*T ≤ norm + 4*F) :
    2*(4*T + F + D) ≤ 21*norm := by omega

/-- At TV radius 1/200 the shifted rates cost 32/200 = 4/25 per hit.
    E,D use the same units as above with E the shifted low rate. -/
theorem robust_raw_bound (T F D E norm : Nat)
    (shift : 25*E = 96*T + 25*F)
    (low : D ≤ 2*E) (high : 354*T + 350*F ≤ 50*D)
    (support : 2*T ≤ norm + 2*F) :
    4*(E+D) ≤ 27*norm := by omega

/-- g^2 = a/b. Combining the two cumulative caps rules out a
    confirmation as soon as the earlier evidence crosses the threshold. -/
theorem cutoff (T F a b : Nat)
    (past : 8*b < 7*a)
    (ratio : 14*a*(T+F) ≤ 4*b*(4*T+F)) :
    T = 0 ∧ F = 0 := by
  apply Classical.byContradiction
  intro positive
  have nonzero : 0 < T+F := by omega
  have impossible := Nat.mul_lt_mul_of_pos_right (show 16*b < 14*a by omega) nonzero
  have smaller := Nat.mul_le_mul_left (4*b) (show 4*T+F ≤ 4*(T+F) by omega)
  rw [← Nat.mul_assoc] at smaller
  have fact : 4*b*4 = 16*b := by omega
  rw [fact] at smaller
  exact (Nat.not_le_of_lt impossible) (Nat.le_trans ratio smaller)

/-- Decoder cards are four-bit masks. Sum hits minus twice false
    selections over the sixteen equally likely earlier inputs. -/
def cardScore (card x : Nat) : Int :=
  ((List.range 4).map fun i =>
    if card.testBit i then (if x.testBit i then (1 : Int) else -2) else 0).sum

def scores : List (List Int) :=
  (List.range 16).map fun card => (List.range 16).map (cardScore card)

-- Pointwise max lets the encoder choose the better card on every input.
set_option maxHeartbeats 2000000 in
set_option maxRecDepth 4096 in
theorem four_flag_decoder_bound :
    (scores.all fun u => scores.all fun v =>
      decide ((List.zipWith max u v).sum ≤ 8)) = true := by decide

/-- Conditional independence in the two benchmark scenarios gives
    49 * low <= 4 * high for AA. The common deletion row rules AA out. -/
theorem no_double_confirmation (low high deleted : Nat)
    (eligibility : 49*low ≤ 4*high)
    (low_cap : deleted ≤ 2*low) (high_cap : high ≤ 2*deleted) :
    low = 0 ∧ high = 0 ∧ deleted = 0 := by omega

end LateChoice
