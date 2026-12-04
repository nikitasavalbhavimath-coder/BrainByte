from groq import Groq
import os

# GROQ CLIENT
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_quiz(text, difficulty):

    prompt = f"""

You are Brain Byte AI.

Generate 5 {difficulty} multiple choice quiz questions
from the given content.

RULES:
- Create important conceptual MCQs
- Each question must have 4 options
- Mention correct answer clearly
- Keep questions educational
- Avoid repeated questions
- Keep options realistic
- Use only provided content
- Do not hallucinate

FORMAT:

Q: Question here

A. Option
B. Option
C. Option
D. Option

ANSWER: Correct Option

CONTENT:
{text[:4000]}

"""

    default_model = os.getenv("GROQ_MODEL", "qwen/qwen3.8-27b")
    fallback_models = [default_model, "qwen/qwen3.6-27b", "openai/gpt-oss-120b", "groq/compound"]
    
    # Remove duplicates while preserving order
    seen = set()
    models_to_try = [m for m in fallback_models if not (m in seen or seen.add(m))]

    last_exception = None
    for model_name in models_to_try:
        try:
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            last_exception = e
            continue
            
    raise last_exception