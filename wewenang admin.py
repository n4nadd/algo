import csv

jadwal_list = []
nilai_list = []
ipk_list = []
notif_list = []

# BACA CSV
def baca_csv(nama_file):
    hasil = []
    try:
        with open(nama_file, "r", newline="") as file:
            reader = csv.DictReader(file)
            for data in reader:
                hasil.append(data)
    except FileNotFoundError:
        hasil = []
    return hasil

# TULIS CSV
def tulis_csv(nama_file, kolom, semua_data):
    with open(nama_file, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=kolom)
        writer.writeheader()
        writer.writerows(semua_data)

# BONGKAR BARIS JADWAL
def bongkar_baris(baris):
    data_baris = ["", "", "", "", "", ""]
    kolom = 0
    for huruf in baris:
        if huruf == "|" or huruf == ",":
            kolom = kolom + 1
        elif huruf == "\n":
            pass
        else:
            if kolom < 6:
                data_baris[kolom] = data_baris[kolom] + huruf
    return data_baris

# BACA JADWAL.CSV
try:
    file_buka = open("jadwal.csv", "r")
    for baris in file_buka:
        if baris == "" or baris == "\n":
            continue
        pisah = bongkar_baris(baris)
        if pisah[0] == "Kelas":
            continue
        if pisah[2] != "":
            jadwal_list.append(pisah)
    file_buka.close()
except:
    jadwal_list = []

# SIMPAN JADWAL
def simpan_jadwal():
    file_tulis = open("jadwal.csv", "w")
    file_tulis.write("Kelas,Hari,Mata Kuliah,Jam,Dosen,Ruangan\n")
    for nomor in range(len(jadwal_list)):
        file_tulis.write(jadwal_list[nomor][0] + "," + jadwal_list[nomor][1] + "," + jadwal_list[nomor][2] + "," + jadwal_list[nomor][3] + "," + jadwal_list[nomor][4] + "," + jadwal_list[nomor][5] + "\n")
    file_tulis.close()

# TAMPILKAN JADWAL
def tampilkan_jadwal(kelas_pilih):
    print("\n===== JADWAL KULIAH - KELAS " + kelas_pilih + " =====")
    print("NO | HARI | MATA KULIAH | JAM | DOSEN | RUANGAN")
    print("-" * 70)
    ada_jadwal = False
    for nomor in range(len(jadwal_list)):
        if jadwal_list[nomor][0] == kelas_pilih:
            print(str(nomor + 1) + ". " + jadwal_list[nomor][1] + " | " + jadwal_list[nomor][2] + " | " + jadwal_list[nomor][3] + " | " + jadwal_list[nomor][4] + " | " + jadwal_list[nomor][5])
            ada_jadwal = True
    if not ada_jadwal:
        print("Belum ada jadwal! Tunggu admin input.")

# PILIH KELAS JADWAL
def pilih_kelas_jadwal():
    kelas_admin = ""
    while kelas_admin != "A" and kelas_admin != "B" and kelas_admin != "C":
        print("\n===== PILIH KELAS JADWAL =====")
        print("1. Kelas A")
        print("2. Kelas B")
        print("3. Kelas C")
        pilih_kelas = input("Pilih kelas (1-3): ")
        if pilih_kelas == "1":
            kelas_admin = "A"
        elif pilih_kelas == "2":
            kelas_admin = "B"
        elif pilih_kelas == "3":
            kelas_admin = "C"
        else:
            print("Pilih 1, 2, atau 3 aja!")
    print("\nJadwal yang diatur: Kelas " + kelas_admin)
    return kelas_admin

