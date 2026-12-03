"""Explain the binary Jacobi algorithm without changing the sampled witness."""


def jacobi_trace(a: int, n: int, limit: int = 32) -> tuple[int, list[tuple[str, str, str]], bool]:
    """Return the symbol, a bounded list of transformations, and truncation flag."""
    if n <= 0 or n % 2 == 0 or limit < 1:
        raise ValueError("n must be positive and odd; limit must be positive")
    a %= n
    sign = 1
    rows = []
    truncated = False

    def record(rule: str, formula: str, explanation: str) -> None:
        nonlocal truncated
        if len(rows) < limit:
            rows.append((rule, formula, explanation))
        else:
            truncated = True

    while a:
        if a % 2 == 0:
            power = (a & -a).bit_length() - 1
            a >>= power
            remainder = n % 8
            if remainder in (3, 5) and power % 2:
                sign = -sign
            record("Yakobi: 2 darajasini ajratish", f"2^{power}; n mod 8 = {remainder}; ishora = {sign}",
                   "n mod 8 = 3 yoki 5 va ikkilik daraja toq bo‘lsa, ishora almashadi.")
        if a == 1:
            return sign, rows, truncated
        ar, nr = a % 4, n % 4
        if ar == nr == 3:
            sign = -sign
        a, n = n % a, a
        record("Yakobi: o‘rin almashtirish", f"a mod 4 = {ar}; n mod 4 = {nr}; ishora = {sign}; yangi a = {a}; yangi n = {n}",
               "Ikkala qoldiq 3 bo‘lsa, ishora almashadi. So‘ng surat modul bo‘yicha qisqartiriladi.")
    return (sign if n == 1 else 0), rows, truncated
