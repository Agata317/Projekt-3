

print("W starej stodole znalazłeś...")
print("wehikuł czasu")

imie = input("Podaj swoje imię: ")

print("1 - Cofasz się do przeszłości.")
print("2 - Idziesz do przyszłości.")
wybor = input("Wybierz 1 lub 2: ")

if wybor == "1":
    print("Jesteś w epoce lodowcowej.")
    print("1 - Idziesz do jaskini.")
    print("2 - Ruszasz zwiedzać okolicę.")
    wybor = input("Wybierz 1 lub 2: ")

    if wybor == "1":
        print("W jaskini spotykasz grupę prymitywnych ludzi.")
        print("1 - Próbujesz się z nimi porozumieć.")
        print("2 - Pokazujesz im jak rozpalić ogień.")
        wybor = input("Wybierz 1 lub 2: ")

        if wybor == "1":
            print(f"{imie}! Przecież oni cię nie rozumieją!")
            print("Czując zagrożenie prymitywni ludzie zabijają cię.")
            print("Koniec gry.")
        elif wybor == "2":
            print("Prymitywni ludzie przestraszyli się ognia.")
            print("Czując zagrożenie prymitywni ludzie zabijają cię.")
            print("Koniec gry.")
        else:
            print("Nieprawidłowy wybór.")

    elif wybor == "2":
        print("Idziesz przez zamarzniętą dolinę.")
        print("Nagle przed tobą pojawia się mamut.")
        wybor = input("Co robisz?\n"
                      "w - walczę\n"
                      "u - uciekam: ")

        if wybor == "w":
            print(f"{imie}! To zły pomysł napadać na mamuta bez broni!")
            print("Mamut cię zjada.")
            print("Koniec gry.")
        elif wybor == "u":
            print("Udało ci się uciec!")
            print("Nagle przed tobą pojawia się dziura.")
            wybor = input("Co robisz?\n"
                          "s - skaczesz\n"
                          "k - kontynuujesz chodzenie: ")

            if wybor == "s":
                print("Gratulacje! Udało ci się przeżyć!")
                print("Wygrywasz grę!")
            elif wybor == "k":
                print("Otoczony lodem zamarzasz na śmierć...")
                print("Koniec gry.")
            else:
                print("Nieprawidłowy wybór.")
        else:
            print("Nieprawidłowy wybór.")
    else:
        print("Nieprawidłowy wybór.")

elif wybor == "2":
    print("Jesteś w przyszłości.")
    print("1 - Idziesz do miasta.")
    print("2 - Ruszasz zwiedzać okolicę.")
    wybor = input("Wybierz 1 lub 2: ")

    if wybor == "1":
        print("W mieście spotykasz grupę ludzi.")
        print("Świat pogrążony jest w chaosie.")
        print("1 - Idziesz do sklepu.")
        print("2 - Idziesz się schować.")
        wybor = input("Wybierz 1 lub 2: ")

        if wybor == "1":
            print("W sklepie spotykasz zombie.")
            wybor = input("Co robisz?\n"
                          "w - walczę\n"
                          "u - uciekam: ")

            if wybor == "w":
                print(f"{imie}! To zły pomysł walczyć z zombie bez broni!")
                print("Zombie cię zjada.")
                print("Koniec gry.")
            elif wybor == "u":
                print("Udało ci się uciec!")
                print("Nagle przed tobą pojawia się dziura.")
                wybor = input("s - skaczesz\nk - idziesz dalej: ")

                if wybor == "s":
                    print("Gratulacje! Wygrywasz grę!")
                elif wybor == "k":
                    print("Dopada cię tuzin zombie.")
                    print("Koniec gry.")
                else:
                    print("Nieprawidłowy wybór.")
            else:
                print("Nieprawidłowy wybór.")

        elif wybor == "2":
            print("Chowasz się w szopie.")
            print("Spotykasz dziewczynę, która mówi, że jest twoją córką.")
            print("1 - Wierzę jej.")
            print("2 - Uciekam.")
            wybor = input("Wybierz 1 lub 2: ")

            if wybor == "1":
                print("Dziewczyna chce cię zabić.")
                print("Koniec gry.")
            elif wybor == "2":
                print("Uciekasz, ale dopada cię zombie.")
                print("Koniec gry.")
            else:
                print("Nieprawidłowy wybór.")
        else:
            print("Nieprawidłowy wybór.")

    elif wybor == "2":
        print("Idziesz do laboratorium.")
        print("Spotykasz naukowca.")
        print("1 - Rozmawiasz z nim.")
        print("2 - Szukasz informacji sam.")
        wybor = input("Wybierz 1 lub 2: ")

        if wybor == "1":
            print("Świat zniszczył wirus.")
            print("1 - Wracasz do teraźniejszości.")
            print("2 - Zostajesz w przyszłości.")
            wybor = input("Wybierz 1 lub 2: ")

            if wybor == "1":
                print("Ratujesz świat!")
                print("Wygrywasz grę!")
            elif wybor == "2":
                print("Naukowiec zabija cię.")
                print("Koniec gry.")
            else:
                print("Nieprawidłowy wybór.")

        elif wybor == "2":
            print("Dowiadujesz się prawdy o wirusie.")
            print("1 - Wracasz do teraźniejszości.")
            print("2 - Zostajesz w przyszłości.")
            wybor = input("Wybierz 1 lub 2: ")

            if wybor == "1":
                print("Ratujesz świat!")
                print("Wygrywasz grę!")
            elif wybor == "2":
                print("Umierasz z głodu.")
                print("Koniec gry.")
            else:
                print("Nieprawidłowy wybór.")
        else:
            print("Nieprawidłowy wybór.")
    else:
        print("Nieprawidłowy wybór.")

else:
    print("Nieprawidłowy wybór.")

print("Koniec gry.")
print("Dziękuję za grę!")
                              


               
            
