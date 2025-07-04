from flask import Flask, render_template, request, jsonify
from io import BytesIO
from PIL import Image
import torch
import pytesseract
from itertools import cycle

from models.modelo_ollama import OllamaModel
from processors.process_text import process_text
from processors.process_pdf import process_pdf
from processors.process_image import process_image
from processors.enhancer import enhance_prompt
from transformers import pipeline
from ultralytics import YOLO

app = Flask(__name__)

YOLO_MODEL_PATH = "yolov8n.pt"

modelo_llama3 = OllamaModel(model_name="llama3")
modelo_mistral = OllamaModel(model_name="mistral")
model_iterator = cycle([modelo_llama3, modelo_mistral])

clip_pipe = pipeline("zero-shot-image-classification",
                     model="openai/clip-vit-base-patch32",
                     device=0 if torch.cuda.is_available() else -1)
yolo_model = YOLO(YOLO_MODEL_PATH)

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    modality = request.form.get('modality')
    user_prompt = request.form.get('prompt', '')

    try:
        modelo1 = next(model_iterator)
        modelo2 = next(model_iterator)

        if modality == 'text':
            resultado = process_text(user_prompt, modelo1, modelo2)
            return jsonify({'type': 'text', **resultado})

        elif modality == 'pdf' and 'file' in request.files:
            pdf_file = request.files['file']
            resultado = process_pdf(pdf_file, modelo1, modelo2)
            return jsonify({'type': 'pdf', **resultado})

        elif modality == 'image' and 'file' in request.files:
            image_file = request.files['file']

            try:
                Image.open(image_file).verify()
                image_file.seek(0)
            except Exception:
                return jsonify({'error': 'Arquivo não é uma imagem válida'}), 400

            resultado = process_image(image_file, modelo1, modelo2, clip_pipe, yolo_model)
            return jsonify(resultado)

        else:
            return jsonify({'error': 'Modalidade inválida ou arquivo não enviado'}), 400

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
