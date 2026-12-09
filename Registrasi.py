# REGISTRASI MAHASISWA
def registrasi():
    print("\n===== REGISTRASI MAHASISWA =====")
    nama = input("Masukkan nama lengkap: ")
    nim = input("Masukkan NIM: ")
    username = input("Buat username: ")
    password = input("Buat password: ")
    prodi = input("Masukkan Prodi: ")
    fakultas = input("Masukkan Fakultas: ")
    kelas = ""
    while kelas != "A" and kelas != "B" and kelas != "C":
        kelas = input("Pilih Kelas (A/B/C): ")
        if kelas != "A" and kelas != "B" and kelas != "C":
            print("Pilih A, B, atau C aja!")
    semua = baca_csv("akun.csv")
    for data in semua:
        if data["Username"] == username:
            print("Username sudah digunakan!")
            return
        if data["NIM"] == nim:
            print("NIM sudah terdaftar! Kalau kamu dikeluarkan, hubungi admin.")
            return
    with open("akun.csv", "a", newline="") as file:
        writer = csv.writer(file)
        if file.tell() == 0:
            writer.writerow(["Nama", "NIM", "Username", "Password", "Prodi", "Fakultas", "Kelas", "Status"])
        writer.writerow([nama, nim, username, password, prodi, fakultas, kelas, "Aktif"])
    print("\nRegistrasi berhasil!")
