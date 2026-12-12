# Moser spindle certificate

`certificate.json` is a small, machine-readable proof that the
Moser spindle needs four colors. It holds the seven points, the eleven
unit edges, a proper four-coloring, and the two tips.

In a source checkout the file is `output/certificate.json`. The published
report has it beside this page.

The checker `verify_certificate.py` uses only the Python standard
library. It does not import the `hn` package. It proves these facts
from the JSON alone:

- the seven points are distinct;
- the eleven edges all have exact length 1;
- these eleven edges are the complete set of unit pairs;
- the four-coloring is proper;
- no proper three-coloring exists;
- the two tips R and R' are exactly one unit apart.

A graph with these properties cannot be colored with three colors. So
the plane needs at least four colors.

## Run the checker

From the published report folder:

```sh
python3 verify_certificate.py
```

From a source checkout:

```sh
python3 verify_certificate.py output/certificate.json
```

The path is optional. The checker uses `output/certificate.json` when it
exists. Otherwise it uses `certificate.json` beside the script. The
checker prints one `PASS` or `FAIL` line per check, then
`VERDICT: ALL CHECKS PASSED` or `VERDICT: FAILED`. It exits with status
0 only when every check passes.

## Format

The top level is a JSON object:

```json
{
  "format": "hadwiger-nelson-moser-v1",
  "basis": ["1", "sqrt3", "sqrt11", "sqrt33"],
  "colors": 4,
  "vertices": [
    {
      "label": "P",
      "x": {"num": [0, 0, 0, 0], "den": 1},
      "y": {"num": [0, 0, 0, 0], "den": 1}
    }
  ],
  "edges": [[0, 1]],
  "coloring": [0, 1, 2, 3, 0, 1, 2],
  "tips": [3, 6]
}
```

Each coordinate is an element

```text
(a + b*sqrt(3) + c*sqrt(11) + d*sqrt(33)) / den
```

with integers `a`, `b`, `c`, `d` in `num` and a positive integer `den`.
The basis order is fixed. The checker rejects any other basis or format
name.

`edges` holds the eleven pairs of vertex indices. Each pair is sorted.
`coloring` holds one color per vertex, in the same order as `vertices`.
`tips` holds the two vertex indices labeled `R` and `R'`.

## What the certificate does not prove

The certificate proves that this seven-point graph is 4-chromatic. It
does not prove that the points came from the Moser construction. That
link is checked by the project tests, which compare the certificate to
`hn.moser.build_moser_spindle()`.

The checker trusts the JSON data. It re-checks the arithmetic and the
coloring, but it cannot check that the file was not edited. A changed
coordinate or edge makes a check fail, so a wrong file does not pass.

## Regenerate it

This needs a source checkout. The published report does not include
`demo.py` or the `hn` package.

The demo writes the certificate:

```sh
python3 demo.py
```

To write it from Python:

```python
from hn.certificate import write_certificate

write_certificate("output/certificate.json")
```
