import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Logic.Relation
import Mathlib.Tactic.Linarith

/-! Finite refinement and cut graph lemmas for the recorded observable criterion. -/

namespace RecordedOutcomes

section Collision

variable {R : Type*} [Field R] [LinearOrder R] [IsStrictOrderedRing R]
variable {S T : Type*}

theorem collision_mono (t : Finset T) (p : T → R) (hn : ∀ i ∈ t, 0 ≤ p i) :
    (∑ i ∈ t, p i * p i) ≤ (∑ i ∈ t, p i) * (∑ i ∈ t, p i) := by
  rw [Finset.sum_mul]
  exact Finset.sum_le_sum fun i hi =>
    mul_le_mul_of_nonneg_left (Finset.single_le_sum hn hi) (hn i hi)

theorem collision_strict (t : Finset T) (p : T → R) (hn : ∀ i ∈ t, 0 ≤ p i)
    {i j : T} (hi : i ∈ t) (hj : j ∈ t) (hne : i ≠ j) (pi : 0 < p i) (pj : 0 < p j) :
    (∑ k ∈ t, p k * p k) < (∑ k ∈ t, p k) * (∑ k ∈ t, p k) := by
  classical
  rw [Finset.sum_mul]
  refine Finset.sum_lt_sum (fun k hk =>
    mul_le_mul_of_nonneg_left (Finset.single_le_sum hn hk) (hn k hk)) ?_
  refine ⟨i, hi, mul_lt_mul_of_pos_left ?_ pi⟩
  have h : 0 < ∑ k ∈ t.erase i, p k := Finset.sum_pos'
    (fun k hk => hn k (Finset.mem_of_mem_erase hk))
    ⟨j, Finset.mem_erase.mpr ⟨hne.symm, hj⟩, pj⟩
  rw [← Finset.sum_erase_add t p hi]
  exact lt_add_of_pos_left _ h

/-- A single split of positive weight strictly lowers the total collision probability. -/
theorem refinement_strict (s : Finset S) (t : Finset T) (p : S → T → R)
    (hn : ∀ a ∈ s, ∀ i ∈ t, 0 ≤ p a i)
    {a : S} (ha : a ∈ s) {i j : T} (hi : i ∈ t) (hj : j ∈ t)
    (hne : i ≠ j) (pi : 0 < p a i) (pj : 0 < p a j) :
    (∑ b ∈ s, ∑ k ∈ t, p b k * p b k) <
      ∑ b ∈ s, (∑ k ∈ t, p b k) * (∑ k ∈ t, p b k) :=
  Finset.sum_lt_sum (fun b hb => collision_mono t (p b) (hn b hb))
    ⟨a, ha, collision_strict t (p a) (hn a ha) hi hj hne pi pj⟩

end Collision

section Cuts

variable {S C X : Type*}

/-- The edges encode failure of local orthogonality on one of the two shores. -/
theorem separated_iff_label (edge : S → S → Prop)
    (symm : ∀ a b, edge a b → edge b a) (x y : S) :
    ¬ Relation.ReflTransGen edge x y ↔
      ∃ label : S → Prop, label x ∧ ¬ label y ∧ ∀ a b, edge a b → (label a ↔ label b) := by
  constructor
  · intro h
    refine ⟨Relation.ReflTransGen edge x, .refl, h, fun a b hab => ?_⟩
    exact ⟨fun r => r.tail hab, fun r => r.tail (symm a b hab)⟩
  · rintro ⟨label, hx, hy, respects⟩ path
    apply hy
    clear hy
    induction path with
    | refl => exact hx
    | tail _ e ih => exact (respects _ _ e).mp ih

/-- A nonconstant outcome on a fiber is witnessed by a pair of refined components. -/
theorem proper_refinement (old : X → C → S) (extra : X → Prop)
    (noFactor : ¬ ∃ label : (C → S) → Prop, ∀ x, extra x ↔ label (old x)) :
    ∃ x y, old x = old y ∧ extra x ∧ ¬ extra y := by
  classical
  by_contra h
  apply noFactor
  refine ⟨fun u => ∃ x, old x = u ∧ extra x, fun y => ⟨fun hy => ⟨y, rfl, hy⟩, ?_⟩⟩
  rintro ⟨x, eq, hx⟩
  exact of_not_not fun hy => h ⟨x, y, eq, hx, hy⟩

end Cuts

#print axioms collision_mono
#print axioms collision_strict
#print axioms refinement_strict
#print axioms separated_iff_label
#print axioms proper_refinement

end RecordedOutcomes

namespace RecordCuts

/-- Three events above the two-thirds threshold must occur together.
    The weights may be unnormalized. -/
theorem overlap {R : Type*} [Field R] [LinearOrder R] [IsStrictOrderedRing R]
    {ι : Type*} (s : Finset ι) (w : ι → R)
    (hw : ∀ x ∈ s, 0 ≤ w x) (A B C : ι → Prop)
    [DecidablePred A] [DecidablePred B] [DecidablePred C]
    (ha : 2 * (∑ x ∈ s, w x) < 3 * ∑ x ∈ s, if A x then w x else 0)
    (hb : 2 * (∑ x ∈ s, w x) < 3 * ∑ x ∈ s, if B x then w x else 0)
    (hc : 2 * (∑ x ∈ s, w x) < 3 * ∑ x ∈ s, if C x then w x else 0) :
    ∃ x ∈ s, A x ∧ B x ∧ C x := by
  by_contra h
  have bound :
      (∑ x ∈ s, ((if A x then w x else 0) + (if B x then w x else 0) +
        (if C x then w x else 0))) ≤ ∑ x ∈ s, 2 * w x := by
    apply Finset.sum_le_sum
    intro x hx
    have hneg : ¬(A x ∧ B x ∧ C x) := fun he => h ⟨x, hx, he⟩
    have hn := hw x hx
    split_ifs with a b c
    · exact (hneg ⟨a, b, c⟩).elim
    all_goals linarith
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum] at bound
  linarith

theorem free_cell : ∀ a b : Fin 3, ∃ c : Fin 3, c ≠ a ∧ c ≠ b := by decide

/-- A positive surprise S and mean captured surprise at least two thirds of
    S force probability at least one half above S / 3. -/
theorem surprise {R : Type*} [Field R] [LinearOrder R] [IsStrictOrderedRing R]
    (s mean p : R) (hs : 0 < s) (lo : 2 * s ≤ 3 * mean)
    (hi : 3 * mean ≤ s * (1 - p) + 3 * s * p) : 1 ≤ 2 * p := by
  apply le_of_mul_le_mul_left _ hs
  linarith

#print axioms overlap
#print axioms free_cell
#print axioms surprise

end RecordCuts
