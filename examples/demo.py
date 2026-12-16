"""Launch a real server and print a short local review, without an LLM."""

import asyncio
import json
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def demo():
    params = StdioServerParameters(
        command=sys.executable, args=["-m", "se_mcp.server", "--mode", "learning"]
    )
    async with stdio_client(params) as io, ClientSession(*io) as session:
        await session.initialize()
        for name, args in [
            (
                "recommend_methods",
                {
                    "task": "Remove a beta badge",
                    "signals": ["cosmetic"],
                    "mode": "standard",
                },
            ),
            (
                "recommend_methods",
                {
                    "task": "Show a fresh integration status",
                    "signals": ["integration", "user_workflow"],
                    "hypothesis": "A successful setup check still reflects current availability.",
                },
            ),
            ("get_method", {"name": "validation"}),
            (
                "check_verification_coverage",
                {
                    "requirements": [
                        {
                            "id": "R1",
                            "criterion": "Show failed status after a failed live check.",
                        }
                    ],
                    "checks": [
                        {
                            "requirement_id": "R1",
                            "kind": "verification",
                            "method": "Simulate an expired login",
                            "result": "passed",
                            "evidence": "Illustrative fixture only",
                        },
                        {
                            "requirement_id": "R1",
                            "kind": "validation",
                            "method": "Observe a user recovering the connection",
                        },
                    ],
                },
            ),
        ]:
            reply = await session.call_tool(name, args)
            if reply.isError:
                raise RuntimeError(reply.content)
            print(
                name, json.dumps(reply.structuredContent, indent=2, ensure_ascii=False)
            )


if __name__ == "__main__":
    asyncio.run(demo())
