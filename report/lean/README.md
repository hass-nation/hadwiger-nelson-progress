# Lean proof of the combinatorial core

`Hadwiger.lean` proves that the Moser spindle has no proper 3-coloring.
It uses only Lean 4 core, not Mathlib. The seven vertices and the eleven
edges are listed explicitly. The proof follows the forcing argument:

1. The triangle P, Q, S uses all three colors.
2. R touches Q and S, so R must have the color of P.
3. The triangle P, Q', S' also uses all three colors.
4. R' touches Q' and S', so R' must also have the color of P.
5. R and R' are adjacent, so they cannot have the same color.

The file proves the graph fact only. It does not prove that the edges
have length one in the plane. The Python suite checks that geometric
part with exact arithmetic in Q(sqrt(3), sqrt(11)); see `hn/field.py`,
`hn/moser.py` and `hn/verify.py`.

## Run

Lean 4 is installed with `elan` at `~/.elan/bin/lean` (version 4.36.0
was used). From this folder:

```sh
./check.sh
```

The command prints nothing and exits 0 when the proof checks.
