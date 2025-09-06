from litellm import completion
from config import PROVIDER_MODEL as MODEL

# def rewrite(text, style):
#     styles = {
#         "formal":"formal, business‑appropriate",
#         "casual":"friendly, conversational",
#         "technical":"precise technical writing",
#         "marketing":"persuasive, benefits‑led"
#     }
#     r = completion(
#         model=MODEL,
#         messages=[
#             {"role":"system","content":f"Rewrite in {styles.get(style,'clear and concise')} style while preserving meaning."},
#             {"role":"user","content":text}
#         ],
#         temperature=1.6, max_tokens=150,
#     )
#     return r.choices[0].message["content"].strip()

# if __name__ == "__main__":
#     print(rewrite("Our new update improves performance and UX.", "formal"))

def rewrite(text, style):
    styles = {
        "formal":"formal, business‑appropriate",
        "casual":"friendly, conversational",
        "technical":"precise technical writing",
        "marketing":"persuasive, benefits‑led"
    }
    r = completion(
        model=MODEL,
        messages=[
            {"role":"system","content":f"Rewrite in {styles.get(style,'clear and concise')} style while preserving meaning."},
            {"role":"user","content":text}
        ],
        temperature=1.6, max_tokens=150,
    )
    return r.choices[0].message["content"].strip()

if __name__ == "__main__":
    print(rewrite("I sit infront of screen for 24/7", "technical"))