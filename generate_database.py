import json
import csv
import random
import os

def generate_database():
    if not os.path.exists('cities.json'):
        print("❌ Error: File cities.json tidak ditemukan!")
        return

    with open('cities.json', 'r', encoding='utf-8') as f:
        cities_data = json.load(f)

    # PERBAIKAN: Menggunakan nama foto yang benar untuk project Shipping Label
    product_img = "preview-shipping.jpg"

    # Matriks 20 Pasangan Platform & Ekspedisi (Data Utuh Sesuai Lampiran)
    matrix_pairs = [
        {"platform": "Shopee", "courier": "J&T Express"},
        {"platform": "Shopee", "courier": "JNE"},
        {"platform": "Shopee", "courier": "SiCepat"},
        {"platform": "Tokopedia", "courier": "JNE"},
        {"platform": "Tokopedia", "courier": "Anteraja"},
        {"platform": "TikTok Shop", "courier": "J&T"},
        {"platform": "TikTok Shop", "courier": "Ninja Xpress"},
        {"platform": "Lazada", "courier": "JNE"},
        {"platform": "Lazada", "courier": "Ninja Xpress"},
        {"platform": "WhatsApp Business", "courier": "J&T"},
        {"platform": "WhatsApp Business", "courier": "JNE"},
        {"platform": "Facebook Marketplace", "courier": "JNE"},
        {"platform": "WooCommerce", "courier": "J&T"},
        {"platform": "Shopify", "courier": "SiCepat"},
        {"platform": "Bukalapak", "courier": "J&T"},
        {"platform": "Blibli", "courier": "JNE"},
        {"platform": "Evermos", "courier": "JNE"},
        {"platform": "OrderOnline", "courier": "SiCepat"},
        {"platform": "Instagram Shopping", "courier": "JNE"},
        {"platform": "Seller Center", "courier": "Semua Ekspedisi"}
    ]

    # Pain Points & Losses (Data Utuh Sesuai Lampiran)
    pains = [
        "lelah tulis alamat manual satu per satu",
        "sering salah input resi yang bikin paket retur",
        "tampilan label paket berantakan dan tidak profesional",
        "bingung cara setting printer thermal A6",
        "label sering terpotong atau barcode tidak terbaca"
    ]
    losses = [
        "kehilangan waktu berharga untuk packing",
        "biaya retur membengkak akibat kesalahan data",
        "kredibilitas toko menurun di mata pembeli",
        "komplain pembeli meningkat karena pengiriman terlambat",
        "pemborosan kertas dan tinta printer"
    ]

    prefix_titles = ["Cara Cetak", "Template", "Aplikasi", "Download", "Format", "Jasa", "Tutorial", "Setting"]
    suffix_titles = ["Thermal A6", "Otomatis", "Paling Rapi", "Tanpa Ribet", "Versi PDF", "Siap Print"]

    with open('database_pseo.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        # Header CSV
        writer.writerow(['city', 'city_slug', 'profession', 'prof_slug', 'category', 'pain_point', 'business_loss', 'product_image', 'title_page', 'h1_header'])
        
        for pair in matrix_pairs:
            for c in cities_data:
                prof_name = f"{pair['platform']} {pair['courier']}"
                prof_slug = f"{pair['platform']}-{pair['courier']}".lower().replace(" ", "-")
                
                t_page = f"{random.choice(prefix_titles)} Label Resi {prof_name} di {c['city']} {random.choice(suffix_titles)}"
                h1_head = f"Cetak Resi {prof_name} {c['city']} Lebih Cepat"
                
                writer.writerow([
                    c['city'], 
                    c['slug'], 
                    prof_name, 
                    prof_slug, 
                    "Logistik", 
                    random.choice(pains), 
                    random.choice(losses), 
                    product_img, # preview-shipping.jpg
                    t_page, 
                    h1_head
                ])

    print(f"✨ Sukses! {len(matrix_pairs) * len(cities_data)} baris data telah dibuat di database_pseo.csv")

if __name__ == "__main__":
    generate_database()