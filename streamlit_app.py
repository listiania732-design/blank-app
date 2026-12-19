import streamlit as st
from datetime import date

st.title("💰 PORTFOLIO SANDY")

# Simpan data biar ga hilang
if "harga" not in st.session_state:
    st.session_state.harga = {"BMRI": 6500, "ICBP": 11500, "BBCA": 9800}
if "saham" not in st.session_state:
    st.session_state.saham = {}
if "history" not in st.session_state:
    st.session_state.history = []
if "kas" not in st.session_state:
    st.session_state.kas = 10000000

st.write(f"💵 Kas Sandy: Rp {st.session_state.kas:,}")

# 1. UPDATE HARGA
st.header("1. Update Harga")
kode1 = st.text_input("Kode Saham (misal BMRI)", "BMRI")
harga_baru = st.number_input("Harga Baru", min_value=0, value=6500)
if st.button("Update Harga"):
    st.session_state.harga[kode1] = harga_baru
    st.success(f"Harga {kode1} jadi Rp {harga_baru:,}!")

# 2. BELI / JUAL
st.header("2. Beli / Jual")
kode2 = st.text_input("Kode Saham Beli / Jual", "BMRI")
lot = st.number_input("Jumlah Lot", min_value=1, value=1)
tanggal = st.date_input("Tanggal", value=date.today())
aksi = st.selectbox("Mau apa?", ["BELI", "JUAL"])

if st.button("Jalankan"):
    harga = st.session_state.harga.get(kode2, 0)
    total = harga * lot * 100
    if aksi == "BELI":
        if st.session_state.kas >= total:
            st.session_state.kas -= total
            st.session_state.saham[kode2] = st.session_state.saham.get(kode2, 0) + lot
            st.session_state.history.append(f"{tanggal} - BELI {lot} lot {kode2} @ Rp {harga:,}")
            st.success(f"Berhasil BELI {lot} lot {kode2}!")
        else:
            st.error("Kas tidak cukup!")
    else:
        if st.session_state.saham.get(kode2, 0) >= lot:
            st.session_state.kas += total
            st.session_state.saham[kode2] -= lot
            st.session_state.history.append(f"{tanggal} - JUAL {lot} lot {kode2} @ Rp {harga:,}")
            st.success(f"Berhasil JUAL {lot} lot {kode2}!")
        else:
            st.error("Saham tidak cukup!")

# 3. PORTFOLIO
st.header("3. Portfolio Sandy")
total_saham = 0
for k, jml in st.session_state.saham.items():
    h = st.session_state.harga.get(k, 0)
    nilai = h * jml * 100
    total_saham += nilai
    st.write(f"{k} : {jml} lot - Rp {nilai:,}")

st.write(f"Total Saham: Rp {total_saham:,}")
st.write(f"Total Aset: Rp {st.session_state.kas + total_saham:,}")

# 4. HISTORY
st.header("4. History")
if len(st.session_state.history) == 0:
    st.write("Belum ada transaksi")
else:
    for h in st.session_state.history:
        st.write(h)
