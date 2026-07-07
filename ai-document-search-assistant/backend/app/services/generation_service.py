from transformers import AutoModelForSeq2SeqLM, AutoTokenizer


class GenerationService:
    def __init__(self):
        model_name = "google/flan-t5-base"

        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

    def generate_answer(
        self,
        question: str,
        context: str,
    ) -> str:

        prompt = f"""
You are KnowFlow, an intelligent document assistant.

Answer ONLY using the information present in the context.

Context:
{context}

Question:
{question}

Answer:
"""

        inputs = self.tokenizer(
            prompt,
            return_tensors="pt",
            truncation=True,
            max_length=1024,
        )

        outputs = self.model.generate(
            **inputs,
            max_new_tokens=180,
            num_beams=4,
            temperature=0.0,
        )

        return self.tokenizer.decode(
            outputs[0],
            skip_special_tokens=True,
        )