import pypdf
from langchain_text_splitters import RecursiveCharacterTextSplitter

books = [
    "Craft and hawkins.pdf", 
    "FUNDAMENTALS_OF_RESERVOIR_ENGINEERI.pdf", 
    "Petroleum Production Engineering.pdf"
]

all_chunks = []

# This is your Loop
for book in books:
    print(f"STARTING: Reading {book}") # No emoji here!
    try:
        reader = pypdf.PdfReader(book)
        text = ""
        for page in reader.pages[:10]: # Just reading first 10 pages for now
            text += page.extract_text()
        
        # Splitting into chunks
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        book_chunks = text_splitter.split_text(text)
        
        all_chunks.extend(book_chunks)
        print(f"SUCCESS: Created {len(book_chunks)} chunks from {book}")
        
    except Exception as e:
        print(f"ERROR: Could not process {book}. Reason: {e}")

print("-" * 30)
print(f"Total Knowledge Base: {len(all_chunks)} chunks ready for Phase 2.")
