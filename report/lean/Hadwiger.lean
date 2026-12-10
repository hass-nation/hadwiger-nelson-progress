/-!
# The Moser spindle has no proper 3-coloring

This file formalizes the combinatorial core of the lower bound in the
Hadwiger-Nelson essay.  It is self-contained: it needs only Lean 4 core,
not Mathlib.

The seven vertices are indexed 0 to 6:

  0 = P, 1 = Q, 2 = S, 3 = R,
  4 = Q', 5 = S', 6 = R'.

The eleven edges are the unit edges of the Moser spindle.  The theorem
`no_three_coloring` says that no map from the vertices to three colors
gives different colors to the two ends of every edge.

This is the combinatorial fact only.  The geometric part - that every
listed edge really has length one in the exact field Q(sqrt(3), sqrt(11)),
and that R and R' are one unit apart - is checked by the Python suite in
`hn/moser.py` and `hn/field.py`.  This file does not restate the
coordinates.
-/

/-- The adjacency table of the Moser spindle, in both directions. -/
def Adj (u v : Fin 7) : Bool :=
  match u.val, v.val with
  | 0, 1 | 1, 0 => true
  | 1, 3 | 3, 1 => true
  | 3, 2 | 2, 3 => true
  | 2, 0 | 0, 2 => true
  | 1, 2 | 2, 1 => true
  | 0, 4 | 4, 0 => true
  | 4, 6 | 6, 4 => true
  | 6, 5 | 5, 6 => true
  | 5, 0 | 0, 5 => true
  | 4, 5 | 5, 4 => true
  | 3, 6 | 6, 3 => true
  | _, _ => false

/-- A proper 3-coloring gives different colors to the two ends of every edge. -/
def Proper (c : Fin 7 → Fin 3) : Prop :=
  ∀ u v : Fin 7, Adj u v = true → c u ≠ c v

/--
If three colors `p`, `q`, `r` are pairwise different, and `x` differs
from `q` and `r`, then `x` must be `p`.  This is the only counting fact
needed: with exactly three colors, two exclusions leave one choice.
-/
theorem eq_third {p q r x : Fin 3} (hpq : p ≠ q) (hpr : p ≠ r) (hqr : q ≠ r)
    (hxq : x ≠ q) (hxr : x ≠ r) : x = p := by
  apply Fin.ext
  have hpq' : p.val ≠ q.val := fun h => hpq (Fin.ext h)
  have hpr' : p.val ≠ r.val := fun h => hpr (Fin.ext h)
  have hqr' : q.val ≠ r.val := fun h => hqr (Fin.ext h)
  have hxq' : x.val ≠ q.val := fun h => hxq (Fin.ext h)
  have hxr' : x.val ≠ r.val := fun h => hxr (Fin.ext h)
  have hp : p.val < 3 := p.isLt
  have hq : q.val < 3 := q.isLt
  have hr : r.val < 3 := r.isLt
  have hx : x.val < 3 := x.isLt
  omega

/-- The Moser spindle is not 3-colorable. -/
theorem no_three_coloring : ¬ ∃ c : Fin 7 → Fin 3, Proper c := by
  rintro ⟨c, hc⟩
  -- The triangle P, Q, S uses all three colors.
  have h01 : c 0 ≠ c 1 := hc 0 1 (by decide)
  have h02 : c 0 ≠ c 2 := hc 0 2 (by decide)
  have h12 : c 1 ≠ c 2 := hc 1 2 (by decide)
  -- R touches Q and S, so R must have the color of P.
  have h31 : c 3 ≠ c 1 := hc 3 1 (by decide)
  have h32 : c 3 ≠ c 2 := hc 3 2 (by decide)
  have h3 : c 3 = c 0 := eq_third h01 h02 h12 h31 h32
  -- The triangle P, Q', S' also uses all three colors.
  have h04 : c 0 ≠ c 4 := hc 0 4 (by decide)
  have h05 : c 0 ≠ c 5 := hc 0 5 (by decide)
  have h45 : c 4 ≠ c 5 := hc 4 5 (by decide)
  -- R' touches Q' and S', so R' must also have the color of P.
  have h64 : c 6 ≠ c 4 := hc 6 4 (by decide)
  have h65 : c 6 ≠ c 5 := hc 6 5 (by decide)
  have h6 : c 6 = c 0 := eq_third h04 h05 h45 h64 h65
  -- But R and R' are adjacent, so their colors must differ.
  have h36 : c 3 ≠ c 6 := hc 3 6 (by decide)
  exact h36 (h3.trans h6.symm)
