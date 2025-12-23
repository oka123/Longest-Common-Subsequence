import time
import random
import string

def solve_lcs(X, Y):
    m = len(X)
    n = len(Y)
    basic_op_counter = 0
    # 1. Inisialisasi tabel DP (L) dengan ukuran (m+1) x (n+1)
    L = [[0 for _ in range(n + 1)] for _ in range(m + 1)]
    # 2. Proses pengisian tabel (Bottom-Up)
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            basic_op_counter += 1
            if X[i - 1] == Y[j - 1]:
                L[i][j] = L[i - 1][j - 1] + 1
            else:
                L[i][j] = max(L[i - 1][j], L[i][j - 1])
    panjang_lcs = L[m][n]
    # 3. Rekonstruksi string LCS (Traceback)
    string_lcs = ""
    # i, j = m, n
    # while i > 0 and j > 0:
    #     if X[i - 1] == Y[j - 1]:
    #         string_lcs = X[i - 1] + string_lcs  # Tambahkan ke depan
    #         i -= 1
    #         j -= 1
    #     elif L[i - 1][j] > L[i][j - 1]:
    #         i -= 1
    #     else:
    #         j -= 1
    return panjang_lcs, string_lcs, basic_op_counter

def generate_random_string(length):
    """
    Membuat string acak (misal, A, C, G, T) dengan panjang 'length'.
    """
    # Kita gunakan 4 karakter (seperti studi kasus bioinformatika)
    # untuk membuat pencocokan (match) lebih sering terjadi.
    characters = 'ACGT' 
    return ''.join(random.choices(characters, k=length))

experiment_cases = [
    (5, 5),
    (10, 8),
    (12, 13),  # Kasus dari studi kasus Anda
    (20, 20),
    (30, 40),
    (50, 50),
    (100, 100),
    (200, 300),
    (500, 500),
    (1000, 1000)
]

print(f"{'No.':<5} | {'Ukuran Input (m, n)':<20} | {'Jml. Basic Operation':<22} | {'Running Time (detik)':<20}")
print("-" * 71)

# 3. Jalankan loop eksperimen
for i, (m, n) in enumerate(experiment_cases, 1):
    
    # Buat string acak baru untuk setiap percobaan
    X = generate_random_string(m)
    Y = generate_random_string(n)
    
    # Hitung jumlah operasi teoretis
    basic_ops = m * n
    
    # Mulai timer
    start_time = time.perf_counter()
    
    # Jalankan fungsi LCS
    # (Kita panggil fungsi solve_lcs, tapi kita tidak perlu menangkap 
    #  hasilnya jika kita percaya perhitungan 'basic_ops' kita)
    
    # Jika Anda ingin memverifikasi basic_ops dari fungsi:
    # op_count_verified = solve_lcs(X, Y)
    
    # Jika kita hanya ingin mengukur waktu eksekusi (lebih umum):
    # Kita jalankan fungsi yang sedikit dimodifikasi yang 
    # hanya melakukan fase 1 (pengisian tabel), karena itu yang dominan.
    
    # Untuk kesederhanaan, kita akan jalankan fungsi penuh
    solve_lcs(X, Y) 
    
    # Hentikan timer
    end_time = time.perf_counter()
    
    # Hitung durasi
    running_time = end_time - start_time
    
    # Cetak hasil untuk baris ini
    print(f"{i:<5} | {f'({m}, {n})':<20} | {basic_ops:<22,} | {running_time:<20.6f}")

print("\nCatatan: Percobaan selesai.")
print("Running time akan bervariasi setiap kali dijalankan dan tergantung spesifikasi komputer.")
print("Perhatikan bagaimana waktu (kolom terakhir) bertumbuh drastis (kuadratik) seiring naiknya Jml. Basic Operation.")

# === Eksekusi Studi Kasus ===

# X = "GACTACGAAGTT"
# Y = "TGGTACTCTAAGG"

# X = input("Masukkan Sekuens X: ").strip()
# Y = input("Masukkan Sekuens Y: ").strip()

# panjang, lcs, op_count = solve_lcs(X, Y)

# print(f"--- Hasil Analisis LCS ---")
# print(f"Sekuens X: {X} (Panjang m = {len(X)})")
# print(f"Sekuens Y: {Y} (Panjang n = {len(Y)})")
# print("-" * 28)
# print(f"Panjang LCS Ditemukan: {panjang}")
# print(f"String LCS Ditemukan : {lcs}")
# print("-" * 28)
# print(f"--- BUKTI BASIC OPERATION ---")
# print(f"Total Perbandingan Karakter (m * n): {len(X) * len(Y)}")
# print(f"Basic Operation Dihitung (Counter): {op_count}")