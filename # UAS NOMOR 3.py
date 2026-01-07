# UAS NOMOR 3

def hitung_gaji(tarif_per_jam, jam_kerja_per_hari, hari_kerja):
    total_gaji = 0

    for hari in range(1, hari_kerja + 1):
        if jam_kerja_per_hari > 8:
            jam_normal = 8
            jam_lembur = jam_kerja_per_hari - 8
            gaji_harian = (jam_normal * tarif_per_jam) + \
                          (jam_lembur * tarif_per_jam * 1.5)
        else:
            gaji_harian = jam_kerja_per_hari * tarif_per_jam

        total_gaji += gaji_harian

    return total_gaji


# Input dari pengguna
tarif_per_jam = float(input("Masukkan tarif gaji per jam: "))
jam_kerja_per_hari = float(input("Masukkan jam kerja per hari: "))
hari_kerja = int(input("Masukkan jumlah hari kerja dalam sebulan: "))

# Hitung dan cetak total gaji
total = hitung_gaji(tarif_per_jam, jam_kerja_per_hari, hari_kerja)
print("Total gaji bulanan:", total)