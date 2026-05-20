import requests

def translate_chunks(chunks, api_url="http://localhost:11434/api/generate", model="llama3"):
    """
    Translates a list of Markdown chunks into Spanish using a local Ollama API.
    Preserves Markdown tags and image paths.
    """
    translated_chunks = []
    
    system_prompt = (
        "Eres un traductor profesional experto en traducción literaria y técnica del inglés al español. "
        "Tu tarea es traducir el texto que recibas al español. "
        "REGLA CRÍTICA: Debes mantener exactamente intacta toda la estructura Markdown, "
        "incluyendo negritas, cursivas, encabezados (##) y, especialmente, las rutas de las imágenes (ej. ![Image 1](images/pagX_imgY.png)). "
        "No traduzcas ni alteres las etiquetas de imágenes ni sus rutas. "
        "Devuelve únicamente la traducción, sin añadir introducciones ni explicaciones adicionales."
    )
    
    print(f"Traduciendo {len(chunks)} fragmentos con el modelo {model}...")
    
    for i, chunk in enumerate(chunks):
        print(f"Traduciendo fragmento {i+1}/{len(chunks)}...")
        
        prompt = f"Por favor, traduce el siguiente texto al español respetando estrictamente el formato Markdown:\n\n{chunk}"
        
        payload = {
            "model": model,
            "prompt": prompt,
            "system": system_prompt,
            "stream": False
        }
        
        try:
            response = requests.post(api_url, json=payload, timeout=None)
            response.raise_for_status()
            result = response.json()
            translated_text = result.get("response", "")
            translated_chunks.append(translated_text.strip())
        except Exception as e:
            print(f"Error al traducir el fragmento {i+1}: {e}")
            print("Abortando proceso para no devolver texto en inglés. Verifica que Ollama esté encendido.")
            raise
            
    return translated_chunks
