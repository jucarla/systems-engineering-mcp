import asyncio
import sys
from contextlib import asynccontextmanager

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


@asynccontextmanager
async def session(project=None):
    args = ["-m", "se_mcp.server", "--mode", "learning"]
    if project:
        args.extend(["--project", str(project)])
    async with (
        stdio_client(
            StdioServerParameters(command=sys.executable, args=args)
        ) as streams,
        ClientSession(*streams) as client,
    ):
        await client.initialize()
        yield client


async def invoke(c, tool, **params):
    reply = await c.call_tool(tool, params)
    assert not reply.isError, reply
    return reply.structuredContent


async def exercise(tmp):
    async with session() as c:
        assert len((await c.list_tools()).tools) == 3
        prompt = await c.get_prompt("engineering_review", {"task": "Improve search"})
        assert "learning" in prompt.messages[0].content.text
        review = await invoke(
            c,
            "recommend_methods",
            task="Move retrieval to wiki",
            signals=["migration", "ai_behavior"],
        )
        assert review["rigor"] == "detailed" and "measurement" in review["study"]
        assert "example" in await invoke(c, "get_method", name="validation")
        assert (
            await c.call_tool(
                "recommend_methods", {"task": "x", "signals": ["invalid"]}
            )
        ).isError
        report = await invoke(
            c,
            "check_verification_coverage",
            requirements=[{"id": "A", "criterion": "Find a page"}],
            checks=[],
        )
        assert len(report["gaps"]) == 2
    async with session(tmp) as c:
        assert len((await c.list_tools()).tools) == 5
        args = {
            "topic": "Retrieval",
            "kind": "lesson",
            "statement": "Measure deep links",
            "rationale": "Top-level checks miss them",
        }
        assert (await c.call_tool("record_insight", args)).isError
        for _ in range(2):
            assert (await invoke(c, "record_insight", **args, evidence="trial-1"))[
                "id"
            ] == 1
    async with session(tmp) as c:
        assert (
            len((await invoke(c, "find_insights", query="retrieval"))["records"]) == 1
        )
    other = tmp / "other"
    other.mkdir()
    async with session(other) as c:
        assert not (await invoke(c, "find_insights"))["records"]
        assert not (other / ".se-mcp").exists()


def test_protocol(tmp_path):
    asyncio.run(asyncio.wait_for(exercise(tmp_path), timeout=40))
