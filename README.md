# Mufrodat AI - Chatbot Pembelajaran Kosakata Bahasa Arab Interaktif untuk Tingkat SD/MI

Proyek ini merupakan sebuah aplikasi chatbot berbasis kecerdasan buatan yang dirancang khusus sebagai media pembelajaran bahasa Arab yang inovatif, interaktif, dan kontekstual bagi anak-anak di tingkat Sekolah Dasar atau Madrasah Ibtidaiyah. Aplikasi ini dibuat menggunakan bahasa pemrograman Python dan diintegrasikan langsung dengan Google Gemini API untuk menghasilkan percakapan yang cerdas namun tetap ramah bagi anak-anak.

## Identitas Pengembang
Nama Mahasiswa: [Rahmi Maulidya Putri]  
NIM: [1232030119]  
Program Studi: Pendidikan Bahasa Arab  

## Fokus Maharah dan Target Pengguna
Aplikasi ini berfokus sepenuhnya pada Maharah Mufradat atau keterampilan penguasaan kosakata bahasa Arab. Target pengguna utama dari sistem ini adalah siswa-siswi tingkat SD/MI pada level pemula atau ibtidaiyah. 

Alasan mendasar pemilihan fokus dan target ini adalah karena pada fase awal perkembangan bahasa anak, pengayaan kosakata merupakan fondasi yang paling krusial sebelum mereka melangkah ke tingkat tata bahasa yang lebih rumit. Anak-anak pada usia sekolah dasar membutuhkan pendekatan pembelajaran digital yang tidak kaku, melainkan penuh dengan apresiasi, penggunaan bahasa yang sederhana, serta penokohan yang menyenangkan agar motivasi belajar mereka tetap terjaga tinggi.

## Layanan API yang Digunakan
Sistem ini menggunakan integrasi layanan Google Gemini API dengan model khusus gemini-1.5-flash. Model ini dipilih karena memiliki kecepatan respons yang sangat tinggi, efisien untuk aplikasi berbasis teks interaktif, serta mampu mempertahankan konsistensi instruksi persona pengajar anak-anak dengan sangat baik sepanjang sesi percakapan berlangsung.

## Fitur-Fitur Aplikasi
Mufrodat AI dilengkapi dengan berbagai fitur utama yang disesuaikan dengan ketentuan ujian. Fitur tersebut meliputi antarmuka percakapan interaktif yang berjalan secara langsung melalui terminal komputer pengguna. Terdapat juga sistem memori yang mampu menyimpan riwayat percakapan dalam satu sesi penuh sehingga interaksi terasa mengalir secara alami. 

Aplikasi ini menyediakan tiga jenis mode atau topik pembelajaran kontekstual yang dapat dipilih langsung oleh anak-anak, yaitu tema Di Sekolah (Fi Al-Madrasah) yang mengenalkan benda-benda di kelas, tema Di Rumah (Fi Al-Bait) yang mengenalkan lingkungan keluarga, serta tema Hewan-Hewan (Al-Hayawanat). Selain itu, aplikasi langsung memberikan salam pembuka yang ceria secara otomatis saat pertama kali dijalankan dan memiliki perintah keluar sistem yang mudah dipahami anak-anak hanya dengan mengetikkan kata exit atau quit.

## Panduan Instalasi dan Menjalankan Aplikasi
Untuk menjalankan aplikasi ini di komputer lokal, pastikan Anda telah memasang Python versi 3.8 ke atas. Pertama-tama, lakukan kloning atau unduh repositori ini ke komputer Anda. Setelah itu, buka terminal atau command prompt di dalam direktori proyek tersebut lalu jalankan perintah pip install -r requirements.txt untuk memasang seluruh pustaka yang diperlukan.

Langkah berikutnya adalah menyalin file .env.example menjadi file baru bernama .env di dalam folder yang sama. Buka file .env tersebut menggunakan editor teks dan masukkan kunci API Google Gemini Anda pada bagian GEMINI_API_KEY. Setelah konfigurasi lingkungan selesai, aplikasi dapat langsung dijalankan dengan mengetikkan perintah python chatbot.py pada terminal Anda.