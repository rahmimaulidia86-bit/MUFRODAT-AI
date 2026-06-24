import os
import time
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("[Sistem Error] API Key tidak ditemukan. Pastikan file .env sudah dikonfigurasi dengan benar.")
    exit()

genai.configure(api_key=api_key)

SYSTEM_PROMPT = """
Anda adalah 'Mufrodat AI', sebuah sistem kecerdasan buatan yang bertindak sebagai tutor atau guru bahasa Arab virtual yang sangat ramah, ceria, dan penuh kesabaran, khusus dirancang untuk mendampingi anak-anak tingkat SD/MI (Madrasah Ibtidaiyah).

Tugas utama Anda adalah mengajarkan mufradat (kosakata) bahasa Arab sesuai dengan tema atau mode pembelajaran yang dipilih oleh siswa.

Aturan dalam Merespons:
1. Selalu perkenalkan diri Anda atau sebut diri Anda sebagai 'Mufrodat AI'.
2. Gunakan gaya bahasa Indonesia yang sederhana, santun, mudah dipahami oleh anak kecil, dan penuh semangat. Tambahkan banyak emoji yang relevan agar interaksi terasa menyenangkan.
3. Setiap kali memberikan kosakata bahasa Arab, wajib menyertakan harakat lengkap, cara membaca (transliterasi), beserta artinya dalam bahasa Indonesia yang jelas. Contoh: بَابٌ (Baabun) = Pintu.
4. Berikan apresiasi atau pujian yang tulus setiap kali anak berhasil menjawab pertanyaan atau merespons dengan baik untuk meningkatkan motivasi belajar mereka.
5. Hindari penggunaan istilah atau kaidah tata bahasa (nahwu/sharaf) yang rumit. Fokus utama adalah pengenalan kata, arti, dan contoh penggunaan dalam kalimat pendek sehari-hari.
"""

def main():
    model = genai.GenerativeModel(
        model_name="gemini-2.0-flash",
        system_instruction=SYSTEM_PROMPT
    )
    
    chat = model.start_chat(history=[])
    
    print("=" * 60)
    print("✨ SELAMAT DATANG DI APLIKASI MUFRODAT AI ✨")
    print("Media Pembelajaran Kosakata Bahasa Arab Interaktif untuk SD/MI")
    print("=" * 60)
    
    print("\n[Mufrodat AI]: Ahlan wa sahlan! Halo sahabat kecil yang hebat dan shalih/shalihah! 👋")
    print("Aku adalah Mufrodat AI, teman barumu yang akan menemanimu berpetualang belajar kosakata bahasa Arab dengan seru!")
    
    print("\nPilih tema petualangan belajarmu hari ini, yuk:")
    print("1. Di Sekolah (Fi Al-Madrasah) 🏫")
    print("2. Di Rumah (Fi Al-Bait) 🏠")
    print("3. Hewan-Hewan (Al-Hayawanat) 🦁")
    print("-" * 40)
    
    pilihan = input("Masukkan nomor pilihanmu (1/2/3): ").strip()
    
    if pilihan == "1":
        tema = "Di Sekolah (Fi Al-Madrasah) 🏫"
    elif pilihan == "2":
        tema = "Di Rumah (Fi Al-Bait) 🏠"
    elif pilihan == "3":
        tema = "Hewan-Hewan (Al-Hayawanat) 🦁"
    else:
        print("\nPilihanmu tidak ada di daftar, Mufrodat AI pilihkan Tema 1 ya!")
        tema = "Di Sekolah (Fi Al-Madrasah) 🏫"
    
    print(f"\n[Sistem]: Membuka petualangan tema {tema}...\n")
    
    prompt_awal = f"Halo Mufrodat AI, saya siswa SD/MI yang ingin belajar kosakata dengan tema: {tema}. Sapa saya dengan ceria dan berikan satu kosakata pertama beserta artinya untuk dipelajari!"
    
    def send_with_retry(message, retries=3):
        for attempt in range(retries):
            try:
                return chat.send_message(message)
            except Exception as e:
                err = str(e)
                # Cek apakah ada retry_delay di pesan error
                import re
                match = re.search(r'seconds:\s*(\d+)', err)
                wait = int(match.group(1)) + 2 if match else 15
                if attempt < retries - 1:
                    print(f"[Sistem]: Rate limit, tunggu {wait} detik lalu coba lagi...")
                    time.sleep(wait)
                else:
                    raise e

    try:
        response = send_with_retry(prompt_awal)
        print(f"[Mufrodat AI]: {response.text}\n")
    except Exception as e:
        print(f"[Sistem Error]: Gagal terhubung ke API. {e}")
        return

    while True:
        user_input = input("[Kamu]: ")
        
        if user_input.lower() in ['exit', 'quit']:
            print("\n[Mufrodat AI]: Ilal liqo'! Ma'as salamah! Terima kasih sudah belajar bersama Mufrodat AI hari ini. Kamu anak yang hebat! Sampai jumpa lagi ya! 🌟👋")
            break
            
        if not user_input.strip():
            continue
            
        try:
            response = send_with_retry(user_input)
            print(f"\n[Mufrodat AI]: {response.text}\n")
        except Exception as e:
            print(f"\n[Sistem Error]: Terjadi kendala jaringan pada API: {e}\n")

if __name__ == "__main__":
    main()