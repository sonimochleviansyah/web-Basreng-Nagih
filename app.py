from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'basreng_nagih_secret_key_extremely_spicy_2026'

# Custom filter for rupiah formatting
@app.template_filter('rupiah')
def rupiah_filter(value):
    try:
        return f"Rp{value:,.0f}".replace(",", ".")
    except (ValueError, TypeError):
        return f"Rp{value}"

products = [
    {
        "id": 1,
        "name": "Basreng Original",
        "price": 10000,
        "description": "Kelezatan asli ikan pilihan dengan taburan gurih yang bikin tenang di lidah. Renyahnya tiada tanding, gurihnya pas, tanpa rasa pedas sama sekali. Cocok untuk semua kalangan usia.",
        "level": 0,
        "rating": 4.8,
        "image": "https://lh3.googleusercontent.com/aida-public/AB6AXuCE27-oVDmcaev4Tu7lpIpY1D5TRSQ7KOEORgeOAVOUdoAAvDiAWK3L02g6KxboAY2C93pCDSa0-wX1TnzaUK4VjsEYenZGtN9eRsZr9Gcmyzy9-CQGpojJ56LiL_tfaX7rjJ_aijEnI0fRytgQA3X7WhWmxVk0uXG5lZFGEQz3Exya9wl5M9rYLbr--X3kslD00yRWz3eQYDzyAyJ9q46sAh_e0pBA-ZkgrewGEWvPSZi4_SpSNPKhBy08QBBBacfPoFmuNHcyy7zE",
        "spicy_level": 0,
        "ingredients": "Bakso Ikan Pilihan, Bawang Putih, Garam, Penyedap Rasa, Minyak Nabati.",
        "expiry": "6 Bulan (Tertera di kemasan)",
        "weight": "100g",
        "is_best_seller": False
    },
    {
        "id": 2,
        "name": "Basreng Hot Level",
        "price": 15000,
        "description": "Sensasi pedas yang pas, nendang tapi tetep bikin mau lagi dan lagi. Dibuat dari bakso ikan pilihan yang digoreng hingga tingkat renyah sempurna, dibalur dengan bumbu rahasia pedas nagih.",
        "level": 3,
        "rating": 4.9,
        "image": "https://lh3.googleusercontent.com/aida-public/AB6AXuDCdjPvkm2N4F7DKO4B8dtzllZElMkHr2O-NjgeU3ODn5KB130RLJuYZGgjIGaEI2RAJrzt0HLELsgmbjfhp8IAzbLuxbTD5Ph0KTdwyku2zuFtx7e13Z6FfuQdvohO3mPe3jPu2AWHO4t3OKsPAKEkDvu4IeQ7vOh3v4I-IaWOdEHlBI6MQ_Xgwm0IsfT5YUKEfqLnfsVkuOdJF5g3A45j5O4U8WEfkpIwLOX7XqFGrFniIEoo6fT1MXOkgZDHP9_SS2U6CYCfp7fr",
        "spicy_level": 3,
        "ingredients": "Bakso Ikan Pilihan, Cabai Rawit Kering, Bawang Putih, Daun Jeruk, Garam, Penyedap Rasa.",
        "expiry": "6 Bulan (Tertera di kemasan)",
        "weight": "100g",
        "is_best_seller": True
    },
    {
        "id": 3,
        "name": "Basreng Extreme",
        "price": 20000,
        "description": "Hanya untuk jiwa pemberani! Pedas gila dari cabai setan asli yang bikin keringat bercucuran. Sensasi pedas tingkat tinggi yang membakar lidah namun tetap memiliki rasa gurih yang lezat.",
        "level": 5,
        "rating": 5.0,
        "image": "https://lh3.googleusercontent.com/aida-public/AB6AXuC1cyZqwNDw14moCYqrEkaaLt6YhtMf7dul9UxHNs1K8frShXD-yYoS3hQ6tI8yhY1bDVk1jVAvH8Rt1Vimaqe4utotJvV2UV-D-9wo-nsgP1odhKrDIvCKRGx4QSKo76-6YJXs4TBl5W9M15_QqB3P9q3McJFuNv2A1nMzdGLhzlDKQhnmWwVDQ9CRww-vhRcwb1O4qYKM4Z0sufwmFvs4tP9Jlgr_AVtj_bpgrsCloU2PPL8rYpDqle3Jdg05f-ThRZNw-wqhYaCP",
        "spicy_level": 5,
        "ingredients": "Bakso Ikan Pilihan, Cabai Setan Kering, Minyak Cabai, Bawang Putih, Daun Jeruk, Rempah Pilihan.",
        "expiry": "6 Bulan (Tertera di kemasan)",
        "weight": "100g",
        "is_best_seller": True
    },
    {
        "id": 4,
        "name": "Basreng Cheese Spicy",
        "price": 18000,
        "description": "Paduan gurihnya keju premium dan sedikit sengatan pedas yang elegan. Menghadirkan rasa creamy-gurih keju yang meleleh di mulut berpadu sempurna dengan kriuk pedas khas Basreng Nagih.",
        "level": 2,
        "rating": 4.7,
        "image": "https://lh3.googleusercontent.com/aida-public/AB6AXuByn2luok2wu3bomy1mGXsAQRGsZZPdtIQ3qDm6CL5aDmf-gL7CBS8nQS2B8aWk30qTvTIsiXDchVVZzAezh3kU72jEgRZEWVGzIlPm5Srg0wGa-UEvM6u89ZVOlCQFWM6LdPrX5QuDRQa_Q6ohuoVtYRe_PlkjDnMeK1PWMZ66A_gabLoPCC67I78tRcWwPBmSyZpWSKoQ1xwsIlIeI-AzrrKXbM0o5xB_xBNYy8g9MblXfkzZFBKF1Tjz8ltNpZTth6wUgONuxhCB",
        "spicy_level": 2,
        "ingredients": "Bakso Ikan Pilihan, Bubuk Keju Premium, Cabai Rawit Kering, Bawang Putih, Daun Jeruk, Garam.",
        "expiry": "6 Bulan (Tertera di kemasan)",
        "weight": "100g",
        "is_best_seller": False
    },
    {
        "id": 5,
        "name": "Basreng Hellfire",
        "price": 18000,
        "description": "Maximum spice for legends. Menggunakan kombinasi cabai rawit merah segar dan rempah pedas membara yang akan menantang nyali para pecinta pedas ekstrem. Berani coba?",
        "level": 5,
        "rating": 4.9,
        "image": "https://lh3.googleusercontent.com/aida-public/AB6AXuCE1zMHacrCIH-vKRx__G0REyEVgQOwV_L192ZFNv7lfPehR-JkkNNfE7ZtBIXx9CPMqxaYPLSGGPjim8i3aQB4Zp2_DkUbY9rPJqCgst3Rhftqb7-16HLM4PKIUIwok5NY6y9dZ0XnQkVeyeXpw9UUgOA397vy2HgfMk4TKlfmYs1pjpl3C25_jlzCncOtIL0RNgPj7InpUYflt7B6YeZz2IFQ87xPAiXFrqNx80ZFEzt7eLxh61Xkaq-Qw6ENJx6stcZJm2PdX2VU",
        "spicy_level": 5,
        "ingredients": "Bakso Ikan Pilihan, Ekstrak Cabai Super Pedas, Cabai Kering, Bawang Putih, Daun Jeruk.",
        "expiry": "6 Bulan (Tertera di kemasan)",
        "weight": "100g",
        "is_best_seller": False
    },
    {
        "id": 6,
        "name": "Lime Chili Basreng",
        "price": 14000,
        "description": "Kombinasi asam segar jeruk nipis dan sengatan pedas cabai pilihan yang segar di mulut. Aroma daun jeruk yang kuat berpadu dengan sensasi asam pedas yang menggugah selera.",
        "level": 2,
        "rating": 4.6,
        "image": "https://lh3.googleusercontent.com/aida-public/AB6AXuBP8XL6i5W7xasm-xrvfbP8QvYoLFjeYexGAfMzVWi2in62pJoxcaT1UOzA9RpMva7Gc1A0MoDHjZwaAaXbAbjxQmmWbrPLVhq3_bRjhZmNioJaHsgjYR_iJNfI22vnxeAHO9DbI3UKOuXsMphZwBwJ1R0I-SNfN7tfVIVIzi2nsX86FRPE3HslHBrDcDIjbZKUkXwWpWSBxHftdeHr3J5wZngkS4ogS758nSjoXGV1Y9w9G7rv0Zd4740ouCKLI6UT9zu0zw0SJPu1",
        "spicy_level": 2,
        "ingredients": "Bakso Ikan Pilihan, Jeruk Nipis Segar, Daun Jeruk Purut, Cabai Rawit Kering, Garam.",
        "expiry": "6 Bulan (Tertera di kemasan)",
        "weight": "100g",
        "is_best_seller": False
    },
    {
        "id": 7,
        "name": "Nagih Noodle Cup",
        "price": 12000,
        "description": "Mie instan cup dengan bumbu kuah khas Basreng Nagih yang gurih dan super pedas. Lengkap dengan topping kriuk basreng di dalamnya, pas diseduh kapan saja saat butuh kehangatan ekstra.",
        "level": 4,
        "rating": 4.8,
        "image": "https://lh3.googleusercontent.com/aida-public/AB6AXuDAc8v4B9rNCvRvHUvmbC5YDd-vS-_sOiYIg4osumMgX-xy4Cu5Avjueh0lUgIamoRA-lJQnWE2y49xpZgADkin3xsigm0l6d8V-cMGjUU5FeI1zhIc-jLZ0l81XUA7aYYbSqppKs4ez3-XRJr3RuYZLF5BHT5vyQ45tG6PX_s95QwBNV0nh53-V6k3NQVftoDQeItfxtjotQ4yuYfg5LC-aK0YTtXlBOjQfolUkkIBOXEBLKSF1vCamSZgHdKpfPtKQiS_MkV5EspH",
        "spicy_level": 4,
        "ingredients": "Tepung Terigu, Minyak Cabai, Bumbu Bubuk Pedas, Bawang Merah, Topping Basreng Kering.",
        "expiry": "8 Bulan (Tertera di kemasan)",
        "weight": "75g",
        "is_best_seller": False
    }
]

