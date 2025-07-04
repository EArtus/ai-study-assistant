from transformers import pipeline, AutoTokenizer

class HuggingFaceModel:
    def __init__(self, model_name="google/flan-t5-large", device=-1):
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.generator = pipeline(
            "text2text-generation",
            model=model_name,
            tokenizer=self.tokenizer,
            device=device
        )

    def generate(self, prompt, max_length=256, num_return_sequences=1):
        max_input_length = 200  

        inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=max_input_length)
        truncated_prompt = self.tokenizer.decode(inputs['input_ids'][0], skip_special_tokens=True)

        results = self.generator(
            truncated_prompt,
            max_length=max_length,
            num_return_sequences=num_return_sequences,
            do_sample=True,
            temperature=0.7,
            top_p=0.9,
            top_k=50,
            early_stopping=True
        )

        if results and len(results) > 0:
            text = results[0]['generated_text']
            return {"response": text.strip()}
        else:
            return {"response": ""}
