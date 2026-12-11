import time
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()          # reads ANTHROPIC_API_KEY from .env
client = Anthropic()

MODEL = "claude-haiku-5-5"   # a small, cheap model while learning
PRICE_PER_MILLION = {"input": 0.10, "output": 0.50}  # fill in from the pricing page


def triage(prompt: str,) -> str:
    start = time.perf_counter()
    response = client.messages.create(
        model=MODEL,
        max_tokens=4096,
        messages=[{"role": "user", "content": prompt}],
    )
    usage = response.usage
    cost = (usage.input_tokens * PRICE_PER_MILLION["input"]
            + usage.output_tokens * PRICE_PER_MILLION["output"]) / 1_000_000
    print(f"in={usage.input_tokens} out={usage.output_tokens} "
          f"cost=${cost:.4f} time={time.perf_counter() - start:.1f}s "
          f"stop={response.stop_reason}")

    if response.stop_reason == "max_tokens":
        print("WARNING: reply was cut off - raise max_tokens")

    text = "".join(block.text for block in response.content if block.type == "text")
    return text or "(no text in reply - only thinking blocks)"