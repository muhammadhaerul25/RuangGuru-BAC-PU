"""Validator silogisme kategorik berbasis model-checking (brute force).

Setiap pernyataan dikodekan sebagai (bentuk, S, P) dengan bentuk:
  A = Semua S adalah P       E = Tidak ada S yang P
  I = Sebagian S adalah P    O = Sebagian S bukan P

Sebuah kesimpulan DINYATAKAN VALID bila benar di SEMUA model yang
memenuhi premis. Pengujian dilakukan dalam dua tafsir:
  - Boolean      : "Semua S adalah P" TIDAK menjamin S ada (aturan materi ini).
  - Import eksistensial : setiap kategori diasumsikan tidak kosong.
Agar soal tidak ambigu, kunci jawaban harus valid di KEDUA tafsir, dan
semua pengecoh harus tidak valid di KEDUA tafsir.
"""
import itertools


def _terms(stmts):
    t = []
    for _, s, p in stmts:
        for x in (s, p):
            if x not in t:
                t.append(x)
    return t


def _holds(stmt, inhabited, idx):
    f, s, p = stmt
    si, pi = idx[s], idx[p]
    if f == "A":
        return not any(r[si] and not r[pi] for r in inhabited)
    if f == "E":
        return not any(r[si] and r[pi] for r in inhabited)
    if f == "I":
        return any(r[si] and r[pi] for r in inhabited)
    if f == "O":
        return any(r[si] and not r[pi] for r in inhabited)
    raise ValueError(f)


def entails(premises, concl, existential_import=False):
    terms = _terms(list(premises) + [concl])
    idx = {t: i for i, t in enumerate(terms)}
    n = len(terms)
    regions = list(itertools.product([0, 1], repeat=n))
    satisfiable = False
    for mask in range(1 << len(regions)):
        inh = [regions[i] for i in range(len(regions)) if mask >> i & 1]
        if existential_import and not all(any(r[j] for r in inh) for j in range(n)):
            continue
        if all(_holds(p, inh, idx) for p in premises):
            satisfiable = True
            if not _holds(concl, inh, idx):
                return False
    return satisfiable  # premis kontradiktif -> dianggap bermasalah


def satisfiable(premises, existential_import=False):
    terms = _terms(premises)
    idx = {t: i for i, t in enumerate(terms)}
    n = len(terms)
    regions = list(itertools.product([0, 1], repeat=n))
    for mask in range(1 << len(regions)):
        inh = [regions[i] for i in range(len(regions)) if mask >> i & 1]
        if existential_import and not all(any(r[j] for r in inh) for j in range(n)):
            continue
        if all(_holds(p, inh, idx) for p in premises):
            return True
    return False


def option_truth(premises, opt, ei):
    """Kembalikan True bila pernyataan opsi 'pasti benar' menurut premis."""
    kind = opt[0]
    if kind == "STMT":                       # ("STMT", (f,s,p))
        return entails(premises, opt[1], ei)
    if kind == "NONE":                       # ("NONE", S, P): tak ada konklusi S-P yang valid
        s, p = opt[1], opt[2]
        for a, b in ((s, p), (p, s)):
            for f in "AEIO":
                if entails(premises, (f, a, b), ei):
                    return False
        return True
    if kind == "SET":                        # ("SET", {"I","II"}, {"I":(f,s,p),...})
        valid = {k for k, st in opt[2].items() if entails(premises, st, ei)}
        return valid == opt[1]
    raise ValueError(kind)


def check_question(q):
    """Return list of (letter, truth_boolean, truth_ei). Raises bila tak konsisten."""
    lg = q["logic"]
    prem = lg["premises"]
    res = []
    assert satisfiable(prem, False) and satisfiable(prem, True), f"Q{q['no']}: premis tidak konsisten"
    for letter, opt in lg["options"].items():
        res.append((letter, option_truth(prem, opt, False), option_truth(prem, opt, True)))
    return res
