# Brute Genius Ising Solver

Solve a small 4-spin Ising model ground-state problem using the **Brute Genius** MCP server  
(from [ljrseals-dev/redesigned-fiesta](https://github.com/ljrseals-dev/redesigned-fiesta)).

Brute Genius performs exhaustive combinatorial search by enumerating the full Cartesian product  
of a discrete search space, scoring every combination against a named objective, and returning  
the best results.

## Key Points

- Brute Genius is **registry-only** for objectives — you cannot pass a Python function directly.
- The Ising Hamiltonian must be registered under a name (here: `ising_energy`).
- Safety caps (max combinations, cost ceiling) are enforced before any plan is returned.
- The objective returns **−E** because Brute Genius maximises the score.

## Files

| File | Description |
|------|-------------|
| `objectives_ising_patch.py` | Drop-in code to add the Ising objective to `objectives.py` |
| `solve_ising_mcp.py` | Full MCP client driver (plan → launch → status → results) |
| `mini_ising.py` | Minimal one-shot version |
| `sandbox_runner.py` | Optional smoke-test for Codex sandbox isolation |

## Prerequisites

1. Clone / have the Brute Genius repository available (`redesigned-fiesta`).
2. Apply the Ising objective patch to its `objectives.py`.
3. Start the Brute Genius MCP server (`server.py`).
4. Run one of the client scripts from the same environment that can import the live server.

## 1. Register the Ising Objective

Append the contents of `objectives_ising_patch.py` to the end of `objectives.py` in the Brute Genius repo.

After the patch:

```python
from objectives import REGISTRY
print("ising_energy" in REGISTRY)  # True
```

## 2. Run the Full Solver

```bash
# From the Brute Genius directory (after patching objectives.py)
python path/to/solve_ising_mcp.py
```

Expected top results (ferromagnetic ground states):

```
1. {'s0': 1, 's1': 1, 's2': 1, 's3': 1}   score=+4   E=-4
2. {'s0': -1, 's1': -1, 's2': -1, 's3': -1}   score=+4   E=-4
```

Ground-state energy: **E_min = −4**.

## 3. Minimal Version

```bash
python mini_ising.py
```

## Model Details

- 4 spins on a 2D square lattice with periodic boundary conditions.
- Couplings: J = 1 between nearest neighbours.
- Edges used: (0,1), (1,2), (2,3), (3,0)  (or equivalent cycle).
- Search space size: 2⁴ = 16 configurations (tiny, safe under cost limits).

## License

MIT (or match the parent Brute Genius / redesigned-fiesta license).
