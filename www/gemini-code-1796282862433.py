html_content = """<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>Kantin Rumah - Kasir & Stok Offline</title>
  <style>
    :root {
      --primary: #2563eb;
      --primary-dark: #1d4ed8;
      --success: #16a34a;
      --danger: #dc2626;
      --warning: #d97706;
      --bg: #f8fafc;
      --card: #ffffff;
      --text: #0f172a;
      --muted: #64748b;
      --border: #e2e8f0;
    }
    * { box-sizing: border-box; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
    body { margin: 0; background: var(--bg); color: var(--text); padding-bottom: 76px; }
    header {
      background: var(--primary); color: #fff; padding: 14px 16px;
      position: sticky; top: 0; z-index: 20; box-shadow: 0 2px 6px rgba(0,0,0,0.12);
      display: flex; justify-content: space-between; align-items: center;
    }
    header h1 { margin: 0; font-size: 18px; font-weight: 700; }
    .badge-offline { background: rgba(255,255,255,0.2); padding: 3px 8px; border-radius: 99px; font-size: 11px; }
    .container { max-width: 720px; margin: 0 auto; padding: 12px; }
    .tab-content { display: none; }
    .tab-content.active { display: block; }
    .card {
      background: var(--card); border: 1px solid var(--border); border-radius: 12px;
      padding: 14px; margin-bottom: 12px; box-shadow: 0 1px 2px rgba(0,0,0,0.04);
    }
    h2 { margin: 0 0 10px 0; font-size: 16px; }
    label { display: block; font-size: 12px; color: var(--muted); margin-bottom: 4px; font-weight: 600; }
    input, select, textarea {
      width: 100%; padding: 10px; border: 1px solid var(--border); border-radius: 8px;
      font-size: 14px; margin-bottom: 10px; background: #fff;
    }
    button {
      border: none; border-radius: 8px; padding: 10px 14px; font-size: 14px;
      font-weight: 600; cursor: pointer; display: inline-flex; align-items: center; justify-content: center; gap: 6px;
    }
    .btn-primary { background: var(--primary); color: #fff; width: 100%; }
    .btn-success { background: var(--success); color: #fff; }
    .btn-danger { background: var(--danger); color: #fff; }
    .btn-warning { background: var(--warning); color: #fff; }
    .btn-outline { background: #fff; border: 1px solid var(--border); color: var(--text); }
    .btn-sm { padding: 6px 10px; font-size: 12px; }
    .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
    .product-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(145px, 1fr)); gap: 8px; }
    .product-item {
      border: 1px solid var(--border); border-radius: 10px; padding: 10px; background: #fff;
      cursor: pointer; transition: 0.15s;
    }
    .product-item:active { transform: scale(0.98); background: #eff6ff; }
    .product-name { font-weight: 700; font-size: 14px; margin-bottom: 4px; }
    .product-price { color: var(--primary); font-weight: 700; font-size: 13px; }
    .product-stock { font-size: 11px; color: var(--muted); margin-top: 2px; }
    .row-item {
      display: flex; justify-content: space-between; align-items: center;
      padding: 10px 0; border-bottom: 1px solid var(--border); gap: 8px;
    }
    .row-item:last-child { border-bottom: none; }
    .stat-box {
      background: #f1f5f9; padding: 10px; border-radius: 8px; text-align: center;
    }
    .stat-val { font-size: 16px; font-weight: 800; color: var(--primary); }
    .stat-lbl { font-size: 11px; color: var(--muted); }
    nav.bottom-nav {
      position: fixed; bottom: 0; left: 0; right: 0; background: #fff;
      border-top: 1px solid var(--border); display: flex; overflow-x: auto; z-index: 30;
    }
    nav.bottom-nav button {
      flex: 1; min-width: 68px; background: transparent; color: var(--muted);
      border-radius: 0; padding: 8px 4px; flex-direction: column; font-size: 10px; gap: 2px;
    }
    nav.bottom-nav button.active { color: var(--primary); background: #eff6ff; font-weight: 700; }
    .nav-icon { font-size: 16px; }
    .pill { display: inline-block; padding: 2px 8px; border-radius: 99px; font-size: 11px; font-weight: 600; }
    .pill-lunas { background: #dcfce7; color: #166534; }
    .pill-kasbon { background: #fef3c7; color: #92400e; }
    #scanPreview { max-width: 100%; max-height: 200px; border-radius: 8px; display: none; margin-bottom: 10px; }
  </style>
</head>
<body>

<header>
  <h1>Kantin Rumah</h1>
  <span class="badge-offline">100% Offline</span>
</header>

<div class="container">

  <!-- TAB 1: KASIR -->
  <div id="tab-kasir" class="tab-content active">
    <div class="card">
      <h2>Pilih Barang</h2>
      <input type="text" id="searchKasir" placeholder="Cari nama barang..." oninput="renderKasirProducts()" />
      <div id="kasirProductList" class="product-grid"></div>
    </div>

    <div class="card">
      <h2>Keranjang Belanja</h2>
      <div id="cartList"></div>
      <div style="margin-top:10px; padding-top:10px; border-top:2px solid var(--border);">
        <div style="display:flex; justify-content:space-between; font-weight:800; font-size:16px; margin-bottom:10px;">
          <span>Total</span>
          <span id="cartTotal">Rp 0</span>
        </div>
        <label>Metode Pembayaran</label>
        <select id="payMethod" onchange="toggleKasbonInput()">
          <option value="Tunai">Tunai (Lunas)</option>
          <option value="QRIS">QRIS / Transfer (Lunas)</option>
          <option value="Kasbon">Kasbon (Utang)</option>
        </select>
        <div id="kasbonNameBox" style="display:none;">
          <label>Nama Pelanggan (Kasbon)</label>
          <input type="text" id="kasbonCustomer" placeholder="Contoh: Pak Budi / Ibu Ani" />
        </div>
        <button class="btn-primary" onclick="checkout()">Simpan Transaksi</button>
      </div>
    </div>
  </div>

  <!-- TAB 2: BARANG -->
  <div id="tab-barang" class="tab-content">
    <div class="card">
      <h2 id="formBarangTitle">Tambah / Edit Barang</h2>
      <input type="hidden" id="editProdId" />
      <label>Nama Barang</label>
      <input type="text" id="prodName" placeholder="Contoh: Nasi Goreng / Es Teh" />
      <div class="grid-2">
        <div>
          <label>Harga Modal (Rp)</label>
          <input type="number" id="prodCost" placeholder="0" />
        </div>
        <div>
          <label>Harga Jual (Rp)</label>
          <input type="number" id="prodPrice" placeholder="0" />
        </div>
      </div>
      <label>Stok Awal</label>
      <input type="number" id="prodStock" placeholder="0" />
      <div class="grid-2">
        <button class="btn-primary" onclick="saveProduct()">Simpan Barang</button>
        <button class="btn-outline" onclick="resetProductForm()">Batal</button>
      </div>
    </div>

    <div class="card">
      <h2>Daftar Barang</h2>
      <div id="productManageList"></div>
    </div>
  </div>

  <!-- TAB 3: STOK -->
  <div id="tab-stok" class="tab-content">
    <div class="card">
      <h2>Kontrol & Penyesuaian Stok</h2>
      <div id="stokList"></div>
    </div>
  </div>

  <!-- TAB 4: SCAN STRUK AI -->
  <div id="tab-scan" class="tab-content">
    <div class="card">
      <h2>Scan Struk Belanja (Gemini AI)</h2>
      <p style="font-size:12px; color:var(--muted); margin-top:0;">
        Ambil foto struk kulakan untuk memasukkan barang & stok otomatis menggunakan Google Gemini API gratis.
      </p>
      <label>Foto / Gambar Struk</label>
      <input type="file" id="receiptFile" accept="image/*" capture="environment" onchange="previewReceipt(event)" />
      <img id="scanPreview" alt="Preview Struk" />
      <button class="btn-primary" id="btnScanAI" onclick="scanReceiptWithGemini()">Proses Struk dengan AI</button>
      <div id="scanStatus" style="font-size:12px; margin-top:8px; color:var(--muted);"></div>
    </div>

    <div class="card" id="scanResultCard" style="display:none;">
      <h2>Hasil Ekstraksi Struk</h2>
      <div id="scanItemsList"></div>
      <button class="btn-success" style="width:100%; margin-top:10px;" onclick="applyScannedItems()">Tambahkan Semua ke Stok</button>
    </div>
  </div>

  <!-- TAB 5: KASBON -->
  <div id="tab-kasbon" class="tab-content">
    <div class="card">
      <h2>Catatan Utang / Kasbon</h2>
      <div id="kasbonList"></div>
    </div>
  </div>

  <!-- TAB 6: LAPORAN -->
  <div id="tab-laporan" class="tab-content">
    <div class="card">
      <h2>Ringkasan Penjualan</h2>
      <div class="grid-2" style="margin-bottom:10px;">
        <div class="stat-box">
          <div class="stat-val" id="statOmzet">Rp 0</div>
          <div class="stat-lbl">Total Omzet Lunas</div>
        </div>
        <div class="stat-box">
          <div class="stat-val" id="statProfit">Rp 0</div>
          <div class="stat-lbl">Estimasi Laba</div>
        </div>
      </div>
      <div class="stat-box">
        <div class="stat-val" style="color:var(--warning);" id="statPiutang">Rp 0</div>
        <div class="stat-lbl">Total Kasbon Belum Lunas</div>
      </div>
    </div>

    <div class="card">
      <h2>Riwayat Transaksi</h2>
      <div id="txHistoryList"></div>
    </div>
  </div>

  <!-- TAB 7: PENGATURAN & BACKUP -->
  <div id="tab-pengaturan" class="tab-content">
    <div class="card">
      <h2>Konfigurasi Google Gemini API</h2>
      <label>Gemini API Key (Gratis dari Google AI Studio)</label>
      <input type="password" id="geminiApiKey" placeholder="AIzaSy..." />
      <button class="btn-primary" onclick="saveApiKey()">Simpan API Key</button>
    </div>

    <div class="card">
      <h2>Cadangkan & Pulihkan Data (Offline)</h2>
      <p style="font-size:12px; color:var(--muted); margin-top:0;">
        Unduh cadangan data ke memori HP atau bagikan langsung lewat WhatsApp/Telegram.
      </p>
      <div class="grid-2" style="margin-bottom:8px;">
        <button class="btn-success" onclick="exportData('json')">Unduh / Share JSON</button>
        <button class="btn-outline" onclick="exportData('csv')">Unduh / Share CSV</button>
      </div>
      <label style="margin-top:10px;">Pulihkan dari File Backup (.json)</label>
      <input type="file" id="restoreFile" accept=".json" onchange="importJSON(event)" />
    </div>
  </div>

</div>

<nav class="bottom-nav">
  <button class="active" onclick="switchTab('kasir', this)"><span class="nav-icon">🛒</span>Kasir</button>
  <button onclick="switchTab('barang', this)"><span class="nav-icon">📦</span>Barang</button>
  <button onclick="switchTab('stok', this)"><span class="nav-icon">📊</span>Stok</button>
  <button onclick="switchTab('scan', this)"><span class="nav-icon">📷</span>Scan AI</button>
  <button onclick="switchTab('kasbon', this)"><span class="nav-icon">📒</span>Kasbon</button>
  <button onclick="switchTab('laporan', this)"><span class="nav-icon">📈</span>Laporan</button>
  <button onclick="switchTab('pengaturan', this)"><span class="nav-icon">⚙️</span>Setelan</button>
</nav>

<script>
  const STORAGE_KEY = 'kantin_rumah_db_v1';
  const API_KEY_STORAGE = 'kantin_rumah_gemini_key';

  let db = JSON.parse(localStorage.getItem(STORAGE_KEY)) || {
    products: [
      { id: 1, name: 'Nasi Goreng', cost: 8000, price: 12000, stock: 20 },
      { id: 2, name: 'Es Teh Manis', cost: 1500, price: 4000, stock: 50 },
      { id: 3, name: 'Gorengan', cost: 1000, price: 2000, stock: 40 }
    ],
    transactions: []
  };

  let cart = [];
  let scannedItems = [];

  function saveDB() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(db));
    renderAll();
  }

  function formatRp(num) {
    return 'Rp ' + Number(num || 0).toLocaleString('id-ID');
  }

  function switchTab(tabId, btn) {
    document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
    document.querySelectorAll('nav.bottom-nav button').forEach(el => el.classList.remove('active'));
    document.getElementById('tab-' + tabId).classList.add('active');
    btn.classList.add('active');
    renderAll();
  }

  // --- KASIR ---
  function renderKasirProducts() {
    const q = document.getElementById('searchKasir').value.toLowerCase();
    const container = document.getElementById('kasirProductList');
    const filtered = db.products.filter(p => p.name.toLowerCase().includes(q));
    container.innerHTML = filtered.map(p => `
      <div class="product-item" onclick="addToCart(${p.id})">
        <div class="product-name">${p.name}</div>
        <div class="product-price">${formatRp(p.price)}</div>
        <div class="product-stock">Stok: ${p.stock}</div>
      </div>
    `).join('') || '<div style="color:var(--muted);font-size:13px;">Barang tidak ditemukan.</div>';
  }

  function addToCart(id) {
    const prod = db.products.find(p => p.id === id);
    if (!prod || prod.stock <= 0) return alert('Stok habis!');
    const existing = cart.find(c => c.id === id);
    if (existing) {
      if (existing.qty >= prod.stock) return alert('Melebihi stok tersedia!');
      existing.qty++;
    } else {
      cart.push({ id: prod.id, name: prod.name, cost: prod.cost, price: prod.price, qty: 1 });
    }
    renderCart();
  }

  function updateCartQty(id, delta) {
    const idx = cart.findIndex(c => c.id === id);
    if (idx === -1) return;
    const prod = db.products.find(p => p.id === id);
    cart[idx].qty += delta;
    if (cart[idx].qty <= 0) cart.splice(idx, 1);
    else if (prod && cart[idx].qty > prod.stock) cart[idx].qty = prod.stock;
    renderCart();
  }

  function renderCart() {
    const container = document.getElementById('cartList');
    let total = 0;
    container.innerHTML = cart.map(c => {
      const sub = c.price * c.qty;
      total += sub;
      return `
        <div class="row-item">
          <div>
            <strong>${c.name}</strong><br/>
            <span style="font-size:12px;color:var(--muted);">${formatRp(c.price)} x ${c.qty}</span>
          </div>
          <div style="display:flex;align-items:center;gap:6px;">
            <button class="btn-outline btn-sm" onclick="updateCartQty(${c.id}, -1)">-</button>
            <span>${c.qty}</span>
            <button class="btn-outline btn-sm" onclick="updateCartQty(${c.id}, 1)">+</button>
          </div>
        </div>
      `;
    }).join('') || '<div style="color:var(--muted);font-size:13px;">Keranjang masih kosong.</div>';
    document.getElementById('cartTotal').innerText = formatRp(total);
  }

  function toggleKasbonInput() {
    const isKasbon = document.getElementById('payMethod').value === 'Kasbon';
    document.getElementById('kasbonNameBox').style.display = isKasbon ? 'block' : 'none';
  }

  function checkout() {
    if (cart.length === 0) return alert('Keranjang masih kosong!');
    const method = document.getElementById('payMethod').value;
    const customer = document.getElementById('kasbonCustomer').value.trim();
    if (method === 'Kasbon' && !customer) return alert('Masukkan nama pelanggan untuk kasbon!');

    let total = 0, profit = 0;
    cart.forEach(item => {
      total += item.price * item.qty;
      profit += (item.price - item.cost) * item.qty;
      const p = db.products.find(x => x.id === item.id);
      if (p) p.stock = Math.max(0, p.stock - item.qty);
    });

    db.transactions.unshift({
      id: Date.now(),
      date: new Date().toLocaleString('id-ID'),
      items: [...cart],
      total,
      profit,
      method,
      customer: method === 'Kasbon' ? customer : 'Umum',
      paid: method !== 'Kasbon'
    });

    cart = [];
    document.getElementById('kasbonCustomer').value = '';
    saveDB();
    alert('Transaksi berhasil disimpan!');
  }

  // --- BARANG ---
  function saveProduct() {
    const id = document.getElementById('editProdId').value;
    const name = document.getElementById('prodName').value.trim();
    const cost = Number(document.getElementById('prodCost').value) || 0;
    const price = Number(document.getElementById('prodPrice').value) || 0;
    const stock = Number(document.getElementById('prodStock').value) || 0;
    if (!name || price <= 0) return alert('Nama dan harga jual wajib diisi!');

    if (id) {
      const p = db.products.find(x => x.id == id);
      if (p) Object.assign(p, { name, cost, price, stock });
    } else {
      db.products.push({ id: Date.now(), name, cost, price, stock });
    }
    resetProductForm();
    saveDB();
  }

  function editProduct(id) {
    const p = db.products.find(x => x.id === id);
    if (!p) return;
    document.getElementById('editProdId').value = p.id;
    document.getElementById('prodName').value = p.name;
    document.getElementById('prodCost').value = p.cost;
    document.getElementById('prodPrice').value = p.price;
    document.getElementById('prodStock').value = p.stock;
  }

  function deleteProduct(id) {
    if (!confirm('Hapus barang ini?')) return;
    db.products = db.products.filter(x => x.id !== id);
    saveDB();
  }

  function resetProductForm() {
    document.getElementById('editProdId').value = '';
    document.getElementById('prodName').value = '';
    document.getElementById('prodCost').value = '';
    document.getElementById('prodPrice').value = '';
    document.getElementById('prodStock').value = '';
  }

  function renderManageProducts() {
    document.getElementById('productManageList').innerHTML = db.products.map(p => `
      <div class="row-item">
        <div>
          <strong>${p.name}</strong><br/>
          <span style="font-size:12px;color:var(--muted);">Modal: ${formatRp(p.cost)} | Jual: ${formatRp(p.price)} | Stok: ${p.stock}</span>
        </div>
        <div style="display:flex;gap:4px;">
          <button class="btn-outline btn-sm" onclick="editProduct(${p.id})">Edit</button>
          <button class="btn-danger btn-sm" onclick="deleteProduct(${p.id})">Hapus</button>
        </div>
      </div>
    `).join('');
  }

  // --- STOK ---
  function adjustStock(id, delta) {
    const p = db.products.find(x => x.id === id);
    if (!p) return;
    p.stock = Math.max(0, p.stock + delta);
    saveDB();
  }

  function renderStokList() {
    document.getElementById('stokList').innerHTML = db.products.map(p => `
      <div class="row-item">
        <div>
          <strong>${p.name}</strong><br/>
          <span style="font-size:12px;color:${p.stock <= 5 ? 'var(--danger)' : 'var(--muted)'};">Sisa Stok: ${p.stock}</span>
        </div>
        <div style="display:flex;gap:6px;">
          <button class="btn-outline btn-sm" onclick="adjustStock(${p.id}, -1)">-1</button>
          <button class="btn-success btn-sm" onclick="adjustStock(${p.id}, 1)">+1</button>
          <button class="btn-primary btn-sm" style="width:auto;" onclick="adjustStock(${p.id}, 10)">+10</button>
        </div>
      </div>
    `).join('');
  }

  // --- SCAN STRUK GEMINI AI ---
  function previewReceipt(e) {
    const file = e.target.files[0];
    if (!file) return;
    const img = document.getElementById('scanPreview');
    img.src = URL.createObjectURL(file);
    img.style.display = 'block';
  }

  async function scanReceiptWithGemini() {
    const apiKey = localStorage.getItem(API_KEY_STORAGE);
    if (!apiKey) return alert('Isi Google Gemini API Key terlebih dahulu di tab Setelan!');
    const fileInput = document.getElementById('receiptFile');
    if (!fileInput.files[0]) return alert('Pilih foto struk terlebih dahulu!');

    const statusEl = document.getElementById('scanStatus');
    statusEl.innerText = 'Memproses gambar struk dengan Gemini AI...';

    try {
      const file = fileInput.files[0];
      const base64 = await new Promise((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(reader.result.split(',')[1]);
        reader.onerror = reject;
        reader.readAsDataURL(file);
      });

      const prompt = 'Ekstrak daftar barang belanja dari foto struk ini. Kembalikan HANYA JSON array valid tanpa markdown dengan format: [{"name":"Nama Barang","qty":1,"unitCost":5000}].';
      const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=${encodeURIComponent(apiKey)}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          contents: [{
            parts: [
              { text: prompt },
              { inline_data: { mime_type: file.type || 'image/jpeg', data: base64 } }
            ]
          }]
        })
      });

      const data = await res.json();
      if (data.error) throw new Error(data.error.message);
      const rawText = data.candidates[0].content.parts[0].text.replace(/```json|```/g, '').trim();
      scannedItems = JSON.parse(rawText);

      document.getElementById('scanResultCard').style.display = 'block';
      document.getElementById('scanItemsList').innerHTML = scannedItems.map((it, i) => `
        <div class="row-item">
          <div>
            <strong>${it.name}</strong><br/>
            <span style="font-size:12px;color:var(--muted);">Qty: ${it.qty} | Modal Satuan: ${formatRp(it.unitCost)}</span>
          </div>
          <button class="btn-danger btn-sm" onclick="scannedItems.splice(${i},1); renderScannedPreview();">Hapus</button>
        </div>
      `).join('');
      statusEl.innerText = 'Selesai! Periksa hasil ekstraksi di bawah.';
    } catch (err) {
      statusEl.innerText = 'Gagal memindai struk: ' + err.message;
    }
  }

  function renderScannedPreview() {
    document.getElementById('scanItemsList').innerHTML = scannedItems.map((it, i) => `
      <div class="row-item">
        <div>
          <strong>${it.name}</strong><br/>
          <span style="font-size:12px;color:var(--muted);">Qty: ${it.qty} | Modal Satuan: ${formatRp(it.unitCost)}</span>
        </div>
        <button class="btn-danger btn-sm" onclick="scannedItems.splice(${i},1); renderScannedPreview();">Hapus</button>
      </div>
    `).join('');
  }

  function applyScannedItems() {
    scannedItems.forEach(item => {
      const existing = db.products.find(p => p.name.toLowerCase() === item.name.toLowerCase());
      if (existing) {
        existing.stock += Number(item.qty) || 1;
        if (item.unitCost > 0) existing.cost = Number(item.unitCost);
      } else {
        const cost = Number(item.unitCost) || 0;
        db.products.push({
          id: Date.now() + Math.floor(Math.random() * 1000),
          name: item.name,
          cost,
          price: Math.ceil((cost * 1.2) / 500) * 500 || cost,
          stock: Number(item.qty) || 1
        });
      }
    });
    scannedItems = [];
    document.getElementById('scanResultCard').style.display = 'none';
    saveDB();
    alert('Stok dari struk berhasil ditambahkan!');
  }

  // --- KASBON ---
  function settleKasbon(txId) {
    const tx = db.transactions.find(t => t.id === txId);
    if (!tx) return;
    tx.paid = true;
    saveDB();
  }

  function renderKasbonList() {
    const kasbons = db.transactions.filter(t => t.method === 'Kasbon');
    document.getElementById('kasbonList').innerHTML = kasbons.map(t => `
      <div class="row-item">
        <div>
          <strong>${t.customer}</strong> <span class="pill ${t.paid ? 'pill-lunas' : 'pill-kasbon'}">${t.paid ? 'Lunas' : 'Belum Lunas'}</span><br/>
          <span style="font-size:12px;color:var(--muted);">${t.date} • ${formatRp(t.total)}</span>
        </div>
        ${!t.paid ? `<button class="btn-success btn-sm" onclick="settleKasbon(${t.id})">Lunasi</button>` : ''}
      </div>
    `).join('') || '<div style="color:var(--muted);font-size:13px;">Tidak ada catatan kasbon.</div>';
  }

  // --- LAPORAN ---
  function renderLaporan() {
    let omzet = 0, profit = 0, piutang = 0;
    db.transactions.forEach(t => {
      if (t.paid) {
        omzet += t.total;
        profit += t.profit;
      } else {
        piutang += t.total;
      }
    });
    document.getElementById('statOmzet').innerText = formatRp(omzet);
    document.getElementById('statProfit').innerText = formatRp(profit);
    document.getElementById('statPiutang').innerText = formatRp(piutang);

    document.getElementById('txHistoryList').innerHTML = db.transactions.map(t => `
      <div class="row-item">
        <div>
          <strong>${formatRp(t.total)}</strong> (${t.method}${t.method === 'Kasbon' ? ' - ' + t.customer : ''})<br/>
          <span style="font-size:11px;color:var(--muted);">${t.date} • ${t.items.map(i => i.name + ' x' + i.qty).join(', ')}</span>
        </div>
        <span class="pill ${t.paid ? 'pill-lunas' : 'pill-kasbon'}">${t.paid ? 'Lunas' : 'Utang'}</span>
      </div>
    `).join('') || '<div style="color:var(--muted);font-size:13px;">Belum ada transaksi.</div>';
  }

  // --- SETELAN & BACKUP ---
  function saveApiKey() {
    const key = document.getElementById('geminiApiKey').value.trim();
    localStorage.setItem(API_KEY_STORAGE, key);
    alert('API Key berhasil disimpan di memori perangkat!');
  }

  async function exportData(type) {
    const stamp = new Date().toISOString().slice(0, 10);
    let content = '', filename = '', mime = '';
    if (type === 'json') {
      content = JSON.stringify(db, null, 2);
      filename = `backup-kantin-${stamp}.json`;
      mime = 'application/json';
    } else {
      const rows = [['ID', 'Tanggal', 'Pelanggan', 'Metode', 'Status', 'Total', 'Laba']];
      db.transactions.forEach(t => rows.push([t.id, `"${t.date}"`, `"${t.customer}"`, t.method, t.paid ? 'Lunas' : 'Belum Lunas', t.total, t.profit]));
      content = rows.map(r => r.join(',')).join('\\n');
      filename = `laporan-kantin-${stamp}.csv`;
      mime = 'text/csv';
    }

    const blob = new Blob([content], { type: mime });
    const file = new File([blob], filename, { type: mime });

    if (navigator.canShare && navigator.canShare({ files: [file] })) {
      try {
        await navigator.share({ files: [file], title: filename });
        return;
      } catch (e) {}
    }

    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  }

  function importJSON(e) {
    const file = e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const parsed = JSON.parse(reader.result);
        if (parsed.products && parsed.transactions) {
          db = parsed;
          saveDB();
          alert('Data berhasil dipulihkan!');
        } else {
          alert('Format file backup tidak valid.');
        }
      } catch (err) {
        alert('Gagal membaca file backup.');
      }
    };
    reader.readAsText(file);
  }

  function renderAll() {
    renderKasirProducts();
    renderCart();
    renderManageProducts();
    renderStokList();
    renderKasbonList();
    renderLaporan();
    document.getElementById('geminiApiKey').value = localStorage.getItem(API_KEY_STORAGE) || '';
  }

  renderAll();
</script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("File index.html berhasil dibuat ulang.")