# LLM (Large Language Model)

> Short me: LLM ek bada neural network hai jo bahut saare text pe train hota hai aur agla word predict karna seekhta hai.

## Kya hai?
LLM (jaise GPT, Claude, Llama) **Transformer** architecture pe bane hote hain. Ye text ko tokens me todte hain aur context ke basis pe agla token predict karte hain.

## Important Terms

| Term | Matlab |
|------|--------|
| Token | Text ka chhota hissa (word ya subword) |
| Context window | Ek baar me model kitna text dekh sakta hai |
| Temperature | Randomness control (0 = fixed, 1 = creative) |
| Embedding | Text ka number/vector form |
| Fine-tuning | Pre-trained model ko apne data pe aur train karna |

## Kaise kaam karta hai

```mermaid
flowchart LR
    A[Input Text] --> B[Tokenizer]
    B --> C[Transformer]
    C --> D[Next Token Prediction]
    D --> E[Output Text]
```

## Example (Python)

```python
from anthropic import Anthropic

client = Anthropic()

response = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=200,
    messages=[{"role": "user", "content": "LLM kya hota hai?"}],
)

print(response.content[0].text)
```

## Yaad rakhne wali baatein
- LLM sochta nahi, **pattern predict** karta hai
- Hallucination ho sakta hai, isliye facts verify karo
- Context window se zyada text yaad nahi rakh sakta
- RAG se external data ke saath answer de sakte hain

## Interview Questions
- [ ] LLM aur traditional ML model me kya difference hai?
- [ ] Tokenization kya hai?
- [ ] Hallucination kya hai aur kaise kam karein?
- [ ] RAG vs Fine-tuning me kya choose karoge?
- [x] Temperature kya karta hai?

## Resources
- [Attention Is All You Need (paper)](https://arxiv.org/abs/1706.03762)
- [Anthropic Docs](https://docs.anthropic.com)

---
*Last updated: Nov 2026*