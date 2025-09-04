from docx import Document
from hashlib import md5

def remove_duplicate_paragraphs(input_path, output_path):
    doc = Document(input_path)
    unique_paragraphs = []
    hashes = set()

    for para in doc.paragraphs:
        para_text = para.text.strip()
        if para_text:
            para_hash = md5(para_text.encode('utf-8')).hexdigest()
            if para_hash not in hashes:
                hashes.add(para_hash)
                unique_paragraphs.append(para_text)

    new_doc = Document()
    for para_text in unique_paragraphs:
        new_doc.add_paragraph(para_text)

    new_doc.save(output_path)
    return output_path
