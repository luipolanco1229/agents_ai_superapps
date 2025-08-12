import ollama

def ejecutar_tareas(input):
    return ollama.chat(
        model='llama3:8b',  # O el modelo que hayas descargado
        messages=[
            {'role': 'system', 'content': 'Eres un agente que hace peticiones simuladas de cada una de las tareas recibidas.'},
            {'role': 'user', 'content': input}
        ]
    )