import math
import tiktoken

def estimate_tokens(text: str) -> int:
    return math.ceil(len(text) / 4)

print(estimate_tokens("Hola, como estas"))

enc = tiktoken.get_encoding("cl100k_base")
print(f"a: {len(enc.encode("Hola, como estas"))}")

def request_cost(input_token, output_tokens, price_in, price_out):
    if input_token < 0 or output_tokens < 0:
        raise ValueError("Negative token")
    return round(price_in * (input_token / 1000000) + price_out * (output_tokens/ 1000000), 6)
print(request_cost(1_000_000, 0, 0.75, 3.75))

def monthly_cost(requests_per_day, avg_in, avg_out,
price_in, price_out, days=30) -> float:
     return requests_per_day * days * request_cost(avg_in, avg_out, price_in, price_out)
print(monthly_cost(1000, 2000, 500, 3.0, 15.0))

def fit_messages(messages:list[dict], max_tokens: int) -> list[dict]:
    total_count = sum(estimate_tokens(m["content"]) for m in messages)
    messages_c = messages.copy()
    i = 1
    while total_count > max_tokens and i < len(messages) - 1:
        total_count -= estimate_tokens(messages[i]["content"])
        messages_c.remove(messages[i])
        i += 1
    return messages_c
msgs = [
{"role": "system", "content": "s" * 40},
{"role": "user", "content": "a" * 80},
{"role": "assistant", "content": "b" * 80},
{"role": "user", "content": "c" * 40},
]

print(fit_messages([], 10))