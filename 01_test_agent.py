# 🧠 Wrunity Helper Agent (Python version)
# Author: Jing Guan Chong
# Description: Example agent built with OpenAI Agents SDK (ADK)

from agents import Agent, ModelSettings, Runner, RunConfig
from openai.types.shared.reasoning import Reasoning
from pydantic import BaseModel
import asyncio
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# 1️⃣ Define the Agent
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
        reasoning=Reasoning(effort="low")
    )
)


# 2️⃣ Define input schema
class WorkflowInput(BaseModel):
    input_as_text: str


# 3️⃣ Define the main workflow
async def run_workflow(workflow_input: WorkflowInput):
    workflow = workflow_input.model_dump()

    conversation_history = [
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": workflow["input_as_text"]}
            ],
        }
    ]

    wrunity_helper_result_temp = await Runner.run(
        wrunity_helper,
        input=conversation_history,
        run_config=RunConfig(
            trace_metadata={
                "__trace_source__": "agent-builder",
                "workflow_id": "wf_68e80b994d4c8190b8ef8023631782a80c787b458648ebe5",
            }
        ),
    )

    result = wrunity_helper_result_temp.final_output_as(str)
    print("\n🧠 Wrunity Helper dice:\n")
    print(result)


# 4️⃣ Entry point
if __name__ == "__main__":
    asyncio.run(
        run_workflow(
            WorkflowInput(
                input_as_text="Explícame cómo crear un endpoint básico en FastAPI."
            )
        )
    )