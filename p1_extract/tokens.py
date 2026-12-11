import math
import tiktoken

def estimate_tokens(text: str) -> int:
    return math.ceil(len(text) / 4)

print(estimate_tokens("a" * 400))

enc = tiktoken.get_encoding("cl100k_base")
print(len(enc.encode("a" * 400)))
print(f"a: {len(enc.encode("abcde"))}")
