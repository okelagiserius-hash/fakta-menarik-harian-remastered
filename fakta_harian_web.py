import streamlit as st
import random
from datetime import datetime

st.set_page_config(page_title="🌟 Fakta Menarik Harian", page_icon="✨", layout="centered")

# Custom CSS
st.markdown("""
    <style>
    .fact-card {background: white; color: #1e3a8a; padding: 25px; border-radius: 20px; box-shadow: 0 10px 30px rgba(0,0,0,0.2); margin: 20px 0; border: 4px solid #ffd700;}
    .bot-bubble {background: #e3f2fd; padding: 15px; border-radius: 15px; margin: 10px 0;}
    .stButton>button {background: #ff6b6b; color: white; border-radius: 50px; padding: 12px 30px;}
    </style>
""", unsafe_allow_html=True)

# Judul & Karakter
st.title("🌟 Fakta Menarik Harian")
st.markdown("### Halo! Saya **FaktaBot** ✨ Siap membacakan fakta seru untukmu!")

# Avatar sederhana FaktaBot
st.markdown("**🤖 FaktaBot** sedang siap berbicara... 👀")

# Sound JS (Browser TTS + efek suara)
tts_js = """
<script>
function speak(text) {
    if ('speechSynthesis' in window) {
        var utterance = new SpeechSynthesisUtterance(text);
        utterance.lang = 'id-ID';  // Prioritas bahasa Indonesia
        utterance.rate = 0.95;
        utterance.pitch = 1.1;
        speechSynthesis.speak(utterance);
    } else {
        alert("Browser kamu tidak mendukung Text-to-Speech.");
    }
}
function playClick() {
    var audio = new Audio("https://assets.mixkit.co/sfx/preview/270/270-preview.mp3");
    audio.volume = 0.6;
    audio.play();
}
</script>
"""
st.components.v1.html(tts_js, height=0)

# Database fakta awal
if 'fakta_database' not in st.session_state:
    st.session_state.fakta_database = [
        {"kategori": "Sains", "fakta": "Madu tidak pernah basi. Arkeolog menemukan madu di piramida Mesir yang masih bisa dimakan setelah 3000 tahun."},
        {"kategori": "Hewan", "fakta": "Octopus memiliki 3 jantung dan darahnya berwarna biru."},
        {"kategori": "Indonesia", "fakta": "Indonesia memiliki lebih dari 17.000 pulau, negara kepulauan terbesar di dunia."},
        {"kategori": "Manusia", "fakta": "Manusia menghabiskan rata-rata 6 bulan dalam hidupnya hanya untuk menunggu lampu merah."},
        {"kategori": "Alam", "fakta": "Pohon tertinggi di dunia tingginya 115,92 meter."},
        # Tambahkan lebih banyak kalau mau
    ]

if 'favorit' not in st.session_state:
    st.session_state.favorit = []

# Sidebar
with st.sidebar:
    st.header("🎛️ Menu")
    pilihan = st.selectbox("Apa yang ingin kamu lakukan?", 
        ["Fakta Hari Ini", "Dapatkan Fakta Baru", "Tambah Fakta Sendiri", "Fakta Favorit Saya"])
    st.caption("FaktaBot akan membacakan fakta dengan suara nyata!")

# Fungsi Fakta Harian
def get_fakta_harian():
    today = datetime.now().strftime("%Y%m%d")
    random.seed(today)
    return random.choice(st.session_state.fakta_database)

# Tampilan Utama
if pilihan == "Fakta Hari Ini":
    st.subheader("📅 Fakta Hari Ini")
    fakta = get_fakta_harian()
    st.markdown(f"""
    <div class="fact-card">
        <h3>🌟 {fakta['kategori']}</h3>
        <p style="font-size:1.1em;">{fakta['fakta']}</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🔊 FaktaBot, Bacakan Fakta Ini!", on_click=lambda: st.components.v1.html('<script>playClick();</script>', height=0)):
        st.components.v1.html(f'<script>speak("{fakta["fakta"]}");</script>', height=0)
        st.success("FaktaBot sedang membacakan... Dengarkan suaranya! 🎤")

elif pilihan == "Dapatkan Fakta Baru":
    kategori = st.selectbox("Pilih Kategori", ["Semua"] + list(set(f["kategori"] for f in st.session_state.fakta_database)))
    
    if st.button("🎲 Ambil Fakta Baru"):
        if kategori == "Semua":
            fakta = random.choice(st.session_state.fakta_database)
        else:
            filtered = [f for f in st.session_state.fakta_database if f["kategori"] == kategori]
            fakta = random.choice(filtered)
        
        st.markdown(f"""
        <div class="fact-card">
            <h3>🌟 {fakta['kategori']}</h3>
            <p>{fakta['fakta']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔊 FaktaBot Bacakan", key="speak_new"):
                st.components.v1.html(f'<script>speak("{fakta["fakta"]}");</script>', height=0)
        with col2:
            if st.button("❤️ Simpan ke Favorit"):
                if fakta not in st.session_state.favorit:
                    st.session_state.favorit.append(fakta)
                    st.success("Fakta disimpan ke favorit!")

elif pilihan == "Tambah Fakta Sendiri":
    st.subheader("Tambahkan Fakta Baru Kamu")
    kat_baru = st.text_input("Kategori (misalnya: Lucu, Sejarah)")
    fakta_baru = st.text_area("Fakta yang ingin ditambahkan")
    
    if st.button("Tambahkan ke Database"):
        if kat_baru and fakta_baru:
            st.session_state.fakta_database.append({"kategori": kat_baru, "fakta": fakta_baru})
            st.success("Fakta baru berhasil ditambahkan! Terima kasih ❤️")
        else:
            st.warning("Isi kategori dan fakta dulu ya.")

elif pilihan == "Fakta Favorit Saya":
    st.subheader("⭐ Fakta Favorit Kamu")
    if st.session_state.favorit:
        for i, f in enumerate(st.session_state.favorit):
            st.markdown(f"""
            <div class="fact-card">
                <h4>{f['kategori']}</h4>
                <p>{f['fakta']}</p>
            </div>
            """, unsafe_allow_html=True)
            if st.button("🔊 Bacakan", key=f"speak_fav_{i}"):
                st.components.v1.html(f'<script>speak("{f["fakta"]}");</script>', height=0)
    else:
        st.info("Belum ada fakta favorit. Simpan beberapa fakta dulu!")

st.divider()
st.caption(f"📆 Hari ini: {datetime.now().strftime('%d %B %Y')} | Dibuat dengan ❤️ oleh Oke Gong Tobing")
