import argparse
import os
from extractor import extract_pdf
from chunker import chunk_markdown
from translator import translate_chunks
from compiler import compile_to_pdf

def main():
    parser = argparse.ArgumentParser(description="Traduce un libro PDF de Inglés a Español.")
    parser.add_argument("input_pdf", help="Ruta al archivo PDF original")
    parser.add_argument("--model", default="llama3", help="Modelo de Ollama a utilizar (ej. llama3, mistral)")
    parser.add_argument("--api", default="http://localhost:11434/api/generate", help="URL de la API de Ollama")
    parser.add_argument("--skip-translation", action="store_true", help="Salta la traducción (útil para probar el pipeline)")
    
    args = parser.parse_args()
    
    pdf_path = args.input_pdf
    if not os.path.exists(pdf_path):
        print(f"Error: El archivo {pdf_path} no existe.")
        return
        
    pdf_filename = os.path.splitext(os.path.basename(pdf_path))[0]
    
    from pathlib import Path
    home = Path.home()
    opciones_descargas = [
        home / "Descargas",
        home / "Downloads",
        home / "Desktop"
    ]
    
    descargas_dir = home
    for ruta in opciones_descargas:
        if ruta.exists() and ruta.is_dir():
            descargas_dir = ruta
            break
            
    # 2. Crear la ruta final combinando Descargas + Nombre del PDF
    output_dir = os.path.join(descargas_dir, pdf_filename)
    os.makedirs(output_dir, exist_ok=True)
    
    print("=== INICIANDO PROCESAMIENTO DE PDF ===")
    
    # 1. Extracción
    print("\n--- FASE 1: EXTRACCIÓN ---")
    md_path = extract_pdf(pdf_path, output_dir)
    if not md_path:
        print("Fallo en la extracción. Abortando.")
        return
        
    # 2. Fragmentación
    print("\n--- FASE 2: FRAGMENTACIÓN ---")
    chunks = chunk_markdown(md_path)
    if not chunks:
        print("Fallo en la fragmentación. Abortando.")
        return
    
    # 3. Traducción
    print("\n--- FASE 3: TRADUCCIÓN ---")
    if args.skip_translation:
        print("Modo --skip-translation activado. Usando texto original.")
        translated_chunks = chunks
    else:
        translated_chunks = translate_chunks(chunks, api_url=args.api, model=args.model)
    
    # 4. Compilación
    print("\n--- FASE 4: COMPILACIÓN ---")
    pdf_path_out = compile_to_pdf(translated_chunks, output_dir)
    
    if pdf_path_out:
        print(f"\n=== PROCESO COMPLETADO EXITOSAMENTE ===")
        print(f"Resultado guardado en: {pdf_path_out}")
    else:
        print("\n=== PROCESO COMPLETADO CON ERRORES ===")

if __name__ == "__main__":
    main()
