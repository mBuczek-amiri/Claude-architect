import os
import sys
import asyncio
from pathlib import Path
from dotenv import load_dotenv
import json
from anthropic import AsyncAnthropic, DefaultAioHttpClient

load_dotenv(Path(__file__).parent.parent / ".env")
sys.stdout.reconfigure(encoding="utf-8")  # emoji in replies crash the cp1252 Windows console

def tool_magic_eyeball(question):
  import random
  return random.choice(["Yes", "No", "Ask again later"])

tools = [
  {
    "name":"magic_eyeball",
    "description": "When the user asks a yes or no fortune telling question call this function",
    "input_schema": {
      "type": "object",
      "properties": {
        "question": {"type": "string"}
      },
      "required": ["question"]
    }
  }
]

model = "claude-haiku-4-5-20251001"

async def create(client, messages):
  return await client.messages.create(
      model=model,
      max_tokens=1024,
      tools=tools,
      messages=messages,
  )

async def main() -> None:
  async with AsyncAnthropic(
      api_key=os.environ.get("ANTHROPIC_API_KEY"),
      http_client=DefaultAioHttpClient(),
  ) as client:
    user_message = "Hey Claude, will i be married till 2030?"
    messages = [{"role": "user", "content": user_message}]
    response = await create(client, messages)
    print('original:')
    print(json.dumps(response.model_dump(), indent=2))

    # Loop driven by stop_reason: keep going while Claude asks for tools
    while response.stop_reason == "tool_use":
      tool_results = []
      for block in response.content:
        if block.type == "tool_use":
          print(f"tool_use: {block.name}({block.input})")
          result = tool_magic_eyeball(**block.input)
          tool_results.append(
              {"type": "tool_result", "tool_use_id": block.id, "content": result}
          )
      messages += [
          {"role": "assistant", "content": response.content},
          {"role": "user", "content": tool_results},
      ]
      response = await create(client, messages)
      print('follow up:')
      print(json.dumps(response.model_dump(), indent=2))

    print(f"final stop_reason: {response.stop_reason}")
    print("".join(b.text for b in response.content if b.type == "text"))

asyncio.run(main())