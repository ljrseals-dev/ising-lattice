#!/usr/bin/env python3
"""Minimal Ising solver via Brute Genius MCP."""

import asyncio
from fastmcp import Client
from server import mcp


async def solve():
    space = {f"s{i}": [-1, 1] for i in range(4)}
    async with Client(mcp) as c:
        p = await c.call_tool(
            "brute_genius_plan",
            {
                "space": space,
                "objective": "ising_energy",
                "max_cost_usd": 1.0,
            },
        )
        pid = p.data["plan_id"]
        await c.call_tool("brute_genius_launch", {"plan_id": pid})
        r = await c.call_tool(
            "brute_genius_results", {"plan_id": pid, "top_k": 1}
        )
        print(r.data[0])  # {'combo': {...}, 'score': 4.0}


if __name__ == "__main__":
    asyncio.run(solve())
