import pypdf

def extract_text(pdf_file):
    text_content =[]

    try:
        reader= pypdf.PdfReader(pdf_file)
        for page in reader.pages:
            page_text=page.extract_text()
            if page_text:
                text_content.append(page_text)
        
    except Exception as e:
        print(f'Error parsin pdf file - {e}')
        return ''

    raw_text='\n'.join(text_content)
    return ' '.join(raw_text.split()) 