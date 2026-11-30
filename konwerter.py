CYFRY = "0123456789ABCDEF"
MIN_L, MAX_L = 0, 65535

def dec_na_system(liczba, podstawa):
    if liczba == 0:
        return "0"
    wynik = ""
    while liczba > 0:
        wynik = CYFRY[liczba % podstawa] + wynik
        liczba = liczba // podstawa
    return wynik

def grupuj_bity(bity):
    reszta = len(bity) % 4
    if reszta != 0:
        bity = "0" * (4 - reszta) + bity
    grupy = []
    for i in range(0, len(bity), 4):
        grupy.append(bity[i:i + 4])
    return " ".join(grupy)

def sprawdz_liczbe(tekst, minimum, maksimum):
    tekst = tekst.strip()
    try:
        wartosc = int(tekst)
    except ValueError:
        return None, "podana wartosc nie jest liczba calkowita"
    if wartosc < minimum or wartosc > maksimum:
        return None, "wprowadz liczbe z zakresu {}..{}".format(minimum, maksimum)
    return wartosc, None

def sprawdz_wybor(tekst, dozwolone):
    w = tekst.strip().upper()
    if w in dozwolone:
        return w, None
    return None, "wybierz jedna z opcji: {}".format(", ".join(dozwolone))

def wczytaj_liczbe(komunikat, minimum, maksimum):
    while True:
        tekst = input(komunikat)
        wartosc, blad = sprawdz_liczbe(tekst, minimum, maksimum)
        if blad is None:
            return wartosc
        print("  Blad: {}".format(blad))

def wczytaj_wybor(komunikat, dozwolone):
    while True:
        tekst = input(komunikat)
        wybor, blad = sprawdz_wybor(tekst, dozwolone)
        if blad is None:
            return wybor
        print("  Blad: {}".format(blad))

def test():
    for n in (0, 1, 2, 10, 15, 67, 69, 156, 1024, 1025, 2137, 65535):
        assert dec_na_system(n, 2) == bin(n)[2:], n
        assert dec_na_system(n, 16) == hex(n)[2:].upper(), n
    for b in ("-1", "65536", "abc", "12.5", ""):
        wartosc, blad = sprawdz_liczbe(b, MIN_L, MAX_L)
        assert wartosc is None, b
        assert blad is not None, b
    for tekst, oczekiwana in (("0", 0), ("156", 156), ("65535", 65535), (" 42 ", 42)):
        assert sprawdz_liczbe(tekst, MIN_L, MAX_L) == (oczekiwana, None), tekst
    assert sprawdz_wybor("b", ["B", "H"]) == ("B", None)
    assert sprawdz_wybor("x", ["B", "H"])[0] is None
    assert sprawdz_wybor("", ["D", "N", "K"])[0] is None
    assert grupuj_bity("0") == "0000"
    assert grupuj_bity("10011100") == "1001 1100"
    print("Testy OK")

def main():
    print("=== Konwerter systemow liczbowych ===")
    liczba = wczytaj_liczbe("Podaj liczbe dziesietna ({}-{}): ".format(MIN_L, MAX_L), MIN_L, MAX_L)
    while True:
        system = wczytaj_wybor("Na jaki system? [B] binarny, [H] szesnastkowy: ", ["B", "H"])
        while True:
            if system == "B":
                bity = dec_na_system(liczba, 2)
                print("  {} (DEC) = {} (BIN)".format(liczba, grupuj_bity(bity)))
            else:
                hex_str = dec_na_system(liczba, 16)
                print("  {} (DEC) = {} (HEX)".format(liczba, hex_str))
            dalej = wczytaj_wybor("[D] drugi system, [N] nowa liczba, [K] koniec: ", ["D", "N", "K"])
            if dalej == "D":
                system = "H" if system == "B" else "B"
                continue
            break
        if dalej == "K":
            print("koniec dzialania programu")
            break
        if dalej == "N":
            liczba = wczytaj_liczbe("Podaj liczbe dziesietna ({}-{}): ".format(MIN_L, MAX_L), MIN_L, MAX_L)

test()
main()
