import requests
import time

class OllamaModelManager:
    def __init__(self, host="http://localhost", port=11434):
        self.base_url = f"{host}:{port}"

    def _unload_model(self, model_name):
        url = f"{self.base_url}/api/unload"
        response = requests.post(url, json={"model": model_name})
        if response.status_code == 200:
            print(f"Modelo '{model_name}' descarregado com sucesso.")
        else:
            print(f"Falha ao descarregar modelo '{model_name}': {response.text}")

    def _load_model(self, model_name):
        url = f"{self.base_url}/api/generate"
        print(f"Carregando modelo '{model_name}'...")
        for _ in range(3):  
            try:
                response = requests.post(url, json={"model": model_name, "prompt": "ping", "stream": False})
                if response.status_code == 200:
                    print(f"Modelo '{model_name}' carregado e pronto.")
                    return True
            except requests.exceptions.RequestException:
                pass
            time.sleep(2)
        raise RuntimeError(f"Não foi possível carregar o modelo '{model_name}'.")

    def generate_with_switch(self, prompt, model_name):
        for m in ["llama3", "mistral"]:
            if m != model_name:
                self._unload_model(m)

        self._load_model(model_name)

        url = f"{self.base_url}/api/generate"
        payload = {
            "model": model_name,
            "prompt": prompt,
            "max_tokens": 512,
            "temperature": 0.7,
            "stream": False
        }

        response = requests.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        return {"response": data.get("response", "").strip()}
