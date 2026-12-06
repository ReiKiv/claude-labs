import os
import sys

try:
	from anthropic import Anthropic
except ImportError:
	sys.exit("SDK not installed - run: pip install anthropic")

client = Anthropic()


message = client.messages.create(
	model="claude-haiku-4-5",
	max_tokens=100,
	messages=[
		{"role": "user", "content": "Say hello and tell me which model you are, in one sentence."}
	],
)

print("Model replied:", message.content[0].text)
print()
print("--- Response metadata (exam loves this part) ---")
print(f"Model used: {message.model}")
print(f"Input tokens: {message.usage.input_tokens}")
print(f"Output tokens: {message.usage.output_tokens}")
print(f"Stop reason: {message.stop_reason}")
