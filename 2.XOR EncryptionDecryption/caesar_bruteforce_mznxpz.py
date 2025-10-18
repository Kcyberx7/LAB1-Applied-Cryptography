# caesar_bruteforce_mznxpz.py
ct = "mznxpz"

FALLBACK_WORDS = {"rescue","the","and","is","in","on","for","of","an","pass","word","secret"}

def caesar_shift(s, shift):
    out = []
    for ch in s:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base - shift) % 26 + base))
        else:
            out.append(ch)
    return ''.join(out)

print("Ciphertext:", ct)
print("\nAll 26 shifts:")
for s in range(26):
    pt = caesar_shift(ct, s)
    marker = "  <-- likely" if pt.lower() in FALLBACK_WORDS else ""
    print(f"{s:2d}: {pt}{marker}")
