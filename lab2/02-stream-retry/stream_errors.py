import os
import sys

try:
    from dotenv import load_dotenv
    from anthropic import Anthropic, NotFoundError, APIStatusError
except ImportError:
    sys.exit("SDK not installed - run: pip install anthropic python-dotenv")

load_dotenv()
client = Anthropic()

try:
    with client.messages.stream(
        model="fake-model",  # deliberately broken: we WANT the 404
        max_tokens=1024,
        messages=[{"role": "user", "content": "hi"}],
    ) as stream:
        for text_delta in stream.text_stream:
            print(text_delta, end="", flush=True)
except NotFoundError as err:
    print(f"[FATAL] Bad model - retrying won't help: {err.message}")
except APIStatusError as err:
    print(f"[HTTP {err.status_code}] Other API problem: {err.message}")