# ATUR JADWAL ADMIN - LIHAT, MASUKKAN, TAMBAH, CARI, GANTI, HAPUS
def atur_jadwal_admin():
    while True:
        print("\n--- JADWAL KULIAH - ADMIN ---")
        print("1. Tampilkan Jadwal")
        print("2. Masukkan Jadwal (Senin-Jumat)")
        print("3. Tambah Jadwal (Baru/Pindahan)")
        print("4. Cari Jadwal")
        print("5. Ganti Jadwal")
        print("6. Hapus Jadwal")
        print("7. Kembali")
        pilih = input("Pilih: ")
        if pilih == "1":
            kelas_admin = pilih_kelas_jadwal()
            tampilkan_jadwal(kelas_admin)
        elif pilih == "2":
            kelas_admin = pilih_kelas_jadwal()
            tampilkan_jadwal(kelas_admin)
            hari_list = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
            for hari in hari_list:
                print("\n== " + hari + " ==")
                while True:
                    matkul = input("Matkul (ketik 'skip' kalau libur): ")
                    if matkul == "skip" or matkul == "":
                        break
                    jam = input("Jam: ")
                    dosen = input("Dosen: ")
                    ruangan = input("Ruangan: ")
                    jadwal_list.append([kelas_admin, hari, matkul, jam, dosen, ruangan])
                    lagi = input("Ada jadwal lagi di " + hari + "? (y/n): ")
                    if not (lagi == "y"):
                        break
            simpan_jadwal()
            if len(notif_list) == 0:
                notif_list.append("ada")
            print("Jadwal tersimpan!")
        elif pilih == "3":
            kelas_admin = pilih_kelas_jadwal()
            tampilkan_jadwal(kelas_admin)
            print("\n--- TAMBAH JADWAL BARU - KELAS " + kelas_admin + " ---")
            hari_list = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
            for nomor_hari in range(len(hari_list)):
                print(str(nomor_hari + 1) + ". " + hari_list[nomor_hari])
            nomor_hari = int(input("Nomor hari: ")) - 1
            if nomor_hari >= 0 and nomor_hari < len(hari_list):
                hari_pilih = hari_list[nomor_hari]
                matkul = input("Matkul baru: ")
                jam = input("Jam: ")
                dosen = input("Dosen: ")
                ruangan = input("Ruangan: ")
                if matkul != "" and jam != "":
                    jadwal_list.append([kelas_admin, hari_pilih, matkul, jam, dosen, ruangan])
                    simpan_jadwal()
                    if len(notif_list) == 0:
                        notif_list.append("ada")
                    print("Berhasil ditambah!")
                else:
                    print("Matkul dan jam jangan sampai kosong!")
            else:
                print("Nomor hari salah!")
        elif pilih == "4":
            kelas_admin = pilih_kelas_jadwal()
            tampilkan_jadwal(kelas_admin)
            cari = input("Cari matkul / dosen / ruangan: ")
            ditemukan = False
            for nomor in range(len(jadwal_list)):
                if jadwal_list[nomor][0] == kelas_admin and (cari in jadwal_list[nomor][2] or cari in jadwal_list[nomor][4] or cari in jadwal_list[nomor][5]):
                    print(jadwal_list[nomor][1] + " - " + jadwal_list[nomor][2] + " - " + jadwal_list[nomor][3] + " - " + jadwal_list[nomor][4] + " - " + jadwal_list[nomor][5])
                    ditemukan = True
            if not ditemukan:
                print("Gak ketemu!")
        elif pilih == "5":
            kelas_admin = pilih_kelas_jadwal()
            tampilkan_jadwal(kelas_admin)
            print("\n--- GANTI JADWAL - KELAS " + kelas_admin + " ---")
            nomor = int(input("Nomor yang mau diganti: ")) - 1
            if nomor >= 0 and nomor < len(jadwal_list) and jadwal_list[nomor][0] == kelas_admin:
                print("Isi baru (enter aja kalau gak mau diubah):")
                matkul_baru = input("Matkul baru [" + jadwal_list[nomor][2] + "]: ")
                jam_baru = input("Jam baru [" + jadwal_list[nomor][3] + "]: ")
                dosen_baru = input("Dosen baru [" + jadwal_list[nomor][4] + "]: ")
                ruangan_baru = input("Ruangan baru [" + jadwal_list[nomor][5] + "]: ")
                if matkul_baru != "":
                    jadwal_list[nomor][2] = matkul_baru
                if jam_baru != "":
                    jadwal_list[nomor][3] = jam_baru
                if dosen_baru != "":
                    jadwal_list[nomor][4] = dosen_baru
                if ruangan_baru != "":
                    jadwal_list[nomor][5] = ruangan_baru
                simpan_jadwal()
                if len(notif_list) == 0:
                    notif_list.append("ada")
                print("Berhasil diganti!")
            else:
                print("Nomor salah! Itu bukan jadwal kelas " + kelas_admin)
        elif pilih == "6":
            kelas_admin = pilih_kelas_jadwal()
            tampilkan_jadwal(kelas_admin)
            print("\n--- HAPUS JADWAL - KELAS " + kelas_admin + " ---")
            nomor = int(input("Nomor yang mau dihapus: ")) - 1
            if nomor >= 0 and nomor < len(jadwal_list) and jadwal_list[nomor][0] == kelas_admin:
                jadwal_list.pop(nomor)
                simpan_jadwal()
                if len(notif_list) == 0:
                    notif_list.append("ada")
                print("Berhasil dihapus!")
            else:
                print("Nomor salah! Itu bukan jadwal kelas " + kelas_admin)
        elif pilih == "7":
            break
        else:
            print("Pilihan tidak tersedia!")

