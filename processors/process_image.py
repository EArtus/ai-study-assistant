from io import BytesIO
from PIL import Image
import pytesseract
from processors.enhancer import enhance_prompt
from models.avaliador_respostas_deepseek import AvaliadorRespostasDeepSeek

def process_image(image_file, ollama_model, hugging_model, clip_pipe, yolo_model):
    image = Image.open(BytesIO(image_file.read()))

    # OCR para detectar texto/documento na imagem
    text_ocr = pytesseract.image_to_string(image, lang='por+eng').strip()
    is_document = len(text_ocr) > 50  # Threshold simples para considerar texto significativo

    avaliador = AvaliadorRespostasDeepSeek()

    if is_document:
        prompt_ocr = enhance_prompt(f"Analise este texto extraído de uma imagem:\n{text_ocr}", 'text')
        resposta_ollama = ollama_model.generate(prompt_ocr)
        resposta_hf = hugging_model.generate(prompt_ocr)

        avaliacao = avaliador.avaliar(text_ocr, resposta_ollama['response'], resposta_hf['response'])

        return {
            'type': 'document_image',
            'texto_ocr': text_ocr,
            'resposta_ollama': resposta_ollama['response'],
            'resposta_huggingface': resposta_hf['response'],
            'melhor_resposta': avaliacao['melhor_resposta'],
            'justificativa': avaliacao['justificativa']
        }

    # Se não é documento, classifica a cena com CLIP
    clip_result = clip_pipe(image, candidate_labels=["documento", "texto", "natureza", "pessoa", "objeto", "tela", "foto"])

    # Detecta objetos com YOLO
    yolo_results = yolo_model(image)
    detections = []
    for result in yolo_results:
        for box in result.boxes:
            if float(box.conf[0]) > 0.25:
                detections.append({
                    'object': result.names[int(box.cls[0])],
                    'confidence': float(box.conf[0]),
                    'position': box.xyxy[0].tolist()
                })

    description_prompt = (
        f"Descreva esta imagem considerando:\n"
        f"Classificação: {clip_result}\n"
        f"Objetos detectados: {detections}\n"
        f"Texto OCR (se houver): {text_ocr if text_ocr else 'Nenhum texto encontrado'}"
    )
    prompt_descricao = enhance_prompt(description_prompt, 'image')

    resposta_ollama = ollama_model.generate(prompt_descricao)
    resposta_hf = hugging_model.generate(prompt_descricao)

    avaliacao = avaliador.avaliar(description_prompt, resposta_ollama['response'], resposta_hf['response'])

    return {
        'type': 'image',
        'classificacao': clip_result,
        'detections': detections,
        'texto_ocr': text_ocr,
        'resposta_ollama': resposta_ollama['response'],
        'resposta_huggingface': resposta_hf['response'],
        'melhor_resposta': avaliacao['melhor_resposta'],
        'justificativa': avaliacao['justificativa']
    }
