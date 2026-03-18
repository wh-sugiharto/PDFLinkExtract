import fitz  # PyMuPDF
import csv

def extract_links_from_pdf(pdf_path):
    # Buka file PDF
    doc = fitz.open(pdf_path)
    
    # List untuk menyimpan teks link dan URL
    links = []

    # Iterasi melalui setiap halaman
    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        link_list = page.get_links()
        
        # Ekstrak teks link dan URL dari halaman
        for link in link_list:
            if link['kind'] == fitz.LINK_URI:  # Hanya ambil link URL
                # Ambil teks link dari area yang ditandai
                link_rect = fitz.Rect(link['from'])
                link_text = page.get_textbox(link_rect).strip()
                links.append((link_text, link['uri']))
    
    return links

if __name__ == "__main__":
    pdf_file = "k7.pdf"  # Ganti dengan path file PDF Anda
    csv_file = "links.csv"  # Nama file CSV output
    extracted_links = extract_links_from_pdf(pdf_file)
    
    # Simpan hasil ke CSV
    with open(csv_file, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["Teks Link", "URL"])  # Header
        writer.writerows(extracted_links)  # Data
    
    print(f"Link berhasil disimpan ke {csv_file}") 