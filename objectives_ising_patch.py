# ── Ising objective (append to objectives.py) ────────────────────────────────
# 2D square lattice with 4 spins (s0–s3) and periodic boundary conditions.
# Couplings are J=1 between nearest neighbours.
# Brute Genius maximises the objective, so we return −E.
# Ground state: all spins aligned → E = −4, score = +4.

_ISING_COUPLINGS = [(0, 1), (1, 2), (2, 3), (3, 0)]  # cycle / square with PBC


def _ising_energy(combo: dict) -> float:
    """Negative Ising energy. Higher score = lower energy."""
    spins = [float(combo[f"s{i}"]) for i in range(4)]
    energy = -sum(spins[i] * spins[j] for i, j in _ISING_COUPLINGS)
    return -energy  # maximise −E ⇔ minimise E


# Register so brute_genius_plan accepts objective="ising_energy"
REGISTRY["ising_energy"] = _ising_energy
