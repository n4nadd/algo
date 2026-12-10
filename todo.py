import csv
import textwrap
from datetime import datetime
#csv: Membaca dan menyimpan data ke file CSV.
#textwrap: Mengatur teks panjang agar turun ke baris berikutnya sehingga tabel rapi.
#datetime: Memvalidasi dan mengatur format tanggal deadline.

def baca_csv(nama_file):
#def: untuk membuat fungsi
#nama_file: Parameter nama file yang akan dibaca.
    hasil = []
#hasil: Menyiapkan list kosong untuk menampung data.
    try:
#try: memcoba menjalankan perintah
        with open(nama_file, "r", newline="") as file:
#with open: Membuka file dalam mode membaca.
            reader = csv.DictReader(file)
#csv.DictReader(): Membaca CSV dalam bentuk dictionary berdasarkan nama kolom.
            for data in reader:
                hasil.append(data)  
    except FileNotFoundError:
        hasil = [] 

# TULIS CSV
def tulis_csv(nama_file, kolom, semua_data):
    with open(nama_file, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=kolom)
        writer.writeheader()
        writer.writerows(semua_data)

# TO-DO LIST
def todo_list(nama):
#membuat fungsi 
    while True:
        print("\n========================================")
        print("          UNIDAY - TO-DO LIST")
        print("       UNIVERSITY DAILY ACTIVITY")
        print("========================================")
        print("1. Add New Task")
        print("2. My Task List")
        print("3. Task Checklist")
        print("4. Delete Task")
        print("5. Kembali ke Beranda....")
        print("========================================")
        pilihan = input("Pilih menu (1-5): ")
        if pilihan == "1":
            print("\n" + "=" * 110)
            print("        UNIDAY - ADD NEW TASK")
            print("          Track Your Daily Tasks")
            print("=" * 110)
            tugas = input("Nama Tugas       : ")
            matkul = input("Mata Kuliah      : ")
            deskripsi = input("Deskripsi Tugas  : ")
            prioritas = input("Prioritas (Tinggi/Sedang/Rendah): ")
            # Meminta deadline tugas
            while True:
                try: 
                    deadline = input("Deadline (DD-MM-YYYY): ")
                    tanggal = datetime.strptime(deadline, "%d-%m-%Y")
                     # Mengubah string menjadi objek tanggal.
                     # Sekaligus memeriksa validitas tanggal.
                    deadline = tanggal.strftime("%d-%m-%Y")
                     # Mengubah kembali tanggal ke format DD-MM-YYYY.
                    break
                except ValueError:
                    print("Tanggal tidak valid! Silakan masukkan kembali.")
            with open("todo.csv", "a", newline="") as file:
                writer = csv.writer(file)
                if file.tell() == 0:
                    writer.writerow(["Nama", "Tugas", "Mata Kuliah", "Deskripsi", "Deadline", "Prioritas", "Status"])
                writer.writerow([nama, tugas, matkul, deskripsi, deadline, prioritas, "Belum Selesai"])
            print("\nTugas berhasil ditambahkan!")

        elif pilihan == "2":
            print("\n" + "=" * 110)
            print("                  UNIDAY - MY TASK LIST - " + nama)
            print("                    Track Your Daily Tasks")
            print("=" * 110)
            semua = baca_csv("todo.csv")
            daftar_tugas = []
            for data in semua:
                if data["Nama"] == nama:
                    daftar_tugas.append(data)
            if len(daftar_tugas) == 0:
                print("\nBelum ada tugas yang ditambahkan.")
            else:
                print(f"{'NO':<5} {'TUGAS':<17} {'MATKUL':<17} {'DESKRIPSI':<22} {'DEADLINE':<15} {'PRIORITAS':<15} {'STATUS'}")
                print("-" * 110)
                for nomor in range(len(daftar_tugas)):
                    data = daftar_tugas[nomor]
                    # Membungkus teks agar turun ke baris berikutnya
                    tugas = textwrap.wrap(data["Tugas"], width=16) or [""]
                    matkul = textwrap.wrap(data["Mata Kuliah"], width=16) or [""]
                    deskripsi = textwrap.wrap(data["Deskripsi"], width=21) or [""]
                    deadline = textwrap.wrap(data["Deadline"], width=14) or [""]
                    prioritas = textwrap.wrap(data["Prioritas"], width=14) or [""]
                    status = textwrap.wrap(data["Status"], width=15) or [""]
                    # Menentukan jumlah baris berdasarkan teks terpanjang
                    jumlah_baris = max(
                        len(tugas), len(matkul), len(deskripsi),
                        len(deadline), len(prioritas), len(status)
                    )
                    for i in range(jumlah_baris):
                        print(
                            f"{nomor + 1 if i == 0 else '':<5} "
                            f"{tugas[i] if i < len(tugas) else '':<17} "
                            f"{matkul[i] if i < len(matkul) else '':<17} "
                            f"{deskripsi[i] if i < len(deskripsi) else '':<22} "
                            f"{deadline[i] if i < len(deadline) else '':<15} "
                            f"{prioritas[i] if i < len(prioritas) else '':<15} "
                            f"{status[i] if i < len(status) else ''}"
                        )
                print("-" * 110)
                print("Total Tugas: " + str(len(daftar_tugas)))
                print("=" * 110)
        elif pilihan == "3":
            print("\n" + "=" * 110)
            print("                    UNIDAY - TASK CHECKLIST")
            print("                     Track Your Daily Tasks")
            print("=" * 110)
            semua = baca_csv("todo.csv")
            daftar_tugas = []
            for data in semua:
                if data["Nama"] == nama:
                    daftar_tugas.append(data)
            if len(daftar_tugas) == 0:
                print("\nBelum ada tugas yang ditambahkan.")
            else:
                print(f"{'NO':<5} {'STATUS':<10} {'TUGAS':<25} {'MATKUL':<25} {'DEADLINE'}")
                print("-" * 110)
                for nomor in range(len(daftar_tugas)):
                    data = daftar_tugas[nomor]
                    tanda = "[ ]"
                    if data["Status"] == "Selesai":
                        tanda = "[V]"
                    print(f"{nomor + 1:<5} {tanda:<10} {data['Tugas'][:24]:<25} {data['Mata Kuliah'][:24]:<25} {data['Deadline']}")
                print("-" * 110)
            print("\nKeterangan: [ ] Belum Selesai | [V] Selesai")
            print("=" * 110)
            pilih = input("\nCentang nomor tugas (0 untuk kembali): ")
            if pilih != "0":
                pilih = int(pilih) - 1
                if pilih >= 0 and pilih < len(daftar_tugas):
                    daftar_tugas[pilih]["Status"] = "Selesai"
                    tulis_csv(
                        "todo.csv",
                        ["Nama", "Tugas", "Mata Kuliah", "Deskripsi",
                        "Deadline", "Prioritas", "Status"],
                        semua
                    )
                    print("\n[V] Tugas berhasil dicentang!")
                else:
                    print("\nNomor tugas tidak ditemukan.")
        elif pilihan == "4":
            print("\n" + "=" * 110)
            print("                    UNIDAY - DELETE TASK")
            print("                   Manage Your Daily Tasks")
            print("=" * 110)
            semua = baca_csv("todo.csv")
            daftar_tugas = []
            for data in semua:
                if data["Nama"] == nama:
                    daftar_tugas.append(data)
            if len(daftar_tugas) == 0:
                print("\nBelum ada tugas yang ditambahkan.")
            else:
                print(f"{'NO':<5} {'TUGAS':<17} {'MATKUL':<17} {'DESKRIPSI':<22} {'DEADLINE':<15} {'PRIORITAS':<15} {'STATUS'}")
                print("-" * 110)
                for nomor in range(len(daftar_tugas)):
                    data = daftar_tugas[nomor]
                    print(f"{nomor + 1:<5} {data['Tugas'][:16]:<17} {data['Mata Kuliah'][:16]:<17} {data['Deskripsi'][:21]:<22} {data['Deadline'][:14]:<15} {data['Prioritas'][:14]:<15} {data['Status']}")
                print("-" * 110)
                pilih = input("\nPilih nomor tugas yang ingin dihapus (0 untuk kembali): ")
                if pilih != "0":
                    pilih = int(pilih) - 1
                    if pilih >= 0 and pilih < len(daftar_tugas):
                        semua.remove(daftar_tugas[pilih])
                        tulis_csv(
                            "todo.csv",
                            ["Nama", "Tugas", "Mata Kuliah", "Deskripsi",
                            "Deadline", "Prioritas", "Status"],
                            semua
                        )  
                        print("\nTugas berhasil dihapus!")
                    else:
                        print("\nNomor tugas tidak ditemukan.")
        elif pilihan == "5":
            print("Kembali ke beranda...")
            break
        else:
            print("Pilihan tidak valid!")