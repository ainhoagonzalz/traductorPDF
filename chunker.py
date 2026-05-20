def chunk_markdown(md_path, max_words=800):
    """
    Splits a Markdown file into chunks of approximately max_words.
    Ensures that chunks are split at paragraph boundaries (double newlines).
    Returns a list of strings (chunks).
    """
    print(f"Fragmentando documento: {md_path}")
    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()
        
    # Split by double newline to preserve paragraph boundaries
    paragraphs = content.split("\n\n")
    
    chunks = []
    current_chunk = []
    current_words = 0
    
    for p in paragraphs:
        p = p.strip()
        if not p:
            continue
            
        words_in_p = len(p.split())
        
        # If adding this paragraph exceeds the limit AND the current chunk is not empty
        if current_words + words_in_p > max_words and current_chunk:
            # Save the current chunk
            chunks.append("\n\n".join(current_chunk))
            current_chunk = [p]
            current_words = words_in_p
        else:
            current_chunk.append(p)
            current_words += words_in_p
            
    if current_chunk:
        chunks.append("\n\n".join(current_chunk))
        
    print(f"Documento dividido en {len(chunks)} fragmentos.")
    return chunks
