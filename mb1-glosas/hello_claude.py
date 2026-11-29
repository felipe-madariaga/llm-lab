"""Day 1 of MB1: a single call to the Claude Messages API.

Goal: see the moving parts of one request before building the classifier.
- system prompt vs. user message
- the response object (content blocks, stop_reason)
- token usage and what it costs
- latency

Run from the repo root:
    python mb1-glosas/hello_claude.py
"""

import time

import anthropic
from dotenv import load_dotenv

# Reads ANTHROPIC_API_KEY from a local .env file into the environment.
# The key never appears in the code.
load_dotenv()

MODEL = "claude-haiku-5-5"

# USD per 1 million tokens for claude-haiku-5-5 (prompts under 100K tokens).
# Source: Anthropic pricing page. Check it again before trusting the cost numbers.
PRICE_INPUT_PER_MTOK = 0.10
PRICE_OUTPUT_PER_MTOK = 0.50

SYSTEM_PROMPT = (
    "You are an assistant that reads bank statement descriptions (glosas) "
    "from Chilean banks. Answer in Spanish, in one short sentence."
)

# A synthetic example: fictional bank, fictional counterparty.
GLOSA = "TRANSF A TERCEROS BCO AURORA 76.123.456-7 COMERCIAL LOS ANDES SPA $1.250.000"


def main() -> None:
    client = anthropic.Anthropic()  # picks up ANTHROPIC_API_KEY from the environment

    start = time.perf_counter()
    response = client.messages.create(
        model=MODEL,
        max_tokens=200,
        # Thinking costs output tokens. A one-sentence answer does not need it.
        thinking={"type": "disabled"},
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": f"¿Qué tipo de movimiento es esta glosa?\n\n{GLOSA}"},
        ],
    )
    latency_s = time.perf_counter() - start

    # response.content is a list of blocks; we only expect text here.
    for block in response.content:
        if block.type == "text":
            print("Respuesta:", block.text)

    usage = response.usage
    cost = (
        usage.input_tokens * PRICE_INPUT_PER_MTOK
        + usage.output_tokens * PRICE_OUTPUT_PER_MTOK
    ) / 1_000_000

    print()
    print(f"model:         {response.model}")
    print(f"stop_reason:   {response.stop_reason}")
    print(f"input_tokens:  {usage.input_tokens}")
    print(f"output_tokens: {usage.output_tokens}")
    print(f"cost_usd:      {cost:.6f}")
    print(f"latency_s:     {latency_s:.2f}")


if __name__ == "__main__":
    main()
