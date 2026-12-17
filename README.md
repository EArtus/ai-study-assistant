# Assistente estudantil com IA

Protótipo web em Python que reúne processamento de textos, PDFs e imagens para apoiar estudos e experimentação com modelos locais.

## Arquitetura
- Flask: interface HTTP e formulário web.
- Ollama: modelos Llama 3 e Mistral.
- PyPDF2: extração de texto de PDFs.
- YOLOv8, CLIP, Pillow e Tesseract: processamento de imagens e OCR.
- `models/` e `processors/`: módulos de integração e processamento.

## Preparação local
```bash
git clone https://github.com/EArtus/ai-study-assistant.git
cd ai-study-assistant
python -m venv .venv
# Ative o ambiente virtual antes de instalar
python -m pip install -r requirements.txt
ollama pull llama3
ollama pull mistral
python app.py
```
Instale previamente Ollama e Tesseract. O código atual usa um caminho do Tesseract específico do Windows; ajuste-o ao seu sistema. A inicialização pode baixar modelos de IA e exigir RAM, armazenamento e internet. Abra http://localhost:5000 somente no ambiente local.

## Validação sugerida
Experimente uma pergunta simples, um PDF sem informações pessoais e uma imagem de teste. Compare as respostas com fontes confiáveis; modelos podem errar. O servidor de desenvolvimento Flask não deve ser exposto publicamente.

Projeto relacionado: [Assistente_IA](https://github.com/EArtus/Assistente_IA), protótipo com objetivo semelhante.


## Status
Projeto de estudo/portfólio, sem garantia de uso em produção. A execução ponta a ponta precisa ser validada no ambiente indicado. Use dados fictícios nos testes.
