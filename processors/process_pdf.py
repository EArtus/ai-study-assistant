from io import BytesIO
from PyPDF2 import PdfReader
from processors.enhancer import enhance_prompt
from models.avaliador_respostas_deepseek import AvaliadorRespostasDeepSeek

def extract_text_from_pdf(file):
    try:
        reader = PdfReader(BytesIO(file.read()))
        return "\n".join([page.extract_text() for page in reader.pages if page.extract_text()])
    except Exception as e:
        raise Exception(f"Erro ao ler PDF: {str(e)}")

def process_pdf(pdf_file, ollama_model, hugging_model):
    texto_pdf = extract_text_from_pdf(pdf_file)
    prompt_enriquecido = enhance_prompt(texto_pdf, 'pdf')

    resposta_ollama = ollama_model.generate(prompt_enriquecido)
    resposta_hf = hugging_model.generate(prompt_enriquecido)

    avaliador = AvaliadorRespostasDeepSeek()
    avaliacao = avaliador.avaliar(texto_pdf, resposta_ollama['response'], resposta_hf['response'])

    return {
        'texto_extraido': texto_pdf,
        'resposta_ollama': resposta_ollama['response'],
        'resposta_huggingface': resposta_hf['response'],
        'melhor_resposta': avaliacao['melhor_resposta'],
        'justificativa': avaliacao['justificativa']
    }
