# caesar_wordlist_score.py
"""
Caesar solver that scores each shift by how many English words appear.
Usage:
  - Run without args: python caesar_wordlist_score.py
  - Provide a ciphertext file: python caesar_wordlist_score.py -i ciphertext.txt
  - Provide a wordlist (one word per line): python caesar_wordlist_score.py -w words.txt
"""

import argparse
import string
from collections import Counter

DEFAULT_CT = "Hvs Eiwqy Pfckb Tcl Xiadg Cjsf Hvs Zonm Rcu."

# small fallback common-word set (used if no wordlist provided)
FALLBACK_WORDS = {
    "the","be","to","of","and","a","in","that","have","i","it","for","not","on",
    "with","he","as","you","do","at","this","but","his","by","from","they","we",
    "say","her","she","or","an","will","my","one","all","would","there","their",
    "what","so","up","out","if","about","who","get","which","go","me","when","make",
    "can","like","time","no","just","him","know","take","people","into","year",
    "your","good","some","could","them","see","other","than","then","now","look",
    "only","come","its","over","think","also","back","after","use","two","how",
    "our","work","first","well","way","even","new","want","because","any","these",
    "give","day","most","us","quick","brown","fox","jumps","lazy","dog"
}

def load_wordlist(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            words = {w.strip().lower() for w in f if w.strip()}
            if words:
                return words
    except Exception:
        pass
    return None

def caesar_shift(s, shift):
    out = []
    for ch in s:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base - shift) % 26 + base))
        else:
            out.append(ch)
    return ''.join(out)

def tokenize(s):
    # split on whitespace and strip punctuation
    tokens = []
    for part in s.split():
        tok = part.strip(string.punctuation + "“”‘’\"'")
        if tok:
            tokens.append(tok.lower())
    return tokens

def score_candidate(plaintext, wordset):
    tokens = tokenize(plaintext)
    if not tokens:
        return 0.0, 0  # (score_percent, match_count)
    matches = sum(1 for t in tokens if t in wordset)
    return matches / len(tokens) * 100.0, matches

def main():
    p = argparse.ArgumentParser(description="Caesar solver with wordlist scoring")
    p.add_argument("-i", "--input", help="file with ciphertext (default uses built-in)", default=None)
    p.add_argument("-w", "--wordlist", help="wordlist file (one word per line)", default=None)
    args = p.parse_args()

    if args.input:
        try:
            with open(args.input, "r", encoding="utf-8") as f:
                ct = f.read().strip()
        except Exception as e:
            print("Could not read input file, using default ciphertext. Error:", e)
            ct = DEFAULT_CT
    else:
        ct = DEFAULT_CT

    wordset = None
    if args.wordlist:
        wordset = load_wordlist(args.wordlist)
        if wordset:
            print(f"Loaded {len(wordset)} words from {args.wordlist}")
        else:
            print("Could not load provided wordlist, falling back to built-in common words.")
    if not wordset:
        # try common system dictionaries (optional)
        for candidate in ("/usr/share/dict/words", "/usr/dict/words"):
            wl = load_wordlist(candidate)
            if wl:
                wordset = wl
                print(f"Loaded {len(wordset)} words from system dictionary: {candidate}")
                break

    if not wordset:
        wordset = FALLBACK_WORDS
        print(f"Using built-in fallback wordlist ({len(wordset)} words).")

    # try all 26 shifts
    results = []
    for s in range(26):
        pt = caesar_shift(ct, s)
        score_pct, match_count = score_candidate(pt, wordset)
        results.append((s, score_pct, match_count, pt))

    # sort by score then by raw matches
    results.sort(key=lambda x: (x[1], x[2]), reverse=True)

    print("\nTop candidates (sorted by percent of tokens found in wordlist):\n")
    for s, pct, matches, pt in results[:6]:
        print(f"Shift {s:2d} — {pct:5.1f}% ({matches} matches) — {pt}")

    best = results[0]
    print("\nBest candidate:")
    print(f"Shift {best[0]} — {best[1]:.1f}% ({best[2]} matches)")
    print(best[3])

if __name__ == "__main__":
    main()
