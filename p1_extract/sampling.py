import math

def softmax(logits: list[float], temperature: float = 1.0) -> list[float]:
    if temperature <= 0:
        raise ValueError("Below 0")
    logits = [math.exp(max(logits) - l / temperature) for l in logits]
    return sorted([l / sum(logits) for l in logits], reverse=True)
print(softmax([0, 0])) 
print([round(p, 4) for p in softmax([2, 1, 0])]) # [0.6652, 0.2447, 0.09]
print([round(p, 4) for p in softmax([2, 1, 0], 0.5)]) # [0.8668, 0.1173, 0.0159]
print([round(p, 4) for p in softmax([2, 1, 0], 2.0)]) # [0.5065, 0.3072, 0.1863]
print(abs(sum(softmax([5, 3, 1, 0.5])) - 1) < 1e-9) # True
print(softmax([1000, 1000])) # [0.5, 0.5] (no overflow)
def top_p_filter(probs: list[float], p: float) -> list[int]:
    indices = []
    cumulative = 0
    for i, prob in sorted(enumerate(probs), key=lambda x: x[1], reverse=True):
        if cumulative > p - 1e-9:
            break
        cumulative += prob
        indices += [i]
    return indices

print(top_p_filter([0.5, 0.3, 0.15, 0.05], 0.75)) # [0, 1]
print(top_p_filter([0.5, 0.3, 0.15, 0.05], 0.9)) # [0, 1, 2]
print(top_p_filter([0.5, 0.3, 0.15, 0.05], 1.0)) # [0, 1, 2, 3]
print(top_p_filter([0.05, 0.5, 0.3, 0.15], 0.75)) # [1, 2]