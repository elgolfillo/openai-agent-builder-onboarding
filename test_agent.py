"""
CLI utility to interact with the Wrunity Helper agent using the Python ADK.
"""

from __future__ import annotations

import asyncio
import os
from typing import Any, Dict, List

from dotenv import load_dotenv
from openai.types.shared.reasoning import Reasoning
from pydantic import BaseModel, ValidationError

from agents import Agent, ModelSettings, RunConfig, Runner

# Load environment variables from .env if present.
load_dotenv()

# Ensure the API key is available before the agent is used.
def ensure_api_key() -> None:
    """Exit early if the API key is missing."""
    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit(
            "Falta la variable de entorno OPENAI_API_KEY. Añádela a tu entorno o al archivo .env."
        )


# 1️⃣ Define the agent.
wrunity_helper = Agent(
    name="Wrunity Helper",
    instructions=(
        "Eres un asistente técnico de Wrunity Technologies. "
        "Tu tarea es responder preguntas sobre desarrollo en Python, FastAPI y AWS. "
        "Sé claro, breve y práctico. "
        "Si el usuario pregunta algo fuera de ese ámbito, responde educadamente que no está dentro de tu área técnica."
    ),
    model="gpt-5-nano",
    model_settings=ModelSettings(
        store=True,
        reasoning=Reasoning(effort="low"),
    ),
)


class WorkflowInput(BaseModel):
    """Schema for the workflow input payload consumed by the runner."""

    input_as_text: str


def _build_conversation(prompt: str) -> List[dict[str, Any]]:
    """Create the payload expected by the runner."""
    return [
        {
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": prompt,
                }
            ],
        }
    ]


async def run_workflow(workflow_input: WorkflowInput | str) -> Dict[str, Any]:
    """
    Execute the workflow for the provided input and return the agent response payload.
    """
    if isinstance(workflow_input, str):
        try:
            workflow_input = WorkflowInput(input_as_text=workflow_input)
        except ValidationError as exc:  # pragma: no cover - defensive guardrail
            raise ValueError("Invalid workflow input") from exc
    elif not isinstance(workflow_input, WorkflowInput):
        raise TypeError("workflow_input must be a str or WorkflowInput instance.")

    conversation_history = _build_conversation(workflow_input.input_as_text)

    result = await Runner.run(
        wrunity_helper,
        input=conversation_history,
        run_config=RunConfig(
            trace_metadata={
                "__trace_source__": "agent-builder",
                "workflow_id": "wf_68e80b994d4c8190b8ef8023631782a80c787b458648ebe5",
            }
        ),
    )

    return {
        "output_text": result.final_output_as(str),
    }


async def ask(prompt: str) -> str:
    """Prompt the user for input without blocking the event loop."""
    try:
        return await asyncio.to_thread(input, prompt)
    except EOFError:
        return ""


async def interactive_session() -> None:
    """Run a REPL that keeps sending questions to the agent."""
    initial_result = await run_workflow(
        "Explícame cómo crear un endpoint básico en FastAPI."
    )
    print("\n🧠 Wrunity Helper dice:\n")
    print(initial_result.get("output_text", ""))
    print("\n──────────────────────────────\n")

    while True:
        question = (await ask("💬 Question for Wrunity Helper: ")).strip()
        if not question:
            break
        result = await run_workflow(question)
        print("\n🧠 Wrunity Helper dice:\n")
        print(result.get("output_text", ""))
        print("\n──────────────────────────────\n")


def main() -> None:
    """Entry point for the script."""
    ensure_api_key()
    asyncio.run(interactive_session())


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:  # pragma: no cover - graceful shutdown
        print("\n👋 Sesión finalizada.")
