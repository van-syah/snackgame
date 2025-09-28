print("=== Program Nilai Mahasiswa ===")

# List untuk menyimpan data mahasiswa
data_mahasiswa = []

# Input jumlah mahasiswa
jumlah_mhs = int(input("Masukkan jumlah mahasiswa: "))

# Perulangan input data
for i in range(1, jumlah_mhs + 1):
    print(f"\nData Mahasiswa ke-{i}")
    nama = input("Masukkan nama mahasiswa: ")
    nilai = int(input("Masukkan nilai (0-100): "))

    # Percabangan untuk menentukan grade
    if nilai >= 85:
        grade = "A"
    elif nilai >= 70:
        grade = "B"
    elif nilai >= 55:
        grade = "C"
    elif nilai >= 40:
        grade = "D"
    else:
        grade = "E"

    # Simpan ke dalam list
    data_mahasiswa.append([nama, nilai, grade])

# Cetak tabel hasil
print("\n=== Daftar Nilai Mahasiswa ===")
print("{:<4} {:<20} {:<10} {:<6}".format("No", "Nama", "Nilai", "Grade"))
print("-" * 42)

for i, mhs in enumerate(data_mahasiswa, start=1):
    print("{:<4} {:<20} {:<10} {:<6}".format(i, mhs[0], mhs[1], mhs[2]))

print("-" * 42)
print("Total mahasiswa:", jumlah_mhs)

# ============================
# Statistik Nilai
# ============================
mahasiswa_tertinggi = max(data_mahasiswa, key=lambda x: x[1])
mahasiswa_terendah = min(data_mahasiswa, key=lambda x: x[1])
rata_rata = sum(m[1] for m in data_mahasiswa) / jumlah_mhs

print("\n=== Statistik Nilai ===")
print(f"Mahasiswa dengan nilai tertinggi: {mahasiswa_tertinggi[0]} ({mahasiswa_tertinggi[1]}) Grade {mahasiswa_tertinggi[2]}")
print(f"Mahasiswa dengan nilai terendah : {mahasiswa_terendah[0]} ({mahasiswa_terendah[1]}) Grade {mahasiswa_terendah[2]}")
print(f"Rata-rata nilai kelas           : {rata_rata:.77}")

# ============================
# Rata-rata per Grade
# ============================
print("\n=== Rata-rata per Grade ===")
grade_dict = {"A": [], "B": [], "C": [], "D": [], "E": []}

# Pisahkan nilai sesuai grade
for m in data_mahasiswa:
    grade_dict[m[2]].append(m[1])

# Hitung rata-rata tiap grade
for g, nilai_list in grade_dict.items():
    if nilai_list:  # kalau ada mahasiswa dengan grade ini
        avg = sum(nilai_list) / len(nilai_list)
        print(f"Grade {g}: Rata-rata = {avg:.2f} dari {len(nilai_list)} mahasiswa")
    else:
        print(f"Grade {g}: Tidak ada mahasiswa")

# ============================
# Fitur Pencarian Mahasiswa
# ============================
while True:
    cari = input("\nMasukkan nama mahasiswa yang ingin dicari (atau ketik 'selesai'): ")

    if cari.lower() == "selesai":
        break

    ditemukan = False
    for mhs in data_mahasiswa:
        if mhs[0].lower() == cari.lower():  # cocokkan nama tanpa case sensitive
            print(f"\nHasil Pencarian:")
            print(f"Nama  : {mhs[0]}")
            print(f"Nilai : {mhs[1]}")
            print(f"Grade : {mhs[2]}")
            ditemukan = True
            break

    if not ditemukan:
        print(f"Mahasiswa dengan nama '{cari}' tidak ditemukan.")

print("\n=== Program Selesai ===")
