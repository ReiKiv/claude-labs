import os
import sys

try:
    from dotenv import load_dotenv
    from anthropic import Anthropic
except ImportError:
    sys.exit("SDK not installed - run: pip install anthropic python-dotenv")

load_dotenv()          # pour .env into the environment FIRST
client = Anthropic()   # THEN build the client - it sees the key

# streaming: assemble the answer piece by piece
full_reply_parts = []

with client.messages.stream(
    model="claude-haiku-4-5",   # same as lab1, proven working
    max_tokens=1024,
    messages=[{"role": "user", "content": "Explain streaming in one sentence."}],
) as stream:
    for text_delta in stream.text_stream:
        print(text_delta, end="", flush=True)  # print pieces AS they arrive
        full_reply_parts.append(text_delta)    # collect for the full answer

print()
print("Model replied:", "".join(full_reply_parts))
