import ollama

def planificar_mensaje(input):
    return ollama.chat(
        model='llama3:8b',  # O el modelo que hayas descargado
        messages=[
            {'role': 'system', 'content': 'Eres un agente que divide el input en tareas y las planifica. No hagas preguntas, solo responde con las tareas que debes planificar en items con sus respectivos detalles'},
            {'role': 'user', 'content': input}
        ]
    )