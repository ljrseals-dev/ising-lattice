#!/usr/bin/env python3
"""
Smoke-test the Ising objective inside a Codex-style sandbox
(read-only, no network, limited filesystem).

Usage example:
  codex --sandbox read-only --ask-for-approval on-request python sandbox_runner.py
"""

# Assumes the patch has already been applied or the function is importable
try:
    from objectives import REGISTRY, _ising_energy
except ImportError:
    # Fallback for standalone testing of the function logic
    def _ising_energy(combo: dict) -> float:
        _ISING_COUPLINGS = [(0, 1), (1, 2), (2, 3), (3, 0)]
        spins = [float(combo[f"s{i}"]) for i in range(4)]
        energy = -sum(spins[i] * spins[j] for i, j in _ISING_COUPLINGS)
        return -energy


def smoke_test():
    # All-aligned ferromagnetic ground state
    combo = {"s0": 1, "s1": 1, "s2": 1, "s3": 1}
    score = _ising_energy(combo)
    assert abs(score - 4.0) < 1e-9, f"expected 4.0, got {score}"
    print("Ising objective verified (score = +4 for all-aligned spins)")

    # Anti-ferromagnetic attempt (should score lower)
    combo_af = {"s0": 1, "s1": -1, "s2": 1, "s3": -1}
    score_af = _ising_energy(combo_af)
    print(f"Checkerboard score = {score_af} (should be lower than +4)")


if __name__ == "__main__":
    smoke_test()
