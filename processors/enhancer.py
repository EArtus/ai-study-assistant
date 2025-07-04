def enhance_prompt(user_prompt: str, modality: str) -> str:
    base_prompt = (
        "Responda como um professor explicando para iniciantes. "
        "Use no máximo 50 palavras. Seja simples e direto.\n\n"
        f"{user_prompt}"
    )
    return base_prompt
