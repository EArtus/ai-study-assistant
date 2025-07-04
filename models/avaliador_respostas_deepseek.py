from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline
import torch
import json

class AvaliadorRespostasDeepSeek:
    def __init__(self):
        model_name = "google/flan-t5-base"

        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

        self.pipe = pipeline(
            "text2text-generation",
            model=self.model,
            tokenizer=self.tokenizer,
            device=0 if torch.cuda.is_available() else -1
        )

    def avaliar(self, pergunta, resposta1, resposta2):
        prompt = f"""
Compare as respostas 1 e 2 para a pergunta abaixo. Qual é melhor em clareza, completude e utilidade?

Pergunta: {pergunta}

Resposta 1: {resposta1}

Resposta 2: {resposta2}

Responda apenas com:
melhor_resposta: Resposta 1 ou Resposta 2
justificativa: Explique brevemente o motivo da escolha.
"""

        resultado = self.pipe(prompt, max_new_tokens=200, do_sample=False)[0]['generated_text'].strip()

        melhor = "Indefinido"
        justificativa = "Justificativa não fornecida."

        try:
            if "Resposta 1" in resultado:
                melhor = "Resposta 1"
            elif "Resposta 2" in resultado:
                melhor = "Resposta 2"

            if "justificativa:" in resultado.lower():
                partes = resultado.lower().split("justificativa:")
                justificativa = partes[1].strip().capitalize()

        except Exception:
            justificativa = resultado

        return {
            'melhor_resposta': melhor,
            'justificativa': justificativa
        }
