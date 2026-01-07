#UAS nomor 5

usia=int(input('masukkan usia: '))

if usia <= 5:
    print('Balita')
elif usia <= 12:
    print('Anak-anak')
elif usia <= 17:
    print('Remaja')
elif usia <=59:
    print('Dewasa')
else:
    print('Lansia')