@app.route('/')
def home():
    best_sellers = [p for p in products if p['is_best_seller']]
    # Fallback to display at least 3 products as featured
    if len(best_sellers) < 3:
        best_sellers = products[:3]
    return render_template('index.html', best_sellers=best_sellers)

@app.route('/products')
def product_list():
    level_filter = request.args.get('level')
    if level_filter is not None and level_filter != 'all':
        try:
            target_level = int(level_filter)
            filtered_products = [p for p in products if p['level'] == target_level]
        except ValueError:
            filtered_products = products
    else:
        filtered_products = products
        level_filter = 'all'
    return render_template('products.html', products=filtered_products, current_filter=level_filter)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if product is None:
        return "Produk tidak ditemukan", 404
    # Related products (exclude current product)
    related = [p for p in products if p['id'] != product_id][:3]
    return render_template('product_detail.html', product=product, related_products=related)

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    # If redirecting from a detail page with specific product
    pre_product_id = request.args.get('product_id', type=int)
    pre_qty = request.args.get('qty', default=1, type=int)
    
    selected_product = next((p for p in products if p['id'] == pre_product_id), products[1]) # Default to Hot Level if none specified
    
    if request.method == 'POST':
        # Retrieve form data
        name = request.form.get('name', '').strip()
        phone = request.form.get('phone', '').strip()
        email = request.form.get('email', '').strip()
        address = request.form.get('address', '').strip()
        product_id = request.form.get('product_id', type=int)
        quantity = request.form.get('quantity', default=1, type=int)
        payment_method = request.form.get('payment_method', '').strip()
        notes = request.form.get('notes', '').strip()
        
        errors = []
        if not name:
            errors.append("Nama Lengkap harus diisi.")
        if not phone:
            errors.append("Nomor Telepon harus diisi.")
        if not email:
            errors.append("Email harus diisi.")
        if not address:
            errors.append("Alamat Pengiriman harus diisi.")
        if not product_id:
            errors.append("Pilihan produk tidak valid.")
        if quantity <= 0:
            errors.append("Jumlah pembelian harus minimal 1.")
        if not payment_method:
            errors.append("Silakan pilih Metode Pembayaran.")
            
        target_product = next((p for p in products if p['id'] == product_id), None)
        if not target_product:
            errors.append("Produk tidak ditemukan.")
            
        if errors:
            for error in errors:
                flash(error, 'error')
            return render_template('checkout.html', products=products, selected_product=selected_product, pre_qty=quantity, form_data=request.form)
        
        # Calculate totals
        subtotal = target_product['price'] * quantity
        shipping_fee = 12000
        total = subtotal + shipping_fee
        
        order_success_data = {
            "name": name,
            "phone": phone,
            "email": email,
            "address": address,
            "product_name": target_product['name'],
            "quantity": quantity,
            "payment_method": payment_method.upper(),
            "notes": notes,
            "subtotal": subtotal,
            "shipping_fee": shipping_fee,
            "total": total
        }
        
        flash("Pesanan berhasil dibuat!", "success")
        return render_template('checkout.html', products=products, selected_product=target_product, pre_qty=quantity, order_success=order_success_data)

    return render_template('checkout.html', products=products, selected_product=selected_product, pre_qty=pre_qty)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)
