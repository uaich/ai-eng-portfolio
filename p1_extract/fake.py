class FakeLLM:
    def __init__(self, replies):
        self.replies = replies
        self.calls = 0
        self.prompts = []
    def complete(self, prompt, system=None, **kw) -> str:
        if len(self.replies) == 0:
            raise RuntimeError("Out of replies")
        self.prompts.append(prompt)
        self.calls += 1
        return self.replies.pop(0)
f = FakeLLM(["a", "b"])
print(f.complete("hi")) # "a"
print(f.complete("yo", system="s")) # "b"
print(f.calls) # 2
print(f.prompts) # ["hi", "yo"]
print(FakeLLM([]).calls) # 0