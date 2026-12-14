import os
import sys
import time

try:
    from dotenv import load_dotenv
    from anthropic import Anthropic, RateLimitError, APIStatusError
except ImportError:
    sys.exit("SDK not installed - run: pip install anthropic python-dotenv")

load_dotenv()

client = Anthropic(max_retries=4)  # let the SDK absorb the 429s with backoff

for attempt in range(1, 41):
    stamp = time.strftime("%H:%M:%S")
    try:
        # tiny request: minimize tokens, maximize speed
        response = client.messages.create(
            model="claude-haiku-4-5",
            max_tokens=10,
            messages=[{"role": "user", "content": "hi"}],
        )
        print(f"{stamp} | #{attempt:02d} OK (input={response.usage.input_tokens}, "
              f"output={response.usage.output_tokens})")
    except RateLimitError:
        # only reached if ALL retries failed - the SDK fought hard first
        print(f"{stamp} | #{attempt:02d} RATE LIMITED even after retries - hunt succeeded!")
    except APIStatusError as err:
        print(f"{stamp} | #{attempt:02d} other error HTTP {err.status_code}: {err.message}")
    # NOTE: no sleep on purpose - we WANT to anger the rate limiter
