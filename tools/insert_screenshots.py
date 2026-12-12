"""
Replace screenshot placeholders in Project_Report.docx with actual screenshot images.
Each "[INSERT SCREENSHOT HERE ... Fig X.X: ...]" paragraph is replaced with the
corresponding image (width=5.5 inches, centered).
"""
import os, re, shutil
from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
DOCX_PATH = os.path.join(PROJECT_DIR, "Project_Report.docx")
OUTPUT_PATH = os.path.join(PROJECT_DIR, "Project_Report.docx")  # overwrite in place
SCREENSHOT_DIR = os.path.join(PROJECT_DIR, "docs", "screenshots")

# Mapping: Fig number -> screenshot filename
FIG_MAP = {
    "8.1": "fig_8_1_login_page.png",
    "8.2": "fig_8_2_registration_page.png",
    "8.3": "fig_8_3_dashboard.png",
    "8.4": "fig_8_4_profile_setup.png",
    "8.5": "fig_8_5_generated_questions.png",
    "8.6": "fig_8_6_mock_interview_chat.png",
    "8.7": "fig_8_7_live_coaching_sidebar.png",
    "8.8": "fig_8_8_session_history.png",
}

# Create backup
backup_path = DOCX_PATH + ".backup"
shutil.copy2(DOCX_PATH, backup_path)
print(f"Backup saved to: {backup_path}")

doc = Document(DOCX_PATH)

replaced = 0
for para in doc.paragraphs:
    text = para.text.strip()
    if "INSERT SCREENSHOT HERE" not in text:
        continue

    # Extract the figure number (e.g., "8.1")
    match = re.search(r"Fig\s+(\d+\.\d+)", text)
    if not match:
        print(f"  WARNING: Could not parse fig number from: {text}")
        continue

    fig_num = match.group(1)
    if fig_num not in FIG_MAP:
        print(f"  WARNING: No screenshot mapping for Fig {fig_num}")
        continue

    img_path = os.path.join(SCREENSHOT_DIR, FIG_MAP[fig_num])
    if not os.path.exists(img_path):
        print(f"  WARNING: Screenshot file not found: {img_path}")
        continue

    # Extract the caption text (e.g., "Fig 8.1: Login Page")
    caption_match = re.search(r"(Fig\s+\d+\.\d+:\s*.+?)[\]\)]", text)
    caption_text = caption_match.group(1) if caption_match else f"Fig {fig_num}"

    # Clear all runs in the placeholder paragraph
    for run in para.runs:
        run.text = ""

    # Add the image to the first run (preserves paragraph formatting/alignment)
    run = para.runs[0] if para.runs else para.add_run()
    run.clear()
    run.add_picture(img_path, width=Inches(5.5))

    # Ensure paragraph is centered
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Add a caption paragraph after the image paragraph
    # We need to insert a new paragraph after the current one
    # python-docx doesn't have a direct insert_after, so we'll add caption in a new run
    # Actually, let's add the caption as a new paragraph by manipulating the XML
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    import copy

    # Create a new paragraph element for the caption
    new_p = OxmlElement('w:p')

    # Set center alignment
    pPr = OxmlElement('w:pPr')
    jc = OxmlElement('w:jc')
    jc.set(qn('w:val'), 'center')
    pPr.append(jc)

    # Add spacing before (6pt)
    spacing = OxmlElement('w:spacing')
    spacing.set(qn('w:before'), '120')
    spacing.set(qn('w:after'), '240')
    pPr.append(spacing)

    new_p.append(pPr)

    # Create the run with caption text
    new_r = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')

    # Bold
    b = OxmlElement('w:b')
    rPr.append(b)

    # Italic
    i_elem = OxmlElement('w:i')
    rPr.append(i_elem)

    # Font: Times New Roman, 10pt
    rFonts = OxmlElement('w:rFonts')
    rFonts.set(qn('w:ascii'), 'Times New Roman')
    rFonts.set(qn('w:hAnsi'), 'Times New Roman')
    rPr.append(rFonts)

    sz = OxmlElement('w:sz')
    sz.set(qn('w:val'), '20')  # 10pt = 20 half-points
    rPr.append(sz)

    new_r.append(rPr)

    # Text
    t = OxmlElement('w:t')
    t.text = caption_text
    new_r.append(t)

    new_p.append(new_r)

    # Insert the caption paragraph after the image paragraph
    para._element.addnext(new_p)

    replaced += 1
    print(f"  Replaced: {text[:60]}... -> {FIG_MAP[fig_num]} + caption '{caption_text}'")

doc.save(OUTPUT_PATH)
print(f"\nDone! {replaced}/8 placeholders replaced.")
print(f"Output: {OUTPUT_PATH}")
