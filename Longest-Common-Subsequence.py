def solve_lcs(X, Y):
    m = len(X)
    n = len(Y)
    # 1. Inisialisasi tabel DP (L) dengan ukuran (m+1) x (n+1)
    L = [[0 for _ in range(n + 1)] for _ in range(m + 1)]
    # 2. Proses pengisian tabel (Bottom-Up)
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                L[i][j] = L[i - 1][j - 1] + 1
            else:
                L[i][j] = max(L[i - 1][j], L[i][j - 1])
    panjang_lcs = L[m][n]
    # 3. Rekonstruksi string LCS (Traceback)
    string_lcs = ""
    i, j = m, n
    while i > 0 and j > 0:
        if X[i - 1] == Y[j - 1]:
            string_lcs = X[i - 1] + string_lcs  # Tambahkan ke depan
            i -= 1
            j -= 1
        elif L[i - 1][j] > L[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return panjang_lcs, string_lcs

# === Eksekusi Studi Kasus ===

# X = "GACTACGAAGTT"
# Y = "TGGTACTCTAAGG"

X = input("Masukkan Sekuens X: ").strip()
Y = input("Masukkan Sekuens Y: ").strip()

panjang, lcs = solve_lcs(X, Y)

print(f"--- Hasil Analisis LCS ---")
print(f"Sekuens X: {X} (Panjang {len(X)})")
print(f"Sekuens Y: {Y} (Panjang {len(Y)})")
print("-" * 28)
print(f"Panjang LCS Ditemukan: {panjang}")
print(f"String LCS Ditemukan : {lcs}")
