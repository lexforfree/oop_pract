"""Convert markdown to PDF using weasyprint."""

import markdown
from weasyprint import HTML, CSS
import sys
from pathlib import Path


def md_to_pdf(md_file: str, pdf_file: str = None):
    """Convert markdown file to PDF."""
    md_path = Path(md_file)
    
    if pdf_file is None:
        pdf_file = md_path.with_suffix('.pdf')
    
    # Read markdown
    with open(md_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Convert to HTML
    html_content = markdown.markdown(
        md_content,
        extensions=['tables', 'fenced_code', 'codehilite', 'toc']
    )
    
    # Wrap in HTML template with basic styling
    html_template = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                line-height: 1.6;
                max-width: 800px;
                margin: 0 auto;
                padding: 20px;
            }}
            h1 {{ color: #333; border-bottom: 2px solid #333; padding-bottom: 10px; }}
            h2 {{ color: #555; border-bottom: 1px solid #ccc; padding-bottom: 5px; margin-top: 30px; }}
            h3 {{ color: #666; margin-top: 20px; }}
            code {{ background: #f4f4f4; padding: 2px 6px; border-radius: 3px; font-family: monospace; }}
            pre {{ background: #f4f4f4; padding: 15px; border-radius: 5px; overflow-x: auto; }}
            pre code {{ background: none; padding: 0; }}
            blockquote {{ border-left: 4px solid #ddd; padding-left: 15px; color: #666; margin-left: 0; }}
            table {{ border-collapse: collapse; width: 100%; margin: 20px 0; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background: #f4f4f4; }}
            hr {{ border: none; border-top: 1px solid #ccc; margin: 30px 0; }}
        </style>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """
    
    # Generate PDF
    HTML(string=html_template).write_pdf(pdf_file)
    print(f"PDF created: {pdf_file}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python convert_to_pdf.py <markdown_file> [pdf_file]")
        sys.exit(1)
    
    md_file = sys.argv[1]
    pdf_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    md_to_pdf(md_file, pdf_file)
