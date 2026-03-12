import random
from datetime import datetime

def main():    
    riwayat_suhu = []

    print(f"--- Aplikasi Pemantau Cuaca ---")
    print(f"Waktu : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    for i in range(1, 4):
        suhu_skrg = random.randint(15, 40) 
        riwayat_suhu.append(suhu_skrg)
        print(f"Pengecekan dengan alat-{i}: {suhu_skrg}°C")

    rata_rata = sum(riwayat_suhu) / len(riwayat_suhu)
    print(f"\nRata-rata suhu saat ini: {rata_rata:.1f}°C")

    if rata_rata > 30:
        cuaca = "Cuaca sedang panas."
    elif 20 <= rata_rata <= 30:
        cuaca = "Cuaca cerah berawan."
    else:
        cuaca = "Cuaca terasa dingin."

    print(f"Saat ini {cuaca}")

if __name__ == "__main__":
    main()