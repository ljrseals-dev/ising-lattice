#!/usr/bin/env python3
"""
Solve a small Ising model using Brute Genius MCP tools.

Requires:
  - Brute Genius server (server.py) available in the same Python path
  - objectives.py already patched with ising_energy
"""

import asyncio
from fastmcp import Client
from server import mcp, _plans  # live server instance and plan store


async def main() -> None:
    # Clear any stale plans (optional, for repeat runs)
    _plans.clear()

    async with Client(mcp) as client:
        # 1. Define the 4-spin search space: each spin ∈ {-1, +1}
        space = {
            "s0": [-1, 1],
            "s1": [-1, 1],
            "s2": [-1, 1],
            "s3": [-1, 1],
        }

        # 2. Plan the exhaustive search
        plan = await client.call_tool(
            "brute_genius_plan",
            {
                "space": space,
                "objective": "ising_energy",
                "max_cost_usd": 1.0,
                "chip": "cpu",
                "nodes": 1,
            },
        )
        plan_data = plan.data
        plan_id = plan_data["plan_id"]
        print(f"Plan created: {plan_id}")
        print(f"  combinations : {plan_data.get('total_combinations')}")
        print(f"  est. cost    : ${plan_data.get('estimated_cost_usd', 0):.4f}")

        # 3. Launch — Brute Genius enumerates and scores every combo
        launch = await client.call_tool(
            "brute_genius_launch", {"plan_id": plan_id}
        )
        print(f"\nLaunch result: {launch.data}")

        # 4. Poll status until done
        while True:
            status = await client.call_tool(
                "brute_genius_status", {"plan_id": plan_id}
            )
            state = status.data.get("state")
            if state == "done":
                print(f"\nFinal status: {status.data}")
                break
            await asyncio.sleep(0.2)

        # 5. Retrieve the top results
        results = await client.call_tool(
            "brute_genius_results", {"plan_id": plan_id, "top_k": 5}
        )
        ranked = results.data

        print("\nTop 5 spin configurations (highest score = lowest energy):")
        for rank, item in enumerate(ranked, start=1):
            combo = item["combo"]
            score = item["score"]
            energy = -score  # because objective = −E
            spins = " ".join(f"{k}={v:+d}" for k, v in combo.items())
            print(f"  {rank}. {spins}   score={score:+.0f}   E={energy:+.0f}")

        best = ranked[0]
        print("\nGround state:")
        print(f"  spins : {best['combo']}")
        print(f"  E_min : {-best['score']:+.0f}")


if __name__ == "__main__":
    asyncio.run(main())
