import fitz  # PyMuPDF
import os

def extract_pdf(pdf_path, output_dir):
    """
    Extracts text and images from a PDF, generating a Markdown file.
    Images are saved to output_dir/images/.
    """
    os.makedirs(output_dir, exist_ok=True)
    images_dir = os.path.join(output_dir, "images")
    os.makedirs(images_dir, exist_ok=True)
    
    try:
        doc = fitz.open(pdf_path)
    except Exception as e:
        print(f"Error opening PDF: {e}")
        return None

    markdown_content = []
    img_counter = 1
    
    # Simple heuristic: we collect all font sizes to find the median/average
    # to better distinguish titles from body text.
    all_sizes = []
    for page in doc:
        blocks = page.get_text("dict").get("blocks", [])
        for block in blocks:
            if block.get("type") == 0:
                for line in block.get("lines", []):
                    for span in line.get("spans", []):
                        text = span.get("text", "").strip()
                        if text:
                            all_sizes.append(span.get("size", 10))
                            
    if all_sizes:
        all_sizes.sort()
        median_size = all_sizes[len(all_sizes)//2]
    else:
        median_size = 12.0
        
    title_threshold = median_size + 2.0

    print(f"Extrayendo PDF... (Tamaño fuente base: {median_size:.1f}, Umbral Título: {title_threshold:.1f})")

    for page_num in range(len(doc)):
        page = doc[page_num]
        blocks = page.get_text("dict").get("blocks", [])
        
        for block in blocks:
            # Image block
            if block.get("type") == 1:
                img_bytes = block.get("image")
                ext = block.get("ext", "png")
                
                # Exclude very small images (often icons or artifacts)
                width, height = block.get("width", 0), block.get("height", 0)
                if img_bytes and width > 50 and height > 50:
                    img_filename = f"pag{page_num+1}_img{img_counter}.{ext}"
                    img_path = os.path.join(images_dir, img_filename)
                    with open(img_path, "wb") as f:
                        f.write(img_bytes)
                    
                    markdown_content.append(f"\n\n![Image {img_counter}](images/{img_filename})\n\n")
                    img_counter += 1
                    
            # Text block
            elif block.get("type") == 0:
                block_text = ""
                max_size = 0
                
                for line in block.get("lines", []):
                    line_text = ""
                    for span in line.get("spans", []):
                        size = span.get("size", 0)
                        if size > max_size:
                            max_size = size
                        line_text += span.get("text", "") + " "
                    block_text += line_text.strip() + "\n"
                
                block_text = block_text.strip()
                if not block_text:
                    continue
                    
                # Distinguish title vs normal text
                if max_size >= title_threshold:
                    # Clean up newlines inside titles
                    block_text = block_text.replace("\n", " ")
                    markdown_content.append(f"\n## {block_text}\n\n")
                else:
                    markdown_content.append(f"{block_text}\n\n")
                    
    md_path = os.path.join(output_dir, "libro_en.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("".join(markdown_content))
        
    print(f"Extracción completada. Guardado en {md_path}")
    return md_path
