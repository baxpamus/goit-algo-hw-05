import timeit


def build_shift_table(pattern):
    table = {}
    m = len(pattern)
    for i, ch in enumerate(pattern[:-1]):
        table[ch] = m - i - 1
    table.setdefault(pattern[-1], m)
    return table

def boyer_moore(text, pattern):
    shift = build_shift_table(pattern)
    i = 0
    while i <= len(text) - len(pattern):
        j = len(pattern) - 1
        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1
        if j < 0:
            return i
        i += shift.get(text[i + len(pattern) - 1], len(pattern))
    return -1



def compute_lps(pattern):
    lps = [0] * len(pattern)
    j = 0
    for i in range(1, len(pattern)):
        while j > 0 and pattern[i] != pattern[j]:
            j = lps[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
            lps[i] = j
    return lps

def kmp(text, pattern):
    lps = compute_lps(pattern)
    j = 0
    for i in range(len(text)):
        while j > 0 and text[i] != pattern[j]:
            j = lps[j - 1]
        if text[i] == pattern[j]:
            j += 1
        if j == len(pattern):
            return i - j + 1
    return -1



def rabin_karp(text, pattern):
    p_hash = hash(pattern)
    m = len(pattern)
    for i in range(len(text) - m + 1):
        if hash(text[i:i+m]) == p_hash:
            return i
    return -1



with open("стаття 1.txt", encoding="cp1251") as f:
    text1 = f.read()

with open("стаття 2 (1).txt", encoding="utf-8") as f:
    text2 = f.read()

patterns = ["алгоритм", "фейковийпідрядок"]

algorithms = {
    "Boyer–Moore": boyer_moore,
    "KMP": kmp,
    "Rabin–Karp": rabin_karp
}

for name, algo in algorithms.items():
    print(f"\n{name}")
    for p in patterns:
        t = timeit.timeit(lambda: algo(text1, p), number=10)
        print(f"  pattern '{p}': {t:.6f} s")