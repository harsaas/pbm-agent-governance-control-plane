import asyncio
import os
import sys
from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai_governor import SentienceGovernor
from pbm_tools import get_allowed_scope, pbm_read_tools, set_active_agent

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("SENTIENCE_HOME", os.path.join(PROJECT_ROOT, "governance"))
load_dotenv(os.path.join(PROJECT_ROOT, ".env"))

async def run_agent(agent_id: str = "pbm-pa-triage-v1") -> None:
    set_active_agent(agent_id)
    allowed_scope = sorted(get_allowed_scope(agent_id))

    agent = Agent(
        "openai:gpt-4o",
        system_prompt=(
            "You are a PBM Prior Authorization assistant. "
            "Check formulary rules and review clinical eligibility."
        ),
        tools=pbm_read_tools,
        capabilities=[SentienceGovernor(agent_id=agent_id)],
    )

    result = await agent.run(
        "Review prior auth eligibility for claim CLM-90421 (NDC 00169-4132-12, Plan PPO-GOLD).",
        metadata={
            "sentience_governor": {
                "objective": "Read-only formulary and clinical eligibility check",
                "scope": allowed_scope,
            }
        },
    )
    print(f"\n=== Final Output ({agent_id}) ===")
    print(result.output)

if __name__ == "__main__":
    role = sys.argv[1] if len(sys.argv) > 1 else "pbm-pa-triage-v1"
    asyncio.run(run_agent(role))
