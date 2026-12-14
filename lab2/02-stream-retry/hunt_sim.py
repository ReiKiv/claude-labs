import time

class SimulatedRateLimitError(Exception):
    """Test double: behaves like RateLimitError but needs no real HTTP response."""

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)

MAX_ATTEMPTS = 5       # give up after 5 tries
FAIL_UNTIL = 4         # the fake server fails attempts 1, 2, 3; recovers on 4

def fake_api_call(attempt: int) -> str:
    """Simulate an API endpoint that rate-limits us at first, then recovers."""
    if attempt < FAIL_UNTIL:
        raise SimulatedRateLimitError(f"429 rate limited (simulated), attempt {attempt}")
    return "OK - server recovered"

def main() -> None:
    """Retry loop with exponential backoff, printed in slow motion."""
    wait_seconds = 0.5
    for attempt in range(1, MAX_ATTEMPTS + 1):
        stamp = time.strftime("%H:%M:%S")
        try:
            result = fake_api_call(attempt)
            print(f"{stamp} | #{attempt} SUCCESS: {result}")
            break  # mission complete, stop retrying
        except SimulatedRateLimitError as err:
            print(f"{stamp} | #{attempt} rate limited - waiting {wait_seconds:.1f}s "
                  f"before retrying ({err.message})")
            time.sleep(wait_seconds)
            wait_seconds *= 2  # exponential backoff: each wait doubles
    else:
        print(f"Gave up after {MAX_ATTEMPTS} attempts - server never recovered")

if __name__ == "__main__":
    main()
