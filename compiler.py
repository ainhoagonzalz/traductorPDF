import os
import markdown
from weasyprint import HTML, CSS

def compile_to_pdf(translated_chunks, output_dir):
    """
    Combines translated chunks into a final Markdown file,
    converts it to HTML, and renders a PDF using WeasyPrint.
    """
    print("Compilando documento traducido a PDF...")
    
    full_markdown = "\n\n".join(translated_chunks)
    md_path = os.path.join(output_dir, "libro_es.md")
    
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(full_markdown)
        
    print(f"Guardado Markdown traducido en {md_path}")
    
    # Convert Markdown to HTML
    html_body = markdown.markdown(full_markdown, extensions=['extra'])
    
    # Wrap in basic HTML structure
    html_content = f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Libro Traducido</title>
    </head>
    <body>
        {html_body}
    </body>
    </html>
    """
    
    css_content = """
    body {
        font-family: serif;
        line-height: 1.6;
        font-size: 12pt;
    }
    img {
        max-width: 100%;
        display: block;
        margin: 20px auto;
    }
    h1, h2, h3 {
        color: #333;
        font-family: sans-serif;
        page-break-after: avoid;
    }
    @page {
        margin: 2.5cm;
    }
    """
    
    pdf_path = os.path.join(output_dir, "libro_es.pdf")
    
    # WeasyPrint needs the base_url to resolve relative image paths
    base_url = f"file://{os.path.abspath(output_dir)}/"
    
    try:
        HTML(string=html_content, base_url=base_url).write_pdf(
            pdf_path,
            stylesheets=[CSS(string=css_content)]
        )
        print(f"PDF final generado exitosamente en {pdf_path}")
    except Exception as e:
        print(f"Error durante la compilación del PDF: {e}")
        return None
        
    return pdf_path
