import requests
import subprocess
import time
import os

class OllamaModel:
    def __init__(self, model_name="llama3", host="http://localhost", port=11434):
        self.model_name = model_name
        self.base_url = f"{host}:{port}/api/generate"
        self.ollama_path = "ollama" 

    def start_model(self):
        try:
            requests.post("http://localhost:11434/api/stop")
            time.sleep(2)
        except Exception:
            pass

        print(f"Iniciando modelo Ollama: {self.model_name}")
        self.process = subprocess.Popen([self.ollama_path, "run", self.model_name], stdout=subprocess.DEVNULL)
        time.sleep(8)  

    def generate(self, prompt, max_tokens=200, temperature=0.7, stream=False):
        self.start_model()

        payload = {
            "model": self.model_name,
            "prompt": prompt,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "stream": stream
        }

        try:
            response = requests.post(self.base_url, json=payload)
            response.raise_for_status()
            data = response.json()
            text = data.get("response") or data.get("text") or ""
            return {"response": text.strip()}
        except requests.exceptions.RequestException as e:
            raise RuntimeError(f"Erro na comunicação com Ollama: {e}")
