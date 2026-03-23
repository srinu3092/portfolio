import sys
import subprocess

def install_and_import(package):
    try:
        __import__(package)
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])

install_and_import("pypdf")
import pypdf

reader = pypdf.PdfReader(r"c:\Users\YSrinu\OneDrive\Desktop\YSrinu_CV.pdf")
text = "\n".join(page.extract_text() for page in reader.pages)
with open("cv_text.txt", "w", encoding="utf-8") as f:
    f.write(text)
print("PDF extraction complete.")
