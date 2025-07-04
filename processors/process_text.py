from processors.enhancer import enhance_prompt
from models.avaliador_respostas_deepseek import AvaliadorRespostasDeepSeek

def process_text(user_prompt, ollama_model, hugging_model):
    # Enriquecer o prompt com instruções formais
    prompt_enriquecido = enhance_prompt(user_prompt, 'text')
    print("Prompt Enriquecido:", prompt_enriquecido)

    resposta_ollama = ollama_model.generate(prompt_enriquecido)
    print("Resposta OLLAMA:", resposta_ollama['response'])

    resposta_hf = hugging_model.generate(prompt_enriquecido)
    print("Resposta HF:", resposta_hf['response'])

    avaliador = AvaliadorRespostasDeepSeek()
    avaliacao = avaliador.avaliar(user_prompt, resposta_ollama['response'], resposta_hf['response'])
    print("Resultado Avaliador:", avaliacao)

    return {
        'resposta_ollama': resposta_ollama['response'],
        'resposta_huggingface': resposta_hf['response'],
        'melhor_resposta': avaliacao['melhor_resposta'],
        'similaridade': round(avaliacao.get('similaridade', 0.0), 3),
        'score_ollama': avaliacao.get('score_resposta1', 0.0),
        'score_huggingface': avaliacao.get('score_resposta2', 0.0)
    }
