from PyPDF2 import PdfWriter, PdfReader

def merge_pdfs(pdf_list, output_path):
    writer = PdfWriter()

    for pdf in pdf_list:
        print(pdf)
        # reader = PdfReader(pdf)
        # print(range(len(reader.pages)))
        # for page_num in range(len(reader.pages)):
        #     print(page_num)
        #     writer.add_page(reader.pages[page_num])
        reader = PdfReader(pdf)
        print(len(reader.pages))
        writer.add_page(reader.pages[0])

    with open(output_path, 'wb') as output_pdf:
        writer.write(output_pdf)

    print(f"Merged {len(pdf_list)} PDFs into {output_path}")

# Example usage
pdf_list = [
    "path1",
    "path2",
]
output_path = "path"
merge_pdfs(pdf_list, output_path)
