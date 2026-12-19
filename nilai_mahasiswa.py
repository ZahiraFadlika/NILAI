# Aplikasi Pengolahan Nilai Mahasiswa Sederhana

data_mahasiswa = []

def hitung_grade(nilai_akhir):
    if nilai_akhir >= 85:
        return "A", "Lulus"
    elif nilai_akhir >= 75:
        return "B", "Lulus"
    elif nilai_akhir >= 65:
        return "C", "Lulus"
    elif nilai_akhir >= 50:
        return "D", "Tidak Lulus"
    else:
        return "E", "Tidak Lulus"

def tambah_data():
    print("\n--- Input Nilai Mahasiswa ---")
    nama = input("Nama Mahasiswa : ")
    nim = input("NIM            : ")
    
    try:
        tugas = float(input("Nilai Tugas (30%) : "))
        uts = float(input("Nilai UTS (30%)   : "))
        uas = float(input("Nilai UAS (40%)   : "))
    except ValueError:
        print("Error: Masukkan angka yang valid!")
        return

    nilai_akhir = (tugas * 0.3) + (uts * 0.3) + (uas * 0.4)
    grade, status = hitung_grade(nilai_akhir)

    mahasiswa = {
        "nama": nama,
        "nim": nim,
        "nilai_akhir": round(nilai_akhir, 2),
        "grade": grade,
        "status": status
    }
    data_mahasiswa.append(mahasiswa)
    print(f"Data {nama} berhasil disimpan! (Nilai Akhir: {mahasiswa['nilai_akhir']} | Grade: {grade})")

def tampilkan_data():
    print("\n=== Daftar Rekap Nilai Mahasiswa ===")
    if not data_mahasiswa:
        print("Belum ada data mahasiswa yang dimasukkan.")
        return

    for i, mhs in enumerate(data_mahasiswa, start=1):
        print(f"{i}. {mhs['nama']} ({mhs['nim']}) - Nilai: {mhs['nilai_akhir']} | Grade: {mhs['grade']} ({mhs['status']})")

# Menu Utama
while True:
    print("\n===============================")
    print(" APLIKASI PENGOLAHAN NILAI ")
    print("===============================")
    print("1. Tambah Data Nilai Mahasiswa")
    print("2. Lihat Semua Rekap Nilai")
    print("3. Keluar")
    
    pilihan = input("Pilih menu (1/2/3): ")

    if pilihan == "1":
        tambah_data()
    elif pilihan == "2":
        tampilkan_data()
    elif pilihan == "3":
        print("Terima kasih telah menggunakan aplikasi ini!")
        break
    else:
        print("Pilihan tidak valid, silakan coba lagi.")
