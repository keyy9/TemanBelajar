"""
TemanBelajar 🎓 — Education Chatbot berbasis AI (LLM)
=====================================================
Final Project: Chatbot AI dengan Streamlit + Groq

Fitur / Parameter Kreatif:
- Gaya bahasa: Formal / Santai
- Domain pengetahuan: Matematika, Sains, Sejarah, Bahasa Inggris, Umum
- Level penjelasan: SD, SMP, SMA, Kuliah
- Temperature (kreativitas jawaban) yang bisa diatur
- Pilihan model Groq
- Memory percakapan (chat history dalam session)
- Tombol reset & download riwayat chat
"""

import os
import streamlit as st
from groq import Groq
from datetime import datetime

MODEL_OPTIONS = {
    "llama-3.3-70b-versatile": "Llama 3.3 70B — paling pintar, cocok untuk penjelasan kompleks",
    "llama-3.1-8b-instant": "Llama 3.1 8B — paling cepat, cocok untuk tanya-jawab singkat",
    "gemma2-9b-it": "Gemma 2 9B — alternatif ringan",
}

# ---------------------------------------------------------
# Konfigurasi halaman
# ---------------------------------------------------------
st.set_page_config(
    page_title="TemanBelajar — AI Education Bot",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------
# Styling ringan (tanpa mengutak-atik struktur internal Streamlit)
# ---------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

    html, body, [class*="css"]  { font-family: 'Poppins', sans-serif; }

    .main .block-container { max-width: 860px; padding-top: 1.5rem; padding-bottom: 3rem; }

    .hero-banner {
        background: linear-gradient(135deg, #6C5CE7 0%, #00B4D8 100%);
        padding: 1.6rem 2rem;
        border-radius: 16px;
        color: white;
        margin-bottom: 1.4rem;
        box-shadow: 0 8px 24px rgba(108, 92, 231, 0.25);
    }
    .hero-banner h1 { margin: 0; font-size: 1.7rem; }
    .hero-banner p { margin: 0.35rem 0 0; opacity: 0.92; font-size: 0.95rem; }

    section[data-testid="stSidebar"] { background: var(--secondary-background-color); }

    .stButton > button, .stDownloadButton > button {
        border-radius: 10px;
        font-weight: 600;
    }

    div[data-testid="column"] .stButton > button {
        text-align: left;
        white-space: normal;
        height: auto;
        line-height: 1.3;
        padding: 0.6rem 0.9rem;
    }

    .status-badge {
        display: inline-block;
        padding: 0.2rem 0.75rem;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 600;
    }
    .status-ok { background: #d4f8e8; color: #0a8a4a; }
    .status-warn { background: #fde2e2; color: #c0392b; }

    .active-mode {
        font-size: 0.82rem;
        color: inherit;
        opacity: 0.65;
        margin: -0.4rem 0 0.6rem 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-banner">
      <h1>🎓 TemanBelajar</h1>
      <p>Chatbot AI untuk membantu kamu belajar — powered by Groq</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# Inisialisasi session state
# ---------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []
if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

# ---------------------------------------------------------
# Sidebar: Konfigurasi Parameter
# ---------------------------------------------------------
with st.sidebar:
    st.markdown("### ⚙️ Konfigurasi Chatbot")

    api_key = st.text_input(
        "Groq API Key",
        type="password",
        value=os.getenv("GROQ_API_KEY", ""),
        help="Dapatkan gratis di https://console.groq.com/keys",
    )
    if api_key:
        st.markdown('<span class="status-badge status-ok">🟢 API Key aktif</span>', unsafe_allow_html=True)
    else:
        st.markdown('<span class="status-badge status-warn">🔴 API Key belum diisi</span>', unsafe_allow_html=True)

    st.divider()
    st.markdown("#### 🎨 Personalisasi")

    gaya_bahasa = st.radio(
        "🗣️ Gaya Bahasa",
        ["Santai", "Formal"],
        help="Santai: seperti ngobrol dengan teman. Formal: seperti dosen/guru.",
    )

    domain = st.selectbox(
        "📚 Domain Pengetahuan",
        ["Umum", "Matematika", "Sains (Fisika/Kimia/Biologi)", "Sejarah", "Bahasa Inggris", "Pemrograman"],
    )

    level = st.select_slider(
        "🎯 Level Penjelasan",
        options=["SD", "SMP", "SMA", "Kuliah"],
        value="SMA",
    )

    with st.expander("🔧 Pengaturan Lanjutan"):
        model_name = st.selectbox(
            "🧠 Model Groq",
            options=list(MODEL_OPTIONS.keys()),
            format_func=lambda m: MODEL_OPTIONS[m],
        )
        temperature = st.slider(
            "🌡️ Temperature (kreativitas)",
            min_value=0.0, max_value=1.0, value=0.7, step=0.1,
            help="Rendah = jawaban konsisten & to the point. Tinggi = lebih kreatif & variatif.",
        )

    st.divider()
    st.markdown("#### 📊 Statistik Sesi")
    total_pesan = len(st.session_state.messages)
    total_pertanyaan = sum(1 for m in st.session_state.messages if m["role"] == "user")
    c1, c2 = st.columns(2)
    c1.metric("Total pesan", total_pesan)
    c2.metric("Pertanyaan", total_pertanyaan)

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🗑️ Reset Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
    with col2:
        if st.session_state.messages:
            riwayat = "\n\n".join(
                f"[{m['role'].upper()}]\n{m['content']}" for m in st.session_state.messages
            )
            st.download_button(
                "💾 Simpan",
                riwayat,
                file_name=f"chat_temanbelajar_{datetime.now():%Y%m%d_%H%M}.txt",
                use_container_width=True,
            )
        else:
            st.button("💾 Simpan", use_container_width=True, disabled=True)

# ---------------------------------------------------------
# System prompt dinamis berdasarkan parameter
# ---------------------------------------------------------
def build_system_prompt() -> str:
    gaya = (
        "Gunakan bahasa Indonesia yang santai, ramah, dan boleh pakai emoji seperlunya, "
        "seperti kakak kelas yang asik menjelaskan."
        if gaya_bahasa == "Santai"
        else "Gunakan bahasa Indonesia yang formal, baku, dan terstruktur, "
        "seperti seorang dosen yang profesional."
    )
    fokus = (
        "Kamu boleh menjawab topik apa saja."
        if domain == "Umum"
        else f"Fokus utamamu adalah bidang {domain}. Jika ditanya di luar bidang itu, "
        "jawab singkat lalu arahkan kembali ke topik utamamu."
    )
    return f"""Kamu adalah TemanBelajar, chatbot edukasi berbahasa Indonesia.
{gaya}
{fokus}
Sesuaikan kedalaman penjelasan untuk siswa level {level}.
Berikan contoh konkret bila membantu, dan akhiri dengan pertanyaan singkat
untuk mengecek pemahaman pengguna bila relevan."""

st.markdown(
    f'<p class="active-mode">Mode aktif: {gaya_bahasa} · {domain} · Level {level}</p>',
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# Tampilan riwayat chat / empty state
# ---------------------------------------------------------
if not st.session_state.messages:
    st.markdown("#### 👋 Mulai percakapan")
    st.caption("Belum ada obrolan. Coba salah satu contoh pertanyaan berikut, atau ketik sendiri di bawah.")

    contoh_pertanyaan = [
        "Jelaskan teorema Pythagoras dengan contoh soal",
        "Apa perbedaan sel hewan dan sel tumbuhan?",
        "Ringkas penyebab utama Perang Dunia II",
        "Bagaimana cara kerja looping for di Python?",
    ]
    ex_col1, ex_col2 = st.columns(2)
    ex_cols = [ex_col1, ex_col2]
    for i, pertanyaan in enumerate(contoh_pertanyaan):
        if ex_cols[i % 2].button(pertanyaan, use_container_width=True, key=f"contoh_{i}"):
            st.session_state.pending_prompt = pertanyaan
else:
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"], avatar="🧑‍🎓" if msg["role"] == "user" else "🎓"):
            st.markdown(msg["content"])

# ---------------------------------------------------------
# Input & respon chatbot
# ---------------------------------------------------------
prompt = st.chat_input("Tanyakan sesuatu... (misal: jelaskan teorema Pythagoras)")

if st.session_state.pending_prompt:
    prompt = st.session_state.pending_prompt
    st.session_state.pending_prompt = None

if prompt:
    if not api_key:
        st.error("⚠️ Masukkan Groq API Key dulu di sidebar ya!")
        st.stop()

    # Simpan & tampilkan pesan user
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🧑‍🎓"):
        st.markdown(prompt)

    # Panggil model Groq
    try:
        client = Groq(api_key=api_key)

        # Susun seluruh riwayat percakapan (memory) untuk dikirim ke model
        messages = [{"role": "system", "content": build_system_prompt()}] + [
            {"role": m["role"], "content": m["content"]} for m in st.session_state.messages
        ]

        with st.chat_message("assistant", avatar="🎓"):
            with st.spinner("TemanBelajar sedang berpikir..."):
                response = client.chat.completions.create(
                    model=model_name,
                    messages=messages,
                    temperature=temperature,
                    max_tokens=1024,
                )
                jawaban = response.choices[0].message.content
                st.markdown(jawaban)

        st.session_state.messages.append({"role": "assistant", "content": jawaban})
        st.rerun()

    except Exception as e:
        st.error(f"⚠️ Terjadi kesalahan saat menghubungi Groq: {e}")

# ---------------------------------------------------------
# Footer
# ---------------------------------------------------------
st.divider()
st.caption("Dibuat dengan ❤️ menggunakan Streamlit & Groq · Riwayat percakapan hanya tersimpan selama sesi ini berlangsung.")
