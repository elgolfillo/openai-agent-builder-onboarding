"""
Discord bot entry point for the Wrunity Helper agent.
"""

from __future__ import annotations

import logging
import os

import discord
from discord.ext import commands
from dotenv import load_dotenv
from pydantic import ValidationError

from test_agent import WorkflowInput, ensure_api_key, run_workflow

# Load environment variables from .env so tokens are available.
load_dotenv()


def ensure_discord_token() -> str:
    """Exit early if the Discord token is missing."""
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise SystemExit(
            "Falta la variable de entorno DISCORD_TOKEN. Añádela a tu entorno o al archivo .env."
        )
    return token


intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


# The Discord API expects the callback to be async.
@bot.event
async def on_ready() -> None:
    user = bot.user
    if user is not None:
        print(f"✅ Logged in as {user} (ID: {user.id})")


@bot.command(name="ask")
async def ask_command(ctx: commands.Context, *, question: str | None = None) -> None:
    """Handle the !ask command by forwarding the question to the agent."""
    question = (question or "").strip()
    if not question:
        await ctx.reply(
            "Por favor, proporciona una pregunta. Usa `!ask <tu pregunta>`.",
            mention_author=False,
        )
        return

    async with ctx.typing():
        try:
            workflow_input = WorkflowInput(input_as_text=question)
            result = await run_workflow(workflow_input)
        except ValidationError:
            await ctx.reply(
                "La pregunta no es válida. Inténtalo de nuevo con un texto diferente.",
                mention_author=False,
            )
            return
        except Exception:  # pragma: no cover - defensive guardrail
            logging.exception("Error while executing run_workflow for Discord bot.")
            await ctx.reply(
                "Lo siento, se produjo un error al consultar el agente.",
                mention_author=False,
            )
            return

    if isinstance(result, dict):
        response = result.get("output_text", "")
    elif isinstance(result, str):
        response = result
    else:  # pragma: no cover - defensive guardrail
        logging.warning("Unexpected workflow result type: %s", type(result))
        response = str(result)

    response = response.strip() or "Sin respuesta del agente."
    await ctx.reply(response, mention_author=False)


def main() -> None:
    """Start the Discord bot."""
    ensure_api_key()
    token = ensure_discord_token()
    bot.run(token)


if __name__ == "__main__":
    main()
