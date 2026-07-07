from transformers import AutoModelForSeq2SeqLM, AutoTokenizer


class GenerationService:

    def __init__(self):

        model_name = "google/flan-t5-base"

        print("Loading FLAN-T5 Model...")

        self.tokenizer = AutoTokenizer.from_pretrained(model_name)

        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

        print("Model Loaded Successfully.")

    def generate_answer(
        self,
        question: str,
        context: str,
    ) -> str:

        prompt = f"""
You are KnowFlow, an AI Document Search Assistant.

Your job is to answer the user's question ONLY using the provided context.

Rules:

- Read the question carefully.
- Understand what the user is asking.
- Answer in natural English.
- If the user asks "What is", provide a definition.
- If the user asks "Why", explain the purpose.
- If the user asks "How", explain the process.
- If the user asks "Applications", "Advantages", "Features" or "Uses",
  explain them clearly.
- Do NOT copy random sentences.
- Combine information when necessary.
- Do NOT mention filenames.
- Do NOT use knowledge outside the context.

If the answer is not available in the context, reply exactly:

No relevant information was found in the uploaded documents.

----------------------------

Context

{context}

----------------------------

Question

{question}

----------------------------

Generate a complete answer in 2 to 5 sentences.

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
            max_new_tokens=150,
            min_new_tokens=30,
            num_beams=5,
            early_stopping=True,
            repetition_penalty=1.2,
            no_repeat_ngram_size=3,
            length_penalty=1.0,
        )

        answer = self.tokenizer.decode(
            outputs[0],
            skip_special_tokens=True,
        ).strip()

        # If the model returns something unusable,
        # let the caller decide how to fall back.
        if len(answer.split()) < 5:
            return ""

        return answer