# STUDY TRACKER - BACA & HITUNG
def baca_data_tracker():
    global nilai_list, ipk_list
    nilai_list = []
    ipk_list = []
    try:
        with open("Study Tracker.csv", "r", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)
            for data in reader:
                if len(data) == 6:
                    if data[0] == "Nilai":
                        nilai_list.append([data[1], data[2], float(data[3]), float(data[4]), float(data[5])])
                    elif data[0] == "IPK":
                        ipk_list.append([data[1], data[2], float(data[5])])
                elif len(data) == 5:
                    if data[0] == "Nilai":
                        nilai_list.append(["", data[1], float(data[2]), float(data[3]), float(data[4])])
                    elif data[0] == "IPK":
                        ipk_list.append(["", data[1], float(data[4])])
    except:
        pass

def hitung_nilai(kuis, uts, uas):
    akhir = (kuis * 0.2) + (uts * 0.3) + (uas * 0.5)
    huruf = "E"
    if akhir >= 80:
        huruf = "A"
    elif akhir >= 70:
        huruf = "B"
    elif akhir >= 60:
        huruf = "C"
    elif akhir >= 50:
        huruf = "D"
    return akhir, huruf

def hitung_predikat(ipk):
    predikat = "Sangat Kurang, Semangat!"
    if ipk >= 3.5:
        predikat = "Sangat Bagus / Cumlaude"
    elif ipk >= 3.0:
        predikat = "Bagus"
    elif ipk >= 2.75:
        predikat = "Normal / Cukup"
    elif ipk >= 2.0:
        predikat = "Kurang"
    return predikat

def tampilkan_tracker_1_orang(nama_tampil):
    print("\n========================================")
    print("NAMA MAHASISWA : " + nama_tampil)
    print("========================================")
    print("--- NILAI ---")
    ada_nilai = False
    hitung = 1
    for nomor in range(len(nilai_list)):
        if nilai_list[nomor][0] == nama_tampil or nilai_list[nomor][0] == "":
            matkul = nilai_list[nomor][1]
            kuis = nilai_list[nomor][2]
            uts = nilai_list[nomor][3]
            uas = nilai_list[nomor][4]
            akhir, huruf = hitung_nilai(kuis, uts, uas)
            print(str(hitung) + ". " + matkul + " | Kuis: " + str(kuis) + " | UTS: " + str(uts) + " | UAS: " + str(uas) + " | Nilai Akhir: " + str(round(akhir, 2)) + " | Huruf: " + huruf)
            ada_nilai = True
            hitung = hitung + 1
    if not ada_nilai:
        print("Belum ada nilai!")
    print("--- RIWAYAT IPK ---")
    ada_ipk = False
    hitung_ipk = 1
    for nomor in range(len(ipk_list)):
        if ipk_list[nomor][0] == nama_tampil or ipk_list[nomor][0] == "":
            semester = ipk_list[nomor][1]
            ipk = ipk_list[nomor][2]
            predikat = hitung_predikat(ipk)
            print(str(hitung_ipk) + ". Semester " + semester + " | IPK: " + str(ipk) + " | Predikat: " + predikat)
            ada_ipk = True
            hitung_ipk = hitung_ipk + 1
    if not ada_ipk:
        print("Belum input IPK!")

