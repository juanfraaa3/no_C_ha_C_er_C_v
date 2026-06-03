from docx import Document
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.shared import Pt, Cm

from docx.oxml import OxmlElement
from docx.oxml.ns import qn
def add_p_border_bottom(paragraph):
    """Agrega una línea divisoria debajo del párrafo."""
    pPr = paragraph._element.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    # Configurar la línea (estilo single, tamaño 6 = 0.75 pt, espacio 4 pt, color gris oscuro)
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')       # Grosor de la línea
    bottom.set(qn('w:space'), '4')    # Separación entre el texto y la línea
    bottom.set(qn('w:color'), '555555') # Color en hexadecimal (Gris)
    
    pBdr.append(bottom)
    pPr.append(pBdr)

def create_text(
        doc,
        text,
        size,
        bold,
        italic,
        alignment,
        space_before,
        space_after,
        style=None,
):
    if style:
        p = doc.add_paragraph(style=style)
    else:
        p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.alignment = alignment
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.size = Pt(size)

    return p
    

with open('outputs/cv.md', "r", encoding="utf-8") as f_cv:
    cv_lines = f_cv.readlines()

with open('my_data/my_data.md', "r", encoding="utf-8") as f_data:
    data_lines = f_data.readlines()

print("LINEAS : \n ", cv_lines)
doc = Document()
sections = doc.sections
style = doc.styles['Normal']
style.font.name = 'Calibri'
for section in sections:
    section.top_margin = Cm(1.5)     # Margen Superior
    section.bottom_margin = Cm(1.5)  # Margen Inferior
    section.left_margin = Cm(1.5)    # Margen Izquierdo
    section.right_margin = Cm(1.5)   # Margen Derecho
for line in cv_lines:
    line = line.strip()
    #) # -> Representa mi Nombre
    if line.startswith('# '):
        line = line.replace("# ", "")
        create_text(doc, line, 20, True, False, WD_PARAGRAPH_ALIGNMENT.CENTER, 0, 12)
    #) ## -> Representa una Seccion del CV
    elif line.startswith("## "):
        line = line.replace("## ", "")
        p_seccion = create_text(doc, line, 13, True, False, WD_PARAGRAPH_ALIGNMENT.LEFT, 12, 6)
        add_p_border_bottom(p_seccion)
    #) ### -> Representa una Empresa del CV
    elif line.startswith("### "):
        line = line.replace("### ", "")
        p_seccion = create_text(doc, line, 11, True, False, WD_PARAGRAPH_ALIGNMENT.LEFT, 6, 0)
    #) #### -> Representa un Cargo del CV
    elif line.startswith("#### "):
        line = line.replace("#### ", "")
        create_text(doc, line, 10, False, True, WD_PARAGRAPH_ALIGNMENT.LEFT, 0, 3)
    #) - -> Representa un Bullet del CV
    elif line.startswith("- "):
        line = line.replace("- ", "")
        create_text(doc, line, 10, False, False, WD_PARAGRAPH_ALIGNMENT.LEFT, 0, 3, 'List Bullet')
    #) [] -> Representa las KeyWords del CV
    elif line.startswith("juan.baquedano"):
        create_text(doc, line, 10, False, False, WD_PARAGRAPH_ALIGNMENT.CENTER, 0, 12)
    elif line != "":
        create_text(doc, line, 10, False, False, WD_PARAGRAPH_ALIGNMENT.LEFT, 0, 0)

doc.save("outputs/cv.docx")

print("WORD OK")