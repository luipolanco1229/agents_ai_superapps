import ollama

def interpretar_mensaje(input):
    return ollama.chat(
        model='llama3:8b',  # O el modelo que hayas descargado
        messages=[
            {'role': 'system', 'content': 'Eres un agente que interpreta mensajes del usuario no para hacer más preguntas sino que solo interpretas lo que el usuario quiso decir.'},
            {'role': 'user', 'content': input}
        ]
    )