def urutkan_mahasiswa(semua):
    urut = []
    for data in semua:
        urut.append(data)
    for i in range(len(urut)):
        for j in range(len(urut) - 1):
            if urut[j]["Kelas"] > urut[j + 1]["Kelas"]:
                temp = urut[j]
                urut[j] = urut[j + 1]
                urut[j + 1] = temp
    return urut

# MENU ADMIN
def menu_admin():
    while True:
        print("\n===== MENU ADMIN =====")
        print("1. Lihat data mahasiswa")
        print("2. Atur jadwal kuliah mahasiswa")
        print("3. Lihat Study Tracker mahasiswa")
        print("4. Keluarkan mahasiswa")
        print("5. Logout")
        pilihan = input("Pilih menu: ")
        if pilihan == "1":
            semua = baca_csv("akun.csv")
            urut = urutkan_mahasiswa(semua)
            print("\nDATA MAHASISWA UNIDAY")
            print("No | Nama | NIM | Username | Kelas | Prodi | Fakultas | Status")
            for nomor in range(len(urut)):
                data = urut[nomor]
                print(str(nomor + 1) + " | " + data["Nama"] + " | " + data["NIM"] + " | " + data["Username"] + " | " + data["Kelas"] + " | " + data["Prodi"] + " | " + data["Fakultas"] + " | " + data["Status"])
            print("Jumlah Mahasiswa: " + str(len(urut)))
        elif pilihan == "2":
            atur_jadwal_admin()
        elif pilihan == "3":
            print("\n===== STUDY TRACKER MAHASISWA (ADMIN LIHAT SAJA) =====")
            baca_data_tracker()
            semua_mhs = baca_csv("akun.csv")
            if len(semua_mhs) == 0:
                print("Belum ada mahasiswa.")
            else:
                for data_mhs in semua_mhs:
                    tampilkan_tracker_1_orang(data_mhs["Nama"])
        elif pilihan == "4":
            semua = baca_csv("akun.csv")
            urut = urutkan_mahasiswa(semua)
            if len(urut) == 0:
                print("Belum ada mahasiswa.")
            else:
                print("\n===== KELUARKAN MAHASISWA =====")
                for nomor in range(len(urut)):
                    data = urut[nomor]
                    print(str(nomor + 1) + ". " + data["Nama"] + " - NIM: " + data["NIM"] + " - Kelas " + data["Kelas"] + " - " + data["Status"])
                pilih = int(input("Pilih nomor mahasiswa yang dikeluarkan: ")) - 1
                if pilih >= 0 and pilih < len(urut):
                    nama_keluar = urut[pilih]["Nama"]
                    urut[pilih]["Status"] = "Dikeluarkan"
                    tulis_csv("akun.csv", ["Nama", "NIM", "Username", "Password", "Prodi", "Fakultas", "Kelas", "Status"], semua)
                    print("\n" + nama_keluar + " berhasil dikeluarkan! Dia tidak bisa login lagi.")
                else:
                    print("Nomor tidak ditemukan.")
        elif pilihan == "5":
            print("Admin berhasil logout!")
            break
        else:
            print("Pilihan tidak tersedia!")

# LOGIN ADMIN
def login_admin():
    print("\n===== LOGIN ADMIN =====")
    username = input("Masukkan username admin: ")
    password = input("Masukkan password admin: ")
    semua = baca_csv("admin.csv")
    if len(semua) == 0:
        print("Data admin tidak ditemukan. Cek file admin.csv!")
        return
    for data in semua:
        if data["Username"] == username and data["Password"] == password:
            print("\nLogin admin berhasil!")
            menu_admin()
            return
    print("\nUsername atau password admin salah!")

login_admin()