<<<<<<< HEAD
# 🎓 Auxiliar Estudantil com Inteligência Artificial

Este projeto é um **Assistente Estudantil Inteligente** capaz de interpretar e analisar diversos tipos de conteúdo — texto, PDF e imagens — utilizando técnicas modernas de **IA**, como **LLM (Modelos de Linguagem)**, **YOLOv8**, **CLIP**, e **OCR com Tesseract**.

---

## 🚀 Funcionalidades

### 📝 Texto
- Respostas detalhadas com base em **LLM (LLaMA3)** e **Flan-T5**
- Estilo acadêmico com análise contextual
- Prompt enriquecido com instruções específicas

### 📄 PDF
- Extração automática de texto com `PyPDF2`
- Interpretação e análise do conteúdo textual
- Geração de respostas com base no conteúdo extraído

### 🖼️ Imagem
- 📦 **YOLOv8**: Detecção de objetos na imagem
- 🧠 **CLIP (OpenAI)**: Classificação semântica da cena
- 🔎 **OCR (Tesseract)**: Reconhecimento de texto em português e inglês
- Detecção automática entre imagem de documento ou cena real

---

## 🛠️ Tecnologias Utilizadas

### 🔧 Backend (Python)
- `Flask`: Servidor web leve
- `ollama`: Execução local de modelos LLM
- `torch`, `transformers`: Modelos de linguagem HuggingFace
- `ultralytics`: YOLOv8 para visão computacional
- `pytesseract`: OCR com suporte a múltiplos idiomas
- `pypdf2`: Manipulação de arquivos PDF
- `Pillow`: Processamento de imagem

### 💻 Frontend
- HTML + CSS (template moderno e responsivo)
- Acesso via navegador: Chrome, Edge ou Firefox

---

## 📦 Instalação

### ✅ Pré-requisitos

- Python 3.8 ou superior  
- [Ollama](https://ollama.com) instalado e rodando  
- [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki) instalado (com `por` e `eng`)  

---

### ⚙️ Etapas

```bash
# Clone o repositório
git clone https://github.com/EArtus/Inteligencia_Artificial.git

# Acesse o diretório
cd Inteligencia_Artificial

# Crie o ambiente virtual
python -m venv venv

# Ative o ambiente virtual
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Instale as dependências
pip install -r requirements.txt
```

---

# ⚙️ Configuração de Modelos

## 🔠 Ollama (Modelos LLM locais)

Instale e ative os modelos com os seguintes comandos:

```bash
ollama pull llama3
ollama pull mistral
ollama serve
```

⚠️ **Importante:** Deixe o comando `ollama serve` **rodando em outro terminal** enquanto estiver utilizando o app.

---

## 🔍 Tesseract OCR

### 🪟 Windows

1. Baixe e instale a versão recomendada:  
👉 [https://github.com/UB-Mannheim/tesseract/wiki](https://github.com/UB-Mannheim/tesseract/wiki)

2. Para adicionar o idioma **português**, execute no PowerShell **como administrador**:

```powershell
cd "C:\Program Files\Tesseract-OCR"
Invoke-WebRequest -Uri "https://github.com/tesseract-ocr/tessdata/raw/main/por.traineddata" -OutFile "tessdata\por.traineddata"
```

---

### 🐧 Linux

Instale o Tesseract com suporte ao idioma português:

```bash
sudo apt install tesseract-ocr tesseract-ocr-por
```

---

### 🍏 macOS

Use o Homebrew para instalar o Tesseract:

```bash
brew install tesseract
```

---

## 📥 Modelos Visuais

Os modelos **YOLOv8** e **CLIP** são **baixados automaticamente** na primeira execução.  
✅ **Nenhuma configuração adicional é necessária.**

---

# ▶️ Executando o Projeto

Com o ambiente virtual **ativado** e o **Ollama rodando** em outro terminal, execute o seguinte comando:

```bash
python app.py
```

Acesse o app em seu navegador:

```arduino
http://localhost:5000
```

---

# 🧪 Exemplo de Uso

1. Acesse a aplicação via navegador.
2. Escolha a **modalidade desejada**:
   - **📝 Texto**: digite um prompt (ex: `Explique o que é inteligência artificial`)
   - **📄 PDF ou 🖼️ Imagem**: envie um arquivo (e, se quiser, digite um prompt)

3. O sistema irá:
   - ✅ Gerar **duas respostas** com IAs diferentes
   - 🧠 Avaliar **qual resposta é melhor**
   - 📝 Mostrar a **justificativa da escolha**

---
=======
# IA_Auxiliar
>>>>>>> fe86607be0ec5e388a802a1a1292aed42d3b4b14
