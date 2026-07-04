import pyttsx3
import PyPDF2
from tkinter.filedialog import askopenfilename

# Open file dialog
book = askopenfilename(
    title="Select a PDF File",
    filetypes=[("PDF Files", "*.pdf")]
)

# Open the PDF file
with open(book, "rb") as pdf_file:
    pdfreader = PyPDF2.PdfReader(pdf_file)

    # Initialize text-to-speech engine
    player = pyttsx3.init()

    # Get total number of pages
    pages = len(pdfreader.pages)

    # Read each page
    for num in range(pages):
        page = pdfreader.pages[num]     
        text = page.extract_text()

        if text:  # Check if text exists
            player.say(text)

    # Speak all queued text
    player.runAndWait()