# 🎓 TemanBelajar — AI Education Chatbot

Final Project: Chatbot berbasis AI (LLM) menggunakan **Streamlit** + **Groq**.

## 📌 Use Case
**Education Bot** — asisten belajar berbahasa Indonesia yang membantu siswa memahami materi pelajaran dengan penjelasan yang disesuaikan level dan gaya bahasanya.

## ✨ Fitur & Parameter Kreatif
| Parameter | Deskripsi |
|---|---|
| 🗣️ Gaya Bahasa | Formal (seperti dosen) atau Santai (seperti kakak kelas) |
| 📚 Domain Pengetahuan | Umum, Matematika, Sains, Sejarah, Bahasa Inggris, Pemrograman |
| 🎯 Level Penjelasan | SD / SMP / SMA / Kuliah |
| 🌡️ Temperature | Mengatur kreativitas jawaban model (0.0 – 1.0) |
| 🧠 Memory | Riwayat percakapan dikirim ke model agar konteks tetap nyambung |
| 💾 Ekstra | Reset chat & download riwayat percakapan (.txt) |

## 🏗️ Arsitektur Singkat
```
User ──> Streamlit UI ──> System Prompt Dinamis (gaya + domain + level)
              │                       │
              └── Session State ──> Groq API (Llama 3.3 / 3.1 / Gemma 2)
                  (memory chat)             │
                                            └──> Respon bahasa alami
```

## 🚀 Cara Menjalankan
1. Clone repositori:
   ```bash
   git clone https://github.com/USERNAME/temanbelajar-chatbot.git
   cd temanbelajar-chatbot
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Dapatkan API key gratis di https://console.groq.com/keys
4. Jalankan aplikasi:
   ```bash
   streamlit run app.py
   ```
5. Masukkan API key di sidebar, lalu mulai chat! 🎉

> Opsional: set environment variable agar tidak perlu mengetik API key setiap kali:
> ```bash
> export GROQ_API_KEY="isi_api_key_kamu"   # Linux/Mac
> set GROQ_API_KEY=isi_api_key_kamu        # Windows
> ```

## 🖼️ Screenshots
| Tampilan Utama | Percakapan |
|---|---|
| ![UI](screenshots/ui.png) | ![Chat](screenshots/chat.png) |

*(Letakkan screenshot di folder `screenshots/`)*

## 🧰 Tech Stack
- Python 3.10+
- Streamlit (UI)
- Groq (LLM inference — Llama 3.3 70B / Llama 3.1 8B / Gemma 2 9B)
