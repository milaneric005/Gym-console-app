from datetime import datetime, timedelta
from collections import defaultdict, Counter
def registracija():
    while True:
        k_ime = input("Unesite novo korisnicko ime: ")
        with open("ljudi.txt", "r", encoding = "utf-8") as file:
            ljudi = {}
            lines = file.readlines()
            for line in lines:
                linija = line.split("|")
                ime = linija[0]
                ljudi[ime] = {
                    'lozinka' : linija[1],
                    'ime' : linija[2],
                    'prezime' : linija[3],
                    'pozicija' : linija[4],
                    'status' : linija[5],
                    'paket' : linija[6],
                    'datum' : linija[7],
                    }
        if k_ime in ljudi:
            print("Korisnicko ime je zauzeto.")
        else:
            break
    while True:
        lozinka = input("Unesite novu lozinku: ")
        if len(lozinka) <= 6:
            print("Lozinka mora da sadrzi najmanje 6 karaktera.")
        if not any(znak.isdigit() for znak in lozinka):
            print("Lozinka mora sadrzati bar jedan broj.")
        if any(znak.isdigit() for znak in lozinka):
            if len(lozinka) > 6: 
                break
            
    ime = input("Unesite vase ime: ")
    ime = ime.capitalize()
    prezime = input("Unesite vase prezime: ")
    prezime = prezime.capitalize()
    datum = datetime.now()
    datum_n = datum.strftime("%d.%m.%Y.")
    print("Uspesna registracija.")
    with open("ljudi.txt", "a", encoding = "utf-8") as file:
        file.write(k_ime + "|" + lozinka + "|" + ime + "|" + prezime + "|" + "registrovani clan" + "|" + "aktivan" + "|" + "standard" + "|" + str(datum_n) + "\n")
    meni()

def prijava():
    print("========== PRIJAVA ==========")
    with open("ljudi.txt", "r", encoding = "utf-8") as file:
        ljudi = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            ime = linija[0]
            ljudi[ime] = {
                'lozinka' : linija[1],
                'ime' : linija[2],
                'prezime' : linija[3],
                'pozicija' : linija[4],
                'status' : linija[5],
                'paket' : linija[6],
                'datum' : linija[7],
                }
    while True:
        k_ime = input("Unesite korisnicko ime: ")
        if k_ime in ljudi:
            break
        else:
            print("Korisnicko ime ne postoji. ")
    while True:
        lozinka = input("Unesite lozinku: ")
        if lozinka in ljudi[k_ime]['lozinka']:
            print("Prijavljeni ste. ")
            break
        else: 
            print("Pogresna lozinka.")
    if ljudi[k_ime]['pozicija'] == "registrovani clan":
        meni_prijavljen(k_ime)
    elif ljudi[k_ime]['pozicija'] == "instruktor":
        meni_instruktor(k_ime)
    elif ljudi[k_ime]['pozicija'] == "administrator":
        meni_admin(k_ime)

def meni_admin(k_ime):
    print("========== MENI ==========")
    print("1. Registracija novih instruktora.")
    print("2. Izveštavanje")
    print("3. Mesečna nagrada lojalnosti.")
    print("4. Prikaz rezervisanih mesta.")
    print("5. Promena zahteva uplaćenog paketa članstva.")
    print("6. Unos, izmena i brisanje programa treninga.")
    print("7. Unos, izmena i brisanje treninga.")
    print("0. Odjava")
    while True:
        izbor = input("Izaberite opciju: ")
        match izbor:
            case "0":
                meni()
            case "1":
                registracija_admin(k_ime)
            case "2":
                izvestavanje(k_ime)
            case "3":
                nagrada(k_ime)
            case "4":
                prikaz_mesta(k_ime)
            case "5":
                promena_zahteva(k_ime)
            case "6":
                izmena_programa(k_ime)
            case "7":
                izmena_treninga(k_ime)
            case _:
                print("Pogresan unos. ")

def izmena_treninga(k_ime):
    print("========== UNOS, IZMENA I BRISANJE TRENINGA ==========")
    print("1. Unos novog treninga.")
    print("2. Izmena postojećeg treninga.")
    print("3. Brisanje treninga.")
    print("0. Nazad")
    while True:
        izbor = input("Izaberite opciju: ")
        match izbor:
            case "1":
                unos_trening(k_ime)
            case "2":
                izmena_trening(k_ime)
            case "3":
                brisanje_trening(k_ime)
            case "0":
                meni_admin(k_ime)
            case _:
                print("Pogrešan unos.")

def unos_trening(k_ime):
    print("========== UNOS NOVOG TRENINGA ==========")
    lista_sifri = []
    lista_sala = []
    with open("program.txt", "r", encoding = "utf-8") as file:
        program = {}
        lista_programa = []
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            program[linija[0]] = {
                "trajanje": linija[2]
            }
            lista_programa.append(linija[0])
    while True:
        naziv = input("Unesite naziv treninga: ")
        if naziv not in lista_programa:
            print("Uneti naziv ne postoji. Probajte ponovo.")
            continue
        else:
            break
    with open("trening.txt", "r", encoding = "utf-8") as file:
        trening = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            trening = {
                "sifra": linija[0],
                "sala": linija[1],
                "pocetak": linija[2],
                "kraj": linija[3],
                "dani": linija[4],
                "naziv": linija[5].strip()
            }
            lista_sifri.append(trening["sifra"])
    while True:
        sifra = input("Unesite šifru koja će označavati novi trening: ")
        if len(sifra) == 4 and sifra.isdigit() and sifra not in lista_sifri:
            break
        elif sifra in lista_sifri:
            print("Greška. Šifra već označava drugi trening.")
            continue
        else:
            print("Greška. Šifra mora biti četvorocifreni broj.")
            continue
    with open("sala.txt", "r", encoding = "utf-8") as file:
        sala = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            sala = {
                "sala": linija[0]
            }
            lista_sala.append(sala["sala"])
    while True:
        sala = input("Unesite naziv sale u kojoj će se održavati novi trening: ")
        if sala in lista_sala:
            break
        else:
            print("Sala ne postoji.")
            continue
    while True:
        pocetak = input("Unesite vreme početka treninga (HH:MM): ")
        try:
            pocetak = datetime.strptime(pocetak, "%H:%M")
            break
        except ValueError:
            print("Greška: Pogrešan format vremena! Pokušajte ponovo (HH:MM).")
    zavrsetak = pocetak + timedelta(minutes=int(program[naziv]["trajanje"]))
    dani = input("Unesite dane kojim će se održavati novi trening (Odvajati ih zarezom!): ")
    nova_linija = sifra + "|" + sala + "|" + pocetak.strftime("%H:%M") + "|" + zavrsetak.strftime("%H:%M") + "|" + dani + "|" + naziv + "\n"
    with open("trening.txt", "a", encoding = "utf-8") as file:
        file.write(nova_linija)
    print("Uspešno ste dodali novi trening!")
    izmena_treninga(k_ime)

def izmena_trening(k_ime):
    print("========== IZMENA TRENINGA ==========") 
    nova_lista = []
    lista_sifri = []
    lista_sala = []
    program = {}
    with open("program.txt", "r", encoding="utf-8") as file:
        for line in file:
            linija = line.strip().split("|")
            program[linija[0]] = {"trajanje": linija[2]}
    with open("sala.txt", "r", encoding="utf-8") as file:
        for line in file:
            linija = line.strip().split("|")
            lista_sala.append(linija[0])
    with open("trening.txt", "r", encoding="utf-8") as file:
        trening = {}
        for line in file:
            delovi = line.strip().split("|")
            trening[delovi[0]] = {
                "sifra": delovi[0],
                "sala": delovi[1],
                "pocetak": delovi[2],
                "dani": delovi[4],
                "naziv": delovi[5]
            }
            lista_sifri.append(delovi[0])
    while True:
        sifra = input("Unesite šifru treninga koji želite da izmenite: ")
        if sifra in lista_sifri:
            break
        else:
            print("Uneta šifra ne postoji. Probajte ponovo.")
    if sifra in trening:
        while True:
            novi_naziv = input("Unesite novi naziv treninga: ")
            if novi_naziv not in program:
                print("Uneti naziv ne postoji u programima. Probajte ponovo.")
                continue
            else:
                break
        while True:
            nova_sifra = input("Unesite novu šifru za trening (4 cifre): ")
            if len(nova_sifra) == 4 and nova_sifra.isdigit() and nova_sifra not in lista_sifri:
                break
            elif nova_sifra in lista_sifri and nova_sifra != sifra:
                print("Uneta šifra već postoji za drugi trening.")
            else:
                print("Šifra mora biti četvorocifreni broj.")

        while True:
            nova_sala = input("Unesite naziv nove sale: ")
            if nova_sala in lista_sala:
                break
            else:
                print("Sala ne postoji.")
        while True:
            novi_pocetak = input("Unesite novo vreme početka treninga (HH:MM): ")
            try:
                novi_pocetak = datetime.strptime(novi_pocetak, "%H:%M")
                break
            except ValueError:
                print("Greška: Pogrešan format vremena! Pokušajte ponovo (HH:MM).")
        trajanje = int(program[novi_naziv]["trajanje"])
        novi_zavrsetak = novi_pocetak + timedelta(minutes=trajanje)
        novi_dani = input("Unesite dane održavanja treninga (odvajati ih zarezom): ")
        nova_linija = f"{nova_sifra}|{nova_sala}|{novi_pocetak.strftime('%H:%M')}|{novi_zavrsetak.strftime('%H:%M')}|{novi_dani}|{novi_naziv}\n"
        with open("trening.txt", "r", encoding="utf-8") as file:
            for line in file:
                delovi = line.strip().split("|")
                if delovi[0] == sifra:
                    nova_lista.append(nova_linija)
                else:
                    nova_lista.append(line)
        with open("trening.txt", "w", encoding="utf-8") as file:
            file.writelines(nova_lista)
        print("Uspešno ste izmenili trening!")
    else:
        print("Greška: Nije pronađen trening sa unetom šifrom.")
    izmena_treninga(k_ime)

def brisanje_trening(k_ime):
    print("========== BRISANJE TRENINGA ==========")
    nova_lista = []
    lista_sifri = []
    sifra = input("Unesite šifru treninga koji želite da izbrišete: ")
    with open("trening.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()
        for line in lines:
            linija = line.strip().split("|")
            lista_sifri.append(linija[0])
        if sifra not in lista_sifri:
            print("Ne postoji trening pod unetom šifrom.")
            izmena_treninga(k_ime)
        for line in lines:
            linija = line.strip().split("|")
            if sifra != linija[0]:
                nova_lista.append("|".join(linija) + "\n")
            else:
                linija = ""
                nova_lista.append("|".join(linija))
                print("Uspešno ste izbrisali trening!")
    with open("trening.txt", "w", encoding="utf-8") as file:
        file.writelines(nova_lista)
    izmena_treninga(k_ime)

def izmena_programa(k_ime):
    print("========== UNOS, IZMENA I BRISANJE PROGRAMA TRENINGA ==========")
    print("1. Unos novog programa treninga.")
    print("2. Izmena postojećeg programa treninga.")
    print("3. Brisanje programa treninga.")
    print("0. Nazad")
    while True:
        izbor = input("Izaberite opciju: ")
        match izbor:
            case "1":
                unos_program(k_ime)
            case "2":
                izmena_program_treninga(k_ime)
            case "3":
                brisanje_program(k_ime)
            case "0":
                meni_admin(k_ime)
            case _:
                print("Pogrešan unos.")

def unos_program(k_ime):
    print("========== UNOS NOVOG PROGRAMA TRENINGA ==========")
    with open("program.txt", "r", encoding = "utf-8") as file:
        program = {}
        lista_programa = []
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            program = {"naziv": linija[0]}
            lista_programa.append(program["naziv"])
    while True:
        naziv = input("Unesite naziv novog programa treninga: ")
        if naziv in lista_programa:
            print("Uneti naziv već postoji. Probajte ponovo.")
            continue
        else:
            break
    vrsta = input("Unesite vrstu treninga: ")
    while True:
        trajanje = input("Unesite vreme trajanja treninga: ")
        if not trajanje.isdigit():
            print("Vreme trajanja treninga mora biti broj.")
            continue
        elif int(trajanje) <= 30:
            print("Trajanje treninga je prekratko.")
            continue
        elif int(trajanje) >= 75:
            print("Trajanje treninga je predugo.")
            continue
        else:
            break
    with open("ljudi.txt", "r", encoding = "utf-8") as file:
        ljudi = {}
        instruktori = []
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            ljudi = {
                "ime": linija[0],
                "uloga": linija[4]
            }
            if ljudi["uloga"] == "instruktor": 
                instruktori.append(ljudi["ime"])
    while True:
        instruktor = input("Unesite korisničko ime instruktora koji će držati novi trening: ")
        if instruktor in instruktori:
            break
        else:
            print("Instruktor ne postoji.")
            continue
    opis = input("Unesite opis novog treninga: ")
    while True:
        paket = input("Unesite potreban paket: ")
        if paket == "standard" or paket == "premium":
            break
        else:
            print("Greška. Paket može biti standard ili premium.")
            continue
    with open("program.txt", "a", encoding = "utf-8") as file:
        linija = naziv + "|" + vrsta + "|" + trajanje + "|" + instruktor + "|" + opis + "|" + paket + "\n"
        file.write(linija)
    print("Uspešno ste dodali novi trening!")
    izmena_programa(k_ime)

def izmena_program_treninga(k_ime):
    print("========== IZMENA PROGRAMA TRENINGA ==========")
    nova_lista = []
    naziv = input("Unesite naziv programa treninga koji želite da izmenite: ")
    with open("program.txt", "r", encoding="utf-8") as file:
        lista_programa = []
        lines = file.readlines()
        for line in lines:
            linija = line.strip().split("|")
            lista_programa.append(linija[0])
        if naziv not in lista_programa:
            print("Ne postoji trening pod unetim nazivom.")
            izmena_programa(k_ime)
        for line in lines:
            linija = line.strip().split("|")
            if naziv != linija[0]:
                nova_lista.append("|".join(linija) + "\n")
            else:
                while True:
                    novi_naziv = input("Unesite naziv novog programa treninga: ")
                    if novi_naziv in lista_programa and novi_naziv != naziv:
                        print("Uneti naziv već postoji. Probajte ponovo.")
                        continue
                    else:
                        linija[0] = novi_naziv
                        break
                nova_vrsta = input("Izmenite vrstu treninga: ")
                linija[1] = nova_vrsta
                while True:
                    novo_trajanje = input("Unesite vreme trajanja treninga: ")
                    if not novo_trajanje.isdigit():
                        print("Vreme trajanja treninga mora biti broj.")
                        continue
                    elif int(novo_trajanje) <= 30:
                        print("Trajanje treninga je prekratko.")
                        continue
                    elif int(novo_trajanje) >= 75:
                        print("Trajanje treninga je predugo.")
                        continue
                    else:
                        linija[2] = novo_trajanje
                        break
                with open("ljudi.txt", "r", encoding="utf-8") as file:
                    instruktori = []
                    lines_ljudi = file.readlines()
                    for line in lines_ljudi:
                        linija_ljudi = line.strip().split("|")
                        if linija_ljudi[4] == "instruktor":
                            instruktori.append(linija_ljudi[0])
                while True:
                    novi_instruktor = input("Unesite korisničko ime instruktora koji će držati novi trening: ")
                    if novi_instruktor in instruktori:
                        linija[3] = novi_instruktor
                        break
                    else:
                        print("Instruktor ne postoji.")
                        continue
                novi_opis = input("Unesite opis novog treninga: ")
                linija[4] = novi_opis
                while True:
                    novi_paket = input("Unesite potreban paket (standard/premium): ")
                    if novi_paket == "standard" or novi_paket == "premium":
                        linija[5] = novi_paket + "\n"
                        break
                    else:
                        print("Greška. Paket može biti standard ili premium.")
                        continue
                print("Uspešno ste izmenili trening!")
                nova_lista.append("|".join(linija))
    with open("program.txt", "w", encoding="utf-8") as file:
        file.writelines(nova_lista)
    izmena_programa(k_ime)

def brisanje_program(k_ime):
    print("========== BRISANJE PROGRAMA TRENINGA ==========")
    nova_lista = []
    naziv = input("Unesite naziv programa treninga koji želite da izbrišete: ")
    with open("program.txt", "r", encoding="utf-8") as file:
        lista_programa = []
        lines = file.readlines()
        for line in lines:
            linija = line.strip().split("|")
            lista_programa.append(linija[0])
        if naziv not in lista_programa:
            print("Ne postoji trening pod unetim nazivom.")
            izmena_programa(k_ime)
        for line in lines:
            linija = line.strip().split("|")
            if naziv != linija[0]:
                nova_lista.append("|".join(linija) + "\n")
            else:
                linija = ""
                nova_lista.append("|".join(linija))
                print("Uspešno ste izbrisali trening!")
    with open("program.txt", "w", encoding="utf-8") as file:
        file.writelines(nova_lista)
    izmena_programa(k_ime)

def promena_zahteva(k_ime):
    if datetime.today().weekday() == 4:
        print("========== PROMENA ZAHTEVA UPLAĆENOG PAKETA ČLANSTVA ==========")
        print("\n{0:15}|{1:8}|{2:12}".format("Naziv", "Sifra", "Datum"))
        print("-"*50)
        with open("dostupni.txt", "r", encoding = "utf-8") as file2:
            dostupni = {}
            lista_sifri = []
            lines = file2.readlines()
            for line in lines:
                linija = line.split("|")
                dostupni = {
                    "naziv": linija[0],
                    "sifra": linija[1],
                    "datum": linija[2].strip()
                }
                print(dostupni["naziv"].ljust(15) + "|" + dostupni["sifra"].ljust(8) + "|" + dostupni["datum"].ljust(12))
                print("-"*50) 
                lista_sifri.append(dostupni["sifra"])
            sifra = input("Unesite sifru: ")
            if sifra in lista_sifri:
                slobodna_mesta_admin2(k_ime, sifra)
            else:
                print("Ne postoji.")
    else:
        print("Ova funkcija je dostupna samo petkom.")
    meni_admin(k_ime)

def slobodna_mesta_admin2(k_ime, sifra):
    unos_ime = input("Unesite korisničko ime na koje će ići rezervacija treninga: ")
    with open("ljudi.txt", "r", encoding = "utf-8") as file1:
        korisnici = {}
        imena = []
        lines = file1.readlines()
        for line in lines:
            linija = line.split("|")
            username = linija[0]
            korisnici[username] = {
                "ime": linija[0],
                "status": linija[5]
            }
            imena.append(korisnici[username]["ime"])
        if unos_ime in imena:
            if korisnici[unos_ime]["status"] == "neaktivan":
                print("Greška. Korisnik je neaktivan.")
                slobodna_mesta_admin2(k_ime, sifra)
            else:
                with open("dostupni.txt", "r", encoding = "utf-8") as file1:
                    dostupni = {}
                    zauzeto_sifre = []
                    lista_sifri = []
                    matrica = None
                    zauzeto = []
                    lines = file1.readlines()
                    for line in lines:
                        linija = line.split("|")
                        dostupni = {"sifra": linija[1]}
                        lista_sifri.append(dostupni["sifra"])
                        if sifra in lista_sifri:
                            with open("mesta.txt", "r", encoding = "utf-8") as file2:
                                mesta = {}
                                lines = file2.readlines()
                                for line in lines:
                                    linija = line.split("|")
                                    mesta = {
                                        "sifra": linija[1],
                                        "zauzeto": linija[2],
                                        "datum": linija[3]
                                    }
                                    zauzeto_sifre.append(mesta["sifra"])
                                    if sifra == mesta["sifra"]:
                                        with open("trening.txt", "r", encoding = "utf-8") as file3:
                                            trening = {}
                                            lines = file3.readlines()
                                            for line in lines:
                                                linija = line.split("|")
                                                trening = {
                                                    "sifra": linija[0],
                                                    "sala": linija[1]
                                                }
                                                if trening["sifra"] in sifra:
                                                    with open("sala.txt", "r", encoding = "utf-8") as file4:
                                                        sala = {}
                                                        lines = file4.readlines()
                                                        for line in lines:
                                                            linija = line.split("|")
                                                            sala = {
                                                                "sala": linija[0],
                                                                "red": linija[2],
                                                                "kolone": linija[3]
                                                            }
                                                            redovi = int(sala["red"])
                                                            kolone = sala["kolone"].strip().split(", ")
                                                            if trening["sala"] == sala["sala"]:
                                                                matrica = [[oznaka for oznaka in kolone] for _ in range(redovi)]
                                                                podaci = mesta["zauzeto"].split(", ")
                                                                for p in range(0, len(podaci), 2):
                                                                    zauzeto.append((podaci[p], int(podaci[p + 1])))
                                                                    for i, j in zauzeto:
                                                                        if i in kolone and 1 <= j <= redovi:
                                                                            kol_idx = kolone.index(i)
                                                                            red_idx = j - 1
                                                                            matrica[red_idx][kol_idx] = 'X'
                                    elif sifra not in zauzeto_sifre:
                                        with open("trening.txt", "r", encoding = "utf-8") as file3:
                                            trening = {}
                                            lines = file3.readlines()
                                            for line in lines:
                                                linija = line.split("|")
                                                trening = {
                                                    "sifra": linija[0],
                                                    "sala": linija[1]
                                                }
                                                if trening["sifra"] in sifra:
                                                    with open("sala.txt", "r", encoding = "utf-8") as file4:
                                                        sala = {}
                                                        lines = file4.readlines()
                                                        for line in lines:
                                                            linija = line.split("|")
                                                            sala = {
                                                                "sala": linija[0],
                                                                "red": linija[2],
                                                                "kolone": linija[3]
                                                            }
                                                            redovi = int(sala["red"])
                                                            kolone = sala["kolone"].strip().split(", ")
                                                            if trening["sala"] == sala["sala"]:
                                                                matrica = [[oznaka for oznaka in kolone] for _ in range(redovi)]
                    for red in matrica:
                        print(" ".join(red))
        

            while True:
                unos = input("Unesite mesto (red, kolona): ")
                try:
                    if ", " not in unos:
                        raise ValueError("Neispravan unos!")
                    unos_kolona, unos_red = unos.split(", ")
                    if not unos_red.isdigit():
                        raise ValueError("Neispravan unos! Red mora biti broj.")
                    unos_red = int(unos_red)
                    unos_kolona = unos_kolona.capitalize()
                    if (unos_kolona, unos_red) in zauzeto:
                        print("Mesto je zauzeto.")
                        continue
                    zauzeto.append((unos_kolona, unos_red))
                    if unos_kolona not in kolone or not (1 <= unos_red <= redovi):
                        print("Pogresan unos. Mesto ne postoji.")
                        continue
                    kol_idx = kolone.index(unos_kolona)
                    red_idx = unos_red - 1
                    matrica[red_idx][kol_idx] = 'X'
                    for red in matrica:
                        print(" ".join(red))
                    print("Uspešna rezervacija!")
                    with open("mesta.txt", "a", encoding = "utf-8") as fajl:
                        datum = datetime.now()
                        datum_n = datum.strftime("%d.%m.%Y.")
                        fajl.write(unos_ime + "|" + sifra + "|" + unos_kolona + ", " + str(unos_red) + "|" + datum_n + "\n")
                    break
                except (ValueError, IndexError):
                    print("Neispravan unos!")
    meni_admin(k_ime)

def prikaz_mesta(k_ime):
    print("========== PRIKAZ REZERVISANIH MESTA ==========")
    print("\n{0:15}|{1:8}|{2:14}".format("Naziv", "Sifra", "Datum"))
    with open("dostupni.txt", "r", encoding = "utf-8") as file2:
        dostupni = {}
        lista_sifri = []
        lines = file2.readlines()
        for line in lines:
            linija = line.split("|")
            dostupni = {
                "naziv": linija[0],
                "sifra": linija[1],
                "datum": linija[2].strip()
            }
            print("-"*50)
            print(dostupni["naziv"].ljust(15) + "|" + dostupni["sifra"].ljust(8) + "|" + dostupni["datum"].ljust(14))
            lista_sifri.append(dostupni["sifra"])
        sifra = input("Unesite sifru: ")
        if sifra in lista_sifri:
            slobodna_mesta_admin(k_ime, sifra)
        else:
            print("Ne postoji.")
    meni_admin(k_ime)

def slobodna_mesta_admin(k_ime, sifra):
    with open("dostupni.txt", "r", encoding = "utf-8") as file1:
        dostupni = {}
        zauzeto_sifre = []
        lista_sifri = []
        matrica = None
        zauzeto = []
        lines = file1.readlines()
        for line in lines:
            linija = line.split("|")
            dostupni = {"sifra": linija[1]}
            lista_sifri.append(dostupni["sifra"])
            if sifra in lista_sifri:
                with open("mesta.txt", "r", encoding = "utf-8") as file2:
                    mesta = {}
                    lines = file2.readlines()
                    for line in lines:
                        linija = line.split("|")
                        mesta = {
                            "sifra": linija[1],
                            "zauzeto": linija[2],
                            "datum": linija[3]
                        }
                        zauzeto_sifre.append(mesta["sifra"])
                        if sifra == mesta["sifra"]:
                            with open("trening.txt", "r", encoding = "utf-8") as file3:
                                trening = {}
                                lines = file3.readlines()
                                for line in lines:
                                    linija = line.split("|")
                                    trening = {
                                        "sifra": linija[0],
                                        "sala": linija[1]
                                    }
                                    if trening["sifra"] in sifra:
                                        with open("sala.txt", "r", encoding = "utf-8") as file4:
                                            sala = {}
                                            lines = file4.readlines()
                                            for line in lines:
                                                linija = line.split("|")
                                                sala = {
                                                    "sala": linija[0],
                                                    "red": linija[2],
                                                    "kolone": linija[3]
                                                }
                                                redovi = int(sala["red"])
                                                kolone = sala["kolone"].strip().split(", ")
                                                if trening["sala"] == sala["sala"]:
                                                    matrica = [[oznaka for oznaka in kolone] for _ in range(redovi)]
                                                    podaci = mesta["zauzeto"].split(", ")
                                                    for p in range(0, len(podaci), 2):
                                                        zauzeto.append((podaci[p], int(podaci[p + 1])))
                                                        for i, j in zauzeto:
                                                            if i in kolone and 1 <= j <= redovi:
                                                                kol_idx = kolone.index(i)
                                                                red_idx = j - 1
                                                                matrica[red_idx][kol_idx] = 'X'
                        elif sifra not in zauzeto_sifre:
                            with open("trening.txt", "r", encoding = "utf-8") as file3:
                                trening = {}
                                lines = file3.readlines()
                                for line in lines:
                                    linija = line.split("|")
                                    trening = {
                                        "sifra": linija[0],
                                        "sala": linija[1]
                                    }
                                    if trening["sifra"] in sifra:
                                        with open("sala.txt", "r", encoding = "utf-8") as file4:
                                            sala = {}
                                            lines = file4.readlines()
                                            for line in lines:
                                                linija = line.split("|")
                                                sala = {
                                                    "sala": linija[0],
                                                    "red": linija[2],
                                                    "kolone": linija[3]
                                                }
                                                redovi = int(sala["red"])
                                                kolone = sala["kolone"].strip().split(", ")
                                                if trening["sala"] == sala["sala"]:
                                                    matrica = [[oznaka for oznaka in kolone] for _ in range(redovi)]
        for red in matrica:
            print(" ".join(red))
    meni_admin(k_ime)

def nagrada(k_ime):
    print("========== MESEČNA NAGRADA LOJALNOSTI ==========")
    danas = datetime.now().date()
    nova_lista = []
    pocetni_datum = danas - timedelta(days=30)
    rezervacije = {}
    with open("mesta.txt", "r", encoding="utf-8") as file:
        for line in file:
            delovi = line.strip().split("|")
            korisnik = delovi[0]
            datum_rezervacije = datetime.strptime(delovi[3], "%d.%m.%Y.").date()
            if datum_rezervacije >= pocetni_datum:
                rezervacije[korisnik] = rezervacije.get(korisnik, 0) + 1
    if danas.day == 1:
        korisnici_nagrada = [korisnik for korisnik, broj in rezervacije.items() if broj > 27]
        if korisnici_nagrada:
            print("Korisnici sa premium paketom za sledeći mesec:")
            for korisnik in korisnici_nagrada:
                print(korisnik)
            with open("ljudi.txt", "r", encoding="utf-8") as file:
                ljudi = {}
                lines = file.readlines()
                for line in lines:
                    linija = line.split("|")
                    ljudi = {
                        "korisnicko ime": linija[0],
                        "lozinka": linija[1],
                        "ime": linija[2],
                        "prezime": linija[3],
                        "uloga": linija[4],
                        "status": linija[5],
                        "paket": linija[6],
                        "datum": linija[7].strip()
                    }
                    if ljudi["korisnicko ime"] in korisnici_nagrada:
                        ljudi["paket"] = "premium"
                        linija[6] = ljudi["paket"]
                        ljudi["status"] = "aktivan"
                        linija[5] = ljudi["status"]
                        ljudi["datum"] = danas.strftime("%d.%m.%Y.")
                        linija[7] = ljudi["datum"] + "\n"
                    nova_lista.append("|".join(linija))
            with open("ljudi.txt", "w", encoding="utf-8") as file:
                file.writelines("".join(nova_lista))
        else:
            print("Nema korisnika koji ispunjavaju uslov za nagradu lojalnosti.")
    else:
        print("Ova funkcija je dostupna samo prvog u mesecu.")
    meni_admin(k_ime)

def izvestavanje(k_ime):
    print("========== IZVEŠTAVANJE ==========")
    print("1. Lista rezervacija za odabran datum rezervacije.")
    print("2. Lista rezervacija za odabran datum termina treninga.")
    print("3. Lista rezervacija za odabran datum rezervacije i odabranog instruktora.")
    print("4. Ukupan broj rezervacija za izabran dan u nedelji.")
    print("5. Ukupan broj rezervacija po instruktorima u poslednjih 30 dana. (Za svakog instruktora)")
    print("6. Ukupan broj rezervacija realizovanih u terminima treninga za koje je potreban standard/premium paket članstva u poslednjih 30 dana.")
    print("7. Najpopularniji programi treninga. ")
    print("8. Najpopularniji dan u nedelji.")
    print("0. Nazad")
    while True:
        izbor = input("Izaberite opciju: ")
        match izbor:
            case "1":
                datum_rezervacije(k_ime)
            case "2":
                datum_termina(k_ime)
            case "3":
                instruktor_datum(k_ime)
            case "4":
                ukupno_rez_dan(k_ime)
            case "5":
                ukupno_rez_inst(k_ime)
            case "6":
                ukupno_rez_paket(k_ime)
            case "7":
                najpopularniji_trening(k_ime)
            case "8":
                najpopularniji_dan(k_ime)
            case "0":
                meni_admin(k_ime)
            case _:
                print("Pogresan unos.")

def datum_rezervacije(k_ime):
    unos = input("Unesite datum rezervacije: ")
    nova_lista = []
    print("===== IZVEŠTAJ: LISTA REZERVACIJA ZA DATUM REZERVACIJE " + unos + " =====\n")
    print("\n{0:15}|{1:8}|{2:8}|{3:12}".format("Ime", "Sifra", "Mesto", "Datum"))
    print("-"*50)
    with open("mesta.txt", "r", encoding = "utf-8") as file:
        mesta = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            mesta = {
                "ime": linija[0],
                "sifra": linija[1],
                "mesto": linija[2],
                "datum": linija[3].strip()
            }
            if unos == mesta["datum"]:
                ispis = mesta["ime"].ljust(15) + "|" + mesta["sifra"].ljust(8) + "|" + mesta["mesto"].ljust(8) + "|" + mesta["datum"] + "\n"
                lajna = "-"*50 + "\n"
                nova_lista.append("".join(ispis + lajna))
                print(ispis)
                print("-"*50)
    if nova_lista == []:
        print("Nema podataka. Pazite na format datuma.")
    if nova_lista != []:
        print("Da li želite da ubacite u fajl dati izveštaj?")
        print("1. Da")
        print("2. Ne")
        while True:
            izbor = input("Izaberite opciju: ")
            match izbor:
                case "1":
                    with open("izvestaj_A.txt", "w", encoding = "utf-8") as file:
                        file.write("===== IZVEŠTAJ: LISTA REZERVACIJA ZA DATUM REZERVACIJE " + unos + " =====\n")
                        file.write("\n{0:15}|{1:8}|{2:8}|{3:12}".format("Ime", "Sifra", "Mesto", "Datum"))
                        file.write("\n" + "-"*50 + "\n")
                        file.writelines("".join(nova_lista))
                    break
                case "2":
                    break
                case _:
                    print("Pogrešan unos.")
    izvestavanje(k_ime)

def datum_termina(k_ime):
    unos = input("Unesite datum termina treninga: ")
    nova_lista = []
    print("===== IZVEŠTAJ: LISTA REZERVACIJA ZA DATUM TERMINA " + unos + " =====\n")
    print("\n{0:14}|{1:15}|{2:8}|{3:8}".format("Datum", "Ime", "Sifra", "Mesto"))
    print("-"*50)
    with open("dostupni.txt", "r", encoding = "utf-8") as file:
        dostupni = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            dostupni = {
                "sifra": linija[1],
                "datum": linija[2].strip()
            }
            if unos == dostupni["datum"]:
                with open("mesta.txt", "r", encoding = "utf-8") as file2:
                    mesta = {}
                    lines = file2.readlines()
                    for line in lines:
                        linija = line.split("|")
                        mesta = {
                            "ime": linija[0],
                            "sifra": linija[1],
                            "mesto": linija[2],
                            "datum": linija[3].strip()
                        }
                        if mesta["sifra"] == dostupni["sifra"]:
                            ispis = unos.ljust(14) + "|" + mesta["ime"].ljust(15) + "|" + mesta["sifra"].ljust(8) + "|" + mesta["mesto"].ljust(8) + "\n"
                            lajna = "-"*50 + "\n"
                            nova_lista.append("".join(ispis + lajna))
                            print(ispis + lajna)
    if nova_lista == []:
        print("Nema podataka. Pazite na format datuma.")
    if nova_lista != []:
        print("Da li želite da ubacite u fajl dati izveštaj?")
        print("1. Da")
        print("2. Ne")
        while True:
            izbor = input("Izaberite opciju: ")
            match izbor:
                case "1":
                    with open("izvestaj_B.txt", "w", encoding = "utf-8") as file:
                        file.write("===== IZVEŠTAJ: LISTA REZERVACIJA ZA DATUM TERMINA " + unos + " =====\n")
                        file.write("\n{0:14}|{1:15}|{2:8}|{3:8}".format("Datum", "Ime", "Sifra", "Mesto"))
                        file.write("\n" + "-"*50 + "\n")
                        file.writelines("".join(nova_lista))
                    break
                case "2":
                    break
                case _:
                    print("Pogrešan unos.")
    izvestavanje(k_ime)

def instruktor_datum(k_ime):
    unos1 = input("Unesite datum rezervacije: ")
    unos2 = input("Unesite korisničko ime instruktora: ")
    nova_lista = []
    print("===== IZVEŠTAJ: LISTA REZERVACIJA ZA DATUM REZERVACIJE " + unos1 + " I ODABRANOG INSTRUKTORA " + unos2 + " =====\n")
    print("\n{0:15}|{1:15}|{2:8}|{3:8}|{4:12}".format("Instruktor", "Ime", "Sifra", "Mesto", "Datum"))
    print("-"*80)
    with open("program.txt", "r", encoding = "utf-8") as file:
        program = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            program = {
                "naziv": linija[0],
                "instruktor": linija[3]
            }
            if unos2 == program["instruktor"]:
                with open("dostupni.txt", "r", encoding = "utf-8") as file2:
                    dostupni = {}
                    lines = file2.readlines()
                    for line in lines:
                        linija = line.split("|")
                        dostupni = {
                            "naziv": linija[0],
                            "sifra": linija[1],
                            "datum": linija[2].strip()
                        }
                        if program["naziv"] == dostupni["naziv"]:
                            with open("mesta.txt", "r", encoding = "utf-8") as file3:
                                mesta = {}
                                lines = file3.readlines()
                                for line in lines:
                                    linija = line.split("|")
                                    mesta = {
                                        "ime": linija[0],
                                        "sifra": linija[1],
                                        "mesto": linija[2],
                                        "datum": linija[3].strip()
                                    }
                                    if unos1 == mesta["datum"] and dostupni["sifra"] == mesta["sifra"]:
                                        ispis = unos2.ljust(15) + "|" + mesta["ime"].ljust(15) + "|" + mesta["sifra"].ljust(8) + "|" + mesta["mesto"].ljust(8) + "|" + mesta["datum"].ljust(12) + "\n"
                                        lajna = "-"*80 + "\n"
                                        nova_lista.append("".join(ispis + lajna))
                                        print(ispis + lajna)
    if nova_lista == []:
        print("Nema podataka. Pazite na format datuma.")
    if nova_lista != []:
        print("Da li želite da ubacite u fajl dati izveštaj?")
        print("1. Da")
        print("2. Ne")
        while True:
            izbor = input("Izaberite opciju: ")
            match izbor:
                case "1":
                    with open("izvestaj_C.txt", "w", encoding = "utf-8") as file:
                        file.write("===== IZVEŠTAJ: LISTA REZERVACIJA ZA DATUM REZERVACIJE " + unos1 + " I ODABRANOG INSTRUKTORA " + unos2 + " =====\n")
                        file.write("\n{0:15}|{1:15}|{2:8}|{3:8}|{4:12}".format("Instruktor", "Ime", "Sifra", "Mesto", "Datum"))
                        file.write("\n" + "-"*80 + "\n")
                        file.writelines("".join(nova_lista))
                    break
                case "2":
                    break
                case _:
                    print("Pogrešan unos.")
    izvestavanje(k_ime)

def ukupno_rez_dan(k_ime):
    unos = input("Unesite dan u nedelji: ")
    brojac = 0
    nova_lista = []
    lista = []
    dani_u_nedelji = ["Ponedeljak", "Utorak", "Sreda", "Cetvrtak", "Petak", "Subota", "Nedelja"]
    unos = unos.capitalize()
    print("===== IZVEŠTAJ: UKUPAN BROJ REZERVACIJA ZA DAN U NEDELJI: " + unos + " =====\n")
    print("\n{0:10}|{1:15}|{2:8}|{3:8}|{4:12}".format("Dan", "Ime", "Sifra", "Mesto", "Datum"))
    print("-"*80)
    if unos not in dani_u_nedelji:
        print("Greška. Niste uneli dan u nedelji.")
        ukupno_rez_dan(k_ime) 
    with open("trening.txt", "r", encoding = "utf-8") as file:
        trening = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            trening = {
                "sifra": linija[0],
                "dani": linija[4].split(", ")
            }
            lista = [d.strip().capitalize() for d in trening["dani"]]
            if unos in lista:
                with open("mesta.txt", "r", encoding = "utf-8") as file2:
                    mesta = {}
                    lines = file2.readlines()
                    for line in lines:
                        linija = line.split("|")
                        mesta = {
                            "ime": linija[0],
                            "sifra": linija[1],
                            "mesto": linija[2],
                            "datum": linija[3].strip()
                        }
                        if trening["sifra"] in mesta["sifra"]:
                            ispis = unos.ljust(10) + "|" +  mesta["ime"].ljust(15) + "|" + mesta["sifra"].ljust(8) + "|" + mesta["mesto"].ljust(8) + "|" + mesta["datum"].ljust(12) + "\n"
                            lajna = "-"*80 + "\n"
                            nova_lista.append("".join(ispis + lajna))
                            print(ispis + lajna)
                            brojac += 1
    if nova_lista == []:
        print("Nema podataka.")
    if nova_lista != []:
        print(f"Ukupan broj rezervacija za dan {unos}: {brojac}")
        print("-"*80)
    if nova_lista != []:
        print("Da li želite da ubacite u fajl dati izveštaj?")
        print("1. Da")
        print("2. Ne")
        while True:
            izbor = input("Izaberite opciju: ")
            match izbor:
                case "1":
                    with open("izvestaj_D.txt", "w", encoding = "utf-8") as file:
                        file.write("===== IZVEŠTAJ: UKUPAN BROJ REZERVACIJA ZA DAN U NEDELJI: " + unos + " =====\n")
                        file.write("\n{0:10}|{1:15}|{2:8}|{3:8}|{4:12}".format("Dan", "Ime", "Sifra", "Mesto", "Datum"))
                        file.write("\n" + "-"*80 + "\n")
                        file.writelines("".join(nova_lista))
                        file.write(f"Ukupan broj rezervacija za dan {unos}: {brojac}")
                    break
                case "2":
                    break
                case _:
                    print("Pogrešan unos.")
    izvestavanje(k_ime)

def ukupno_rez_inst(k_ime):
    print("===== IZVEŠTAJ: UKUPAN BROJ REZERVACIJA PO INSTRUKTORIMA ZA PRETHODNIH 30 DANA =====\n")
    danas = datetime.today()
    pocetni_datum = danas - timedelta(days=30)
    program = {}
    with open("program.txt", "r", encoding="utf-8") as file:
        for line in file:
            delovi = line.strip().split("|")
            program[delovi[0]] = delovi[3]
    treninzi = {}
    with open("trening.txt", "r", encoding="utf-8") as file:
        for line in file:
            delovi = line.strip().split("|")
            treninzi[delovi[0]] = delovi[5]  
    rezervacije_po_instruktoru = defaultdict(int)
    with open("mesta.txt", "r", encoding="utf-8") as file:
        for line in file:
            delovi = line.strip().split("|")
            sifra_treninga = delovi[1][:4]  
            datum_rezervacije = datetime.strptime(delovi[3], "%d.%m.%Y.")            
            if datum_rezervacije >= pocetni_datum:
                naziv_treninga = treninzi.get(sifra_treninga, None)
                if naziv_treninga:
                    instruktor = program.get(naziv_treninga, None)
                    if instruktor:
                        rezervacije_po_instruktoru[instruktor] += 1
    rezultati = sorted(rezervacije_po_instruktoru.items(), key=lambda x: x[1], reverse=True)
    for instruktor, broj in rezultati:
        print(f"{instruktor}: {broj} rezervacija")
    print("Da li želite da ubacite u fajl dati izveštaj?")
    print("1. Da")
    print("2. Ne")
    while True:
        izbor = input("Izaberite opciju: ")
        match izbor:
            case "1":
                with open("izvestaj_E.txt", "w", encoding = "utf-8") as file:
                    file.write("===== IZVEŠTAJ: UKUPAN BROJ REZERVACIJA PO INSTRUKTORIMA ZA PRETHODNIH 30 DANA =====\n")
                    for instruktor, broj in rezultati:
                        linija = f"{instruktor}: {broj} rezervacija\n"
                        file.write(linija)
                break
            case "2":
                break
            case _:
                print("Pogrešan unos.")
    izvestavanje(k_ime)

def ukupno_rez_paket(k_ime):
    print("===== IZVEŠTAJ: UKUPAN BROJ REZERVACIJA PO UPLAĆENIM PAKETIMA ZA PRETHODNIH 30 DANA =====\n")
    danas = datetime.today()
    pocetni_datum = danas - timedelta(days=30)
    program = {}
    with open("program.txt", "r", encoding="utf-8") as file:
        for line in file:
            delovi = line.strip().split("|")
            program[delovi[0]] = delovi[5]
    treninzi = {}
    with open("trening.txt", "r", encoding="utf-8") as file:
        for line in file:
            delovi = line.strip().split("|")
            treninzi[delovi[0]] = delovi[5]
    rezervacije_po_paketu = defaultdict(int)
    with open("mesta.txt", "r", encoding="utf-8") as file:
        for line in file:
            delovi = line.strip().split("|")
            sifra_treninga = delovi[1][:4]
            datum_rezervacije = datetime.strptime(delovi[3], "%d.%m.%Y.")
            if datum_rezervacije >= pocetni_datum:
                naziv_treninga = treninzi.get(sifra_treninga, None)
                if naziv_treninga:
                    paketi = program.get(naziv_treninga, None)
                    if paketi:
                        rezervacije_po_paketu[paketi] += 1
    rezultati = sorted(rezervacije_po_paketu.items(), key=lambda x: x[1], reverse=True)
    for paket, broj in rezultati:
        print(f"{paket}: {broj} rezervacija")
    print("Da li želite da ubacite u fajl dati izveštaj?")
    print("1. Da")
    print("2. Ne")
    while True:
        izbor = input("Izaberite opciju: ")
        match izbor:
            case "1":
                with open("izvestaj_F.txt", "w", encoding = "utf-8") as file:
                    file.write("===== IZVEŠTAJ: UKUPAN BROJ REZERVACIJA PO UPLAĆENIM PAKETIMA ZA PRETHODNIH 30 DANA =====\n")
                    for paket, broj in rezultati:
                        linija = f"{paket}: {broj} rezervacija\n"
                        file.write(linija)
                break
            case "2":
                break
            case _:
                print("Pogrešan unos.")
    izvestavanje(k_ime)

def najpopularniji_trening(k_ime):
    print("===== IZVEŠTAJ: TRI NAJPOPULARNIJA TRENINGA ZA PRETHODNIH GODINU DANA =====\n")
    danas = datetime.today()
    pocetni_datum = danas - timedelta(days=365)
    treninzi = {}
    with open("trening.txt", "r", encoding="utf-8") as file:
        for line in file:
            delovi = line.strip().split("|")
            treninzi[delovi[0]] = delovi[5]
    rezervacije = defaultdict(int)        
    with open("mesta.txt", "r", encoding="utf-8") as file:
        for line in file:
            delovi = line.strip().split("|")
            sifra_treninga = delovi[1][:4]
            datum_rezervacije = datetime.strptime(delovi[3], "%d.%m.%Y.")
            if datum_rezervacije >= pocetni_datum:
                naziv_treninga = treninzi.get(sifra_treninga, None)
                if naziv_treninga:
                    rezervacije[naziv_treninga] += 1
    rezultati = sorted(rezervacije.items(), key=lambda x: x[1], reverse=True)[:3]
    for trening, broj in rezultati:
        print(f"{trening}: {broj} rezervacija" + "\n")
    print("Da li želite da ubacite u fajl dati izveštaj?")
    print("1. Da")
    print("2. Ne")
    while True:
        izbor = input("Izaberite opciju: ")
        match izbor:
            case "1":
                with open("izvestaj_G.txt", "w", encoding = "utf-8") as file:
                    file.write("===== IZVEŠTAJ: TRI NAJPOPULARNIJA TRENINGA ZA PRETHODNIH GODINU DANA =====\n")
                    for trening, broj in rezultati:
                        linija = f"{trening}: {broj} rezervacija\n"
                        file.write(linija)
                break
            case "2":
                break
            case _:
                print("Pogrešan unos.")
    izvestavanje(k_ime)

def najpopularniji_dan(k_ime):
    print("===== IZVEŠTAJ: TRI NAJPOPULARNIJA DANA U NEDELJI =====\n")
    dani_u_nedelji = ["Ponedeljak", "Utorak", "Sreda", "Četvrtak", "Petak", "Subota", "Nedelja"]
    dani_brojanja = Counter()
    with open("mesta.txt", "r", encoding="utf-8") as file:
        for line in file:
            delovi = line.strip().split("|")
            datum_rezervacije = datetime.strptime(delovi[3], "%d.%m.%Y.")
            dan_nedelje = datum_rezervacije.weekday()
            dani_brojanja[dani_u_nedelji[dan_nedelje]] += 1
    najpopularniji_dan = dani_brojanja.most_common(1)
    if najpopularniji_dan:
        print(f"Najpopularniji dan: {najpopularniji_dan[0][0]} sa {najpopularniji_dan[0][1]} rezervacija" + "\n")
    print("Da li želite da ubacite u fajl dati izveštaj?")
    print("1. Da")
    print("2. Ne")
    while True:
        izbor = input("Izaberite opciju: ")
        match izbor:
            case "1":
                with open("izvestaj_H.txt", "w", encoding = "utf-8") as file:
                    file.write("===== IZVEŠTAJ: TRI NAJPOPULARNIJA DANA U NEDELJI =====\n")
                    linija = f"Najpopularniji dan: {najpopularniji_dan[0][0]} sa {najpopularniji_dan[0][1]} rezervacija"
                    file.write(linija)
                break
            case "2":
                break
            case _:
                print("Pogrešan unos.")
    izvestavanje(k_ime)

def registracija_admin(k_ime):
    print("========== REGISTRACIJA NOVIH INSTRUKTORA ==========")
    while True:
        korisnicko_ime = input("Unesite novo korisnicko ime: ")
        with open("ljudi.txt", "r", encoding = "utf-8") as file:
            ljudi = {}
            lines = file.readlines()
            for line in lines:
                linija = line.split("|")
                ime = linija[0]
                ljudi[ime] = {
                    'lozinka' : linija[1],
                    'ime' : linija[2],
                    'prezime' : linija[3],
                    'pozicija' : linija[4],
                    'status' : linija[5],
                    'paket' : linija[6],
                    'datum' : linija[7],
                    }
        if korisnicko_ime in ljudi:
            print("Korisnicko ime je zauzeto.")
        else:
            break
    while True:
        lozinka = input("Unesite novu lozinku: ")
        if len(lozinka) <= 6:
            print("Lozinka mora da sadrzi najmanje 6 karaktera.")
        if not any(znak.isdigit() for znak in lozinka):
            print("Lozinka mora sadrzati bar jedan broj.")
        if any(znak.isdigit() for znak in lozinka):
            if len(lozinka) > 6: 
                break
    ime = input("Unesite ime instruktora: ")
    ime = ime.capitalize()
    prezime = input("Unesite prezime instruktora: ")
    prezime = prezime.capitalize()
    print("Izaberite funkciju novog instruktora: ")
    print("1. Instruktor")
    print("2. Administrator")
    while True:
        izbor = input("Izaberite opciju: ")
        match izbor:
            case "1":
                uloga = "instruktor"
                break
            case "2":
                uloga = "administrator"
                break
            case _:
                print("Pogresan unos.")
    datum = datetime.now()
    datum_n = datum.strftime("%d.%m.%Y.")
    print("Uspesna registracija.")
    with open("ljudi.txt", "a", encoding = "utf-8") as file:
        file.write(korisnicko_ime + "|" + lozinka + "|" + ime + "|" + prezime + "|" + uloga + "|" + "aktivan" + "|" + "standard" + "|" + str(datum_n) + "\n")
    meni_admin(k_ime)

def meni_instruktor(k_ime):
    print("========== MENI ==========")
    print("1. Rezervacija mesta.")
    print("2. Pregled rezervisanih mesta.")
    print("3. Poništavanje rezervacije mesta.")
    print("4. Pretraga rezervisanih mesta.")
    print("5. Aktivacija statusa člana.")
    print("6. Aktivacija premium paketa članstva.")
    print("7. Izmena rezervacije mesta.")
    print("0. Odjava")
    while True:
        izbor = input("Izaberite opciju: ")
        match izbor:
            case "0":
                meni()
            case "1":
                rezervacija_instruktor(k_ime)
            case "2":
                pregled_inst(k_ime)
            case "3":
                ponistavanje_inst(k_ime)
            case "4":
                pretraga_inst(k_ime)
            case "5":
                aktivacija_statusa(k_ime)
            case "6":
                aktivacija_paketa(k_ime)
            case "7":
                izmena_inst(k_ime)
            case _:
                print("Pogresan unos. ")

def izmena_inst(k_ime):
    print("========== IZMENA REZERVISANIH MESTA ==========")
    danas = datetime.now()
    postoji = False
    nova_lista = []
    lista_korisnika = []
    while True:
        sifra = input("Unesite šifru termina treninga: ")
        if len(sifra) == 6 and sifra[:4].isdigit() and sifra[5:].isalpha() and sifra[5:].isupper():
            break
        else:
            print("Greška u formatu šifre. Probajte ponovo.")
    ime = input("Unesite korisničko ime korisnika čiji termin treninga želite da izmenite: ")
    while True:
        mesto = input("Unesite mesto u sali (red, kolona): ")
        try:
            if ", " not in mesto:
                raise ValueError("Neispravan unos!")
            mesto_kolona, mesto_red = mesto.split(", ")
            if not mesto_red.isdigit():
                raise ValueError("Neispravan unos! Red mora biti broj.")
            mesto_red = int(mesto_red)
            mesto_kolona = mesto_kolona.capitalize()
            break
        except (ValueError, IndexError):
            print("Neispravan unos!")
    with open("ljudi.txt", "r", encoding = "utf-8") as file:
        ljudi = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            ljudi = {
                "korisnik": linija[0],
                "uloga": linija[4]
                }
            if ljudi["uloga"] == "registrovani clan":
                lista_korisnika.append(ljudi["korisnik"])
    with open("mesta.txt", "r", encoding = "utf-8") as file:
        mesta = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            mesta = {
                "korisnik": linija[0],
                "sifra": linija[1],
                "mesto": linija[2],
                "datum": linija[3]
            }
            if mesta["sifra"] == sifra and mesta["korisnik"] == ime and mesta["mesto"] == mesto:
                postoji = True
                while True:
                    nova_sifra = input("Unesite novu šifru termina treninga (Ako ne želite da menjate termin unesite istu šifru): ")
                    if len(nova_sifra) == 6 and nova_sifra[:4].isdigit() and nova_sifra[5:].isalpha() and nova_sifra[5:].isupper():
                        break
                    else:
                        print("Greška u formatu šifre. Probajte ponovo.")
                while True:
                    novo_ime = input("Unesite novo korisničko ime (Ako ne želite da menjate korisnika unesite isto korisničko ime): ")
                    if novo_ime in lista_korisnika:
                        break
                    else:
                        print("Korisničko ime ne postoji.")
                while True:
                    novo_mesto = input("Unesite novo mesto u sali (red, kolona): ")
                    try:
                        if ", " not in novo_mesto:
                            raise ValueError("Neispravan unos!")
                        mesto_kolona, mesto_red = novo_mesto.split(", ")
                        if not mesto_red.isdigit():
                            raise ValueError("Neispravan unos! Red mora biti broj.")
                        mesto_red = int(mesto_red)
                        mesto_kolona = mesto_kolona.capitalize()
                        break
                    except (ValueError, IndexError):
                        print("Neispravan unos!")
                linija[1] = nova_sifra
                linija[0] = novo_ime
                linija[2] = novo_mesto
                linija[3] = danas.strftime("%d.%m.%Y.") + "\n" 
                nova_lista.append("|".join(linija))
            else:
                nova_lista.append("|".join(linija))
    if postoji == True:
        with open("mesta.txt", "w", encoding = "utf-8") as file:
            file.writelines("".join(nova_lista))
        print("Rezervacija uspešno izmenjena.")
    if postoji == False:
        print("Rezervacija ne postoji.")
    meni_instruktor(k_ime)

def aktivacija_paketa(k_ime):
    print("========== AKTIVACIJA PREMIUM PAKETA ==========")
    ime = input("Unesite korisničko ime člana čiji premium paket želite da aktivirate: ")
    danas = datetime.now().date()
    nova_lista = []
    with open("ljudi.txt", "r", encoding="utf-8") as file:
        ljudi = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            ljudi = {
                "korisnicko ime": linija[0],
                "lozinka": linija[1],
                "ime": linija[2],
                "prezime": linija[3],
                "uloga": linija[4],
                "status": linija[5],
                "paket": linija[6],
                "datum": linija[7].strip()
            }
            if ljudi["uloga"] == "registrovani clan":
                datum_aktivacije = datetime.strptime(ljudi["datum"], "%d.%m.%Y.").date()
                istek = datum_aktivacije + timedelta(days=30)
                if danas > istek:
                    ljudi["status"] = "neaktivan"
                    linija[5] = ljudi["status"]
                    ljudi["paket"] = "standard"
                    linija[6] = ljudi["paket"]
            if ljudi["korisnicko ime"] == ime and ljudi["uloga"] == "registrovani clan" and ljudi["status"] == "aktivan":
                if ljudi["paket"] == "premium":
                    print("Paket korisnika je vec premium.")
                if ljudi["paket"] == "standard":
                    ljudi["paket"] = "premium"
                    linija[6] = ljudi["paket"]
                    print("Paket korisnika je sada PREMIUM do isteka aktivacije.")
            elif ljudi["korisnicko ime"] == ime and ljudi["uloga"] == "registrovani clan" and ljudi["status"] == "neaktivan":
                print("Nije moguće aktivirati premium paket jer je korisnik neaktivan.")
            nova_lista.append("|".join(linija))
    with open("ljudi.txt", "w", encoding="utf-8") as file:
        file.writelines("".join(nova_lista))
    meni_instruktor(k_ime)

def aktivacija_statusa(k_ime):
    print("========== AKTIVACIJA STATUSA ČLANA ==========") 
    ime = input("Unesite korisničko ime člana čiji status želite da aktivirate: ")
    danas = datetime.now().date()
    nova_lista = []
    with open("ljudi.txt", "r", encoding="utf-8") as file:
        ljudi = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            ljudi = {
                "korisnicko ime": linija[0],
                "lozinka": linija[1],
                "ime": linija[2],
                "prezime": linija[3],
                "uloga": linija[4],
                "status": linija[5],
                "paket": linija[6],
                "datum": linija[7].strip()
            }
            if ljudi["uloga"] == "registrovani clan":
                datum_aktivacije = datetime.strptime(ljudi["datum"], "%d.%m.%Y.").date()
                istek = datum_aktivacije + timedelta(days=30)
                if danas > istek:
                    ljudi["status"] = "neaktivan"
                    linija[5] = ljudi["status"]
                    ljudi["paket"] = "standard"
                    linija[6] = ljudi["paket"]
            if ljudi["korisnicko ime"] == ime and ljudi["uloga"] == "registrovani clan":
                if ljudi["status"] == "aktivan":
                    print("Korisnik je vec aktivan.")
                if ljudi["status"] == "neaktivan":
                    ljudi["status"] = "aktivan"
                    linija[5] = ljudi["status"]
                    ljudi["datum"] = danas.strftime("%d.%m.%Y.")
                    linija[7] = ljudi["datum"] + "\n"
                    print("Status korisnika je sada AKTIVAN na 30 dana.")
            nova_lista.append("|".join(linija))
    with open("ljudi.txt", "w", encoding="utf-8") as file:
        file.writelines("".join(nova_lista))
    meni_instruktor(k_ime)

def pretraga_inst(k_ime):
    print("========== PRETRAGA REZERVISANIH MESTA ==========")
    print("1. Pretraga po šifri treninga.")
    print("2. Pretraga po imenu člana.")
    print("3. Pretraga po prezimenu člana.")
    print("4. Pretraga po datumu treninga.")
    print("5. Pretraga po vremenu početka i kraja treninga.")
    print("0. Nazad.")
    while True:
        izbor = input("Izaberite po čemu želite da pretražite rezervisana mesta: ")
        match izbor:
            case "1":
                sifra_inst(k_ime)
            case "2":
                ime_inst(k_ime)
            case "3":
                prezime_inst(k_ime)
            case "4":
                datum_inst(k_ime)
            case "5":
                vreme_inst(k_ime)
            case "0":
                meni_instruktor(k_ime)
            case _:
                print("Pogrešan unos. Probajte ponovo.")

def sifra_inst(k_ime):
    print("========== PRETRAGA PO ŠIFRI ==========")
    unos = input("Unesite četvorocifrenu šifru treninga: ")
    print("{0:14}|{1:8}|{2:6}|{3:15}".format("Ime", "Sifra", "Mesto", "Datum"))
    print("-"*100)
    if len(unos) == 4 and unos.isdigit():
        ispis = ""
        with open("mesta.txt", "r", encoding = "utf-8") as file:
            mesta = {}
            lines = file.readlines()
            for line in lines:
                linija = line.split("|")
                mesta = {
                "ime": linija[0],
                "sifra": linija[1],
                "mesto": linija[2],
                "datum": linija[3].strip()
                }
                if unos in mesta["sifra"]:
                    ispis = mesta["ime"].ljust(14) + "|" + mesta["sifra"].ljust(8) + "|" + mesta["mesto"].ljust(6) + "|" + mesta["datum"]
                    print(ispis)
                    print("-"*100)
        if ispis == "":
            print("Nema podataka.")
    else:
        print("Greška pri unosu.")
    pretraga_inst(k_ime)

def ime_inst(k_ime):
    print("========== PRETRAGA PO IMENU ==========")
    unos = input("Unesite ime korisnika: ")
    unos = unos.capitalize()
    print("{0:14}|{1:8}|{2:6}|{3:15}".format("Ime", "Sifra", "Mesto", "Datum"))
    print("-"*100)
    ispis = ""
    with open("ljudi.txt", "r", encoding = "utf-8") as file:
        ljudi = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            ljudi = {
                "korisnicko ime": linija[0],
                "ime": linija[2]
            }
            if unos == ljudi["ime"]:
                with open("mesta.txt", "r", encoding = "utf-8") as file2:
                    mesta = {}
                    lines = file2.readlines()
                    for line in lines:
                        linija = line.split("|")
                        mesta = {
                        "ime": linija[0],
                        "sifra": linija[1],
                        "mesto": linija[2],
                        "datum": linija[3].strip()
                        }
                        if mesta["ime"] == ljudi["korisnicko ime"]:
                            ispis = mesta["ime"].ljust(14) + "|" + mesta["sifra"].ljust(8) + "|" + mesta["mesto"].ljust(6) + "|" + mesta["datum"]
                            print(ispis)
                            print("-"*100)
    if ispis == "":
        print("Nema podataka.")
    pretraga_inst(k_ime)

def prezime_inst(k_ime):
    print("========== PRETRAGA PO PREZIMENU ==========")
    unos = input("Unesite prezime korisnika: ")
    unos = unos.capitalize()
    print("{0:14}|{1:8}|{2:6}|{3:15}".format("Ime", "Sifra", "Mesto", "Datum"))
    print("-"*100)
    ispis = ""
    with open("ljudi.txt", "r", encoding = "utf-8") as file:
        ljudi = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            ljudi = {
                "korisnicko ime": linija[0],
                "prezime": linija[3]
            }
            if unos == ljudi["prezime"]:
                with open("mesta.txt", "r", encoding = "utf-8") as file2:
                    mesta = {}
                    lines = file2.readlines()
                    for line in lines:
                        linija = line.split("|")
                        mesta = {
                        "ime": linija[0],
                        "sifra": linija[1],
                        "mesto": linija[2],
                        "datum": linija[3].strip()
                        }
                        if mesta["ime"] == ljudi["korisnicko ime"]:
                            ispis = mesta["ime"].ljust(14) + "|" + mesta["sifra"].ljust(8) + "|" + mesta["mesto"].ljust(6) + "|" + mesta["datum"]
                            print(ispis)
                            print("-"*100)
    if ispis == "":
        print("Nema podataka.")
    pretraga_inst(k_ime)

def datum_inst(k_ime):
    print("========== PRETRAGA PO DATUMU ==========")
    unos = input("Unesite datum treninga: ")
    ispis = ""
    print("{0:14}|{1:8}|{2:6}|{3:15}".format("Ime", "Sifra", "Mesto", "Datum"))
    print("-"*100)
    with open("dostupni.txt", "r", encoding = "utf-8") as file:
        dostupni = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            dostupni = {
                "sifra": linija[1],
                "datum": linija[2].strip()
            }
            if unos == dostupni["datum"]:
                with open("mesta.txt", "r", encoding = "utf-8") as file2:
                    mesta = {}
                    lines = file2.readlines()
                    for line in lines:
                        linija = line.split("|")
                        mesta = {
                        "ime": linija[0],
                        "sifra": linija[1],
                        "mesto": linija[2],
                        "datum": linija[3].strip()
                        }
                        if dostupni["sifra"] == mesta["sifra"]:
                            ispis = mesta["ime"].ljust(14) + "|" + mesta["sifra"].ljust(8) + "|" + mesta["mesto"].ljust(6) + "|" + mesta["datum"]
                            print(ispis)
                            print("-"*100)
    if ispis == "":
        print("Nema podataka za uneti datum. Proverite da li ste uneli datum u ispravnom formatu.")
    pretraga_inst(k_ime)

def vreme_inst(k_ime):
    print("========== PRETRAGA PO VREMENU POČETKA I KRAJA TRENINGA ==========")
    unos1 = input("Unesite vreme početka treninga: ")
    unos2 = input("Unesite vreme kraja treninga: ")
    ispis = ""
    print("{0:14}|{1:8}|{2:6}|{3:15}".format("Ime", "Sifra", "Mesto", "Datum"))
    print("-"*100)
    with open("trening.txt", "r", encoding = "utf-8") as file:
        trening = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            trening = {
                "sifra": linija[0],
                "pocetak": linija[2],
                "kraj": linija[3]
            }
            if unos1 in trening["pocetak"] or unos2 in trening["kraj"]:
                with open("mesta.txt", "r", encoding = "utf-8") as file2:
                    mesta = {}
                    lines = file2.readlines()
                    for line in lines:
                        linija = line.split("|")
                        mesta = {
                        "ime": linija[0],
                        "sifra": linija[1],
                        "mesto": linija[2],
                        "datum": linija[3].strip()
                        }
                        if trening["sifra"] in mesta["sifra"]:
                            ispis = mesta["ime"].ljust(14) + "|" + mesta["sifra"].ljust(8) + "|" + mesta["mesto"].ljust(6) + "|" + mesta["datum"]
                            print(ispis)
                            print("-"*100)
    if ispis == "":
        print("Nema podataka za uneto vreme. Proverite da li ste uneli datum u ispravnom formatu.")
    pretraga_inst(k_ime)        


def ponistavanje_inst(k_ime):
    print("========== PONIŠTAVANJE REZERVACIJA ==========")
    nova_lista = []
    lista_ljudi = []
    danas = datetime.now().date()
    sifre = []
    pronadjeno = False
    print("{0:15}|{1:8}|{2:6}|{3:12}".format("Ime", "Sifra", "Mesto", "Datum"))
    print("-"*100)
    with open("program.txt", "r", encoding="utf-8") as file3:
        lines = file3.readlines()
        for line in lines:
            linija = line.strip().split("|")
            program = {
                "naziv": linija[0],
                "instruktor": linija[3]
            }
            if k_ime == program["instruktor"]:
                with open("trening.txt", "r", encoding="utf-8") as file4:
                    lines = file4.readlines()
                    for line in lines:
                        linija = line.strip().split("|")
                        trening = {
                            "sifra": linija[0],
                            "naziv": linija[5]
                        }
                        if trening["naziv"] == program["naziv"]:
                            with open("mesta.txt", "r", encoding="utf-8") as file:
                                lines = file.readlines()
                                for line in lines:
                                    linija = line.strip().split("|")
                                    rez = {
                                        "korisnik": linija[0],
                                        "sifra": linija[1],
                                        "mesto": linija[2],
                                        "datum": linija[3]
                                    }
                                    lista_ljudi.append(rez["korisnik"])
                                    if trening["sifra"] in rez["sifra"]:
                                        sifre.append(rez["sifra"])
                                        print(rez["korisnik"].ljust(15) + "|" + rez["sifra"].ljust(8) + "|" + rez["mesto"].ljust(6) + "|" + rez["datum"].ljust(12))
                                        print("-" * 100)

    with open("dostupni.txt", "r", encoding="utf-8") as file2:
        if not sifre:
            print("Nemate nijednu aktivnu rezervaciju.")
            meni_instruktor(k_ime)

        unos_ime = input("Unesite korisničko ime čiju rezervaciju želite da obrišete: ")
        if unos_ime not in lista_ljudi:
            print("Korisničko ime ne postoji ili nema ni jednu rezervaciju. ")
            meni_instruktor(k_ime)

        while True:
            brisanje = input("Unesite šifru rezervacije koju želite da poništite: ")
            if len(brisanje) == 6 and brisanje[:4].isdigit() and brisanje[4:].isalpha() and brisanje[4:].isupper():
                dostupni = {}
                lines2 = file2.readlines()
                if brisanje in sifre:
                    for line2 in lines2:
                        linija2 = line2.strip().split("|")
                        dostupni = {
                            "sifra": linija2[1],
                            "datum": linija2[2]
                        }
                        if brisanje == dostupni["sifra"]:
                            datum_treninga = datetime.strptime(dostupni["datum"], "%d.%m.%Y.").date()
                            if danas > datum_treninga:
                                print("Nije moguće poništiti rezervaciju jer je rezervacija istekla.")
                                meni_instruktor(k_ime)
                            else:
                                with open("mesta.txt", "r", encoding="utf-8") as file:
                                    lines = file.readlines()
                                    for line in lines:
                                        if brisanje in line and unos_ime in line:
                                            pronadjeno = True
                                        else:
                                            nova_lista.append(line)

                    with open("mesta.txt", "w", encoding="utf-8") as file:
                        file.writelines(nova_lista)

                    if pronadjeno:
                        print("Rezervacija uspešno poništena!")
                        jos_ponistavanje_inst(k_ime)
            else:
                print("Pogrešan unos. Obratite pažnju na format šifre.")
    jos_ponistavanje_inst(k_ime)
    
def jos_ponistavanje_inst(k_ime):
    print("Da li želite da poništite još rezervacija?")
    print("1. Da")
    print("2. Ne")
    while True:
        izbor = input("Izaberite opciju: ")
        if izbor == "1":
            ponistavanje_inst(k_ime)
        elif izbor == "2":
            meni_instruktor(k_ime)
        else:
            print("Pogresan unos. Probajte ponovo.") 

def pregled_inst(k_ime):
    print("========== REZERVACIJE ==========")
    print("{0:8}|{1:18}|{2:16}|{3:16}|{4:12}|{5:12}|{6:10}|{7:8}|{8:8}|{9:6}".format("Sifra", "Korisnicko ime", "Ime", "Prezime", "Naziv", "Datum", "Pocetak", "Kraj", "Sala", "Mesto"))
    print("-"*100)
    with open("program.txt", "r", encoding = "utf-8") as file:
        trening = {}
        ispis = ""
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            trening = {
                "naziv": linija[0],
                "instruktor": linija[3]
            }
            if k_ime == trening["instruktor"]:
                with open("trening.txt", "r", encoding = "utf-8") as file2:
                    recnik = {}
                    lines = file2.readlines()
                    for line in lines:
                        linija = line.split("|")
                        recnik = {
                            "sifra": linija[0],
                            "sala": linija[1],
                            "pocetak": linija[2],
                            "kraj": linija[3],
                            "naziv": linija[5].strip()
                        }
                        if recnik["naziv"] == trening["naziv"]:
                            with open("mesta.txt", "r", encoding = "utf-8") as file3:
                                mesta = {}
                                lines = file3.readlines()
                                for line in lines:
                                    linija = line.split("|")
                                    mesta = {
                                        "korisnik": linija[0],
                                        "sifra": linija[1],
                                        "zauzeto": linija[2],
                                        "datum": linija[3].strip()
                                    }
                                    if recnik["sifra"] in mesta["sifra"]:
                                        with open("ljudi.txt", "r", encoding = "utf-8") as file4:
                                            ljudi = {}
                                            lines = file4.readlines()
                                            for line in lines:
                                                linija = line.split("|")
                                                ljudi = {
                                                    "korisnicko ime": linija[0],
                                                    "ime": linija[2],
                                                    "prezime": linija[3],
                                                }
                                                if ljudi["korisnicko ime"] == mesta["korisnik"]:
                                                    ispis = mesta["sifra"].ljust(8) + "|" + ljudi["korisnicko ime"].ljust(18) + "|" + ljudi["ime"].ljust(16) + "|" + ljudi["prezime"].ljust(16) + "|" + trening["naziv"].ljust(12) + "|" + mesta["datum"].ljust(12) + "|" + recnik["pocetak"].ljust(10) + "|" + recnik["kraj"].ljust(8) + "|" + recnik["sala"].ljust(8) + "|" + mesta["zauzeto"]
                                                    print(ispis)
                                                    print("-"*150)
        if ispis == "":
            print("Nema podataka.")
    meni_instruktor(k_ime)

def rezervacija_instruktor(k_ime):
    print("========== REZERVACIJE ==========") 
    print("Kako želite da rezervišete termin?")
    print("1. Pretragom.")
    print("2. Direktnim unosom šifre.")
    print("0. Nazad")
    izbor = input("Izaberite opciju: ")
    while True:
        match izbor:
            case "1":
                inst_pretraga1(k_ime)
            case "2":
                inst_pretraga2(k_ime)
            case "0":
                meni_instruktor(k_ime)
            case _:
                print("Pogrešan unos.")
                rezervacija_instruktor(k_ime)
    

def inst_pretraga1(k_ime):
    print("\n{0:15}{1:8}{2:14}".format("Naziv", "Sifra", "Datum"))
    print("-"*50)
    with open("program.txt", "r", encoding = "utf-8") as file:
        trening = {}
        lista_sifri = []
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            trening = {
                "naziv": linija[0],
                "instruktor": linija[3]
            }
            if k_ime == trening["instruktor"]:
                with open("program.txt", "r", encoding = "utf-8") as file:
                    program = {}
                    lines = file.readlines()
                    for line in lines:
                        linija = line.split("|")
                        program = {
                            "naziv": linija[0],
                            "paket": linija[5].strip()
                        }
                        if program["naziv"] == trening["naziv"]:
                            paket_program = program["paket"]
                with open("dostupni.txt", "r", encoding = "utf-8") as file2:
                    dostupni = {}
                    lines = file2.readlines()
                    for line in lines:
                        linija = line.split("|")
                        dostupni = {
                            "naziv": linija[0],
                            "sifra": linija[1],
                            "datum": linija[2].strip()
                        }
                        if trening["naziv"] == dostupni["naziv"]:
                            print(dostupni["naziv"].ljust(15) + "|" + dostupni["sifra"].ljust(8) + "|" + dostupni["datum"].ljust(14))
                            print("-"*50)
                            lista_sifri.append(dostupni["sifra"])
        sifra = input("Unesite sifru: ")
        if sifra in lista_sifri:
            slobodna_mesta_inst(k_ime, sifra, paket_program)
        else:
            print("Ne postoji.")
    meni_instruktor(k_ime)

def inst_pretraga2(k_ime):
    with open("program.txt", "r", encoding = "utf-8") as file:
        trening = {}
        lista_sifri = []
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            trening = {
                "naziv": linija[0],
                "instruktor": linija[3]
            }
            if k_ime == trening["instruktor"]:
                with open("program.txt", "r", encoding = "utf-8") as file:
                    program = {}
                    lines = file.readlines()
                    for line in lines:
                        linija = line.split("|")
                        program = {
                            "naziv": linija[0],
                            "paket": linija[5].strip()
                        }
                        if program["naziv"] == trening["naziv"]:
                            paket_program = program["paket"]
                with open("dostupni.txt", "r", encoding = "utf-8") as file2:
                    dostupni = {}
                    lines = file2.readlines()
                    for line in lines:
                        linija = line.split("|")
                        dostupni = {
                            "naziv": linija[0],
                            "sifra": linija[1],
                            "datum": linija[2].strip()
                        }
                        if trening["naziv"] == dostupni["naziv"]:
                            lista_sifri.append(dostupni["sifra"])
        sifra = input("Unesite sifru: ")
        if sifra in lista_sifri:
            slobodna_mesta_inst(k_ime, sifra, paket_program)
        else:
            print("Ne postoji.")
    meni_instruktor(k_ime)

def slobodna_mesta_inst(k_ime, sifra, paket_program):
    unos_ime = input("Unesite korisničko ime na koje će ići rezervacija treninga: ")
    with open("ljudi.txt", "r", encoding = "utf-8") as file1:
        korisnici = {}
        imena = []
        lines = file1.readlines()
        for line in lines:
            linija = line.split("|")
            username = linija[0]
            korisnici[username] = {
                "ime": linija[0],
                "status": linija[5],
                "paket": linija[6]
            }
            if korisnici[username]["ime"] == unos_ime:
                paket_korisnik = korisnici[username]["paket"]
            imena.append(korisnici[username]["ime"])
        if unos_ime in imena:
            if korisnici[unos_ime]["status"] == "neaktivan":
                print("Greška. Korisnik je neaktivan.")
                rezervacija_instruktor(k_ime)
            elif paket_korisnik == "standard" and paket_program == "premium":
                print("Greška. Korisnik nema paket koji odgovara ovom treningu.")
                rezervacija_instruktor(k_ime)
            else:
                with open("dostupni.txt", "r", encoding = "utf-8") as file1:
                    dostupni = {}
                    zauzeto_sifre = []
                    lista_sifri = []
                    matrica = None
                    zauzeto = []
                    lines = file1.readlines()
                    for line in lines:
                        linija = line.split("|")
                        dostupni = {"sifra": linija[1]}
                        lista_sifri.append(dostupni["sifra"])
                        if sifra in lista_sifri:
                            with open("mesta.txt", "r", encoding = "utf-8") as file2:
                                mesta = {}
                                lines = file2.readlines()
                                for line in lines:
                                    linija = line.split("|")
                                    mesta = {
                                        "sifra": linija[1],
                                        "zauzeto": linija[2],
                                        "datum": linija[3]
                                    }
                                    zauzeto_sifre.append(mesta["sifra"])
                                    if sifra == mesta["sifra"]:
                                        with open("trening.txt", "r", encoding = "utf-8") as file3:
                                            trening = {}
                                            lines = file3.readlines()
                                            for line in lines:
                                                linija = line.split("|")
                                                trening = {
                                                    "sifra": linija[0],
                                                    "sala": linija[1]
                                                }
                                                if trening["sifra"] in sifra:
                                                    with open("sala.txt", "r", encoding = "utf-8") as file4:
                                                        sala = {}
                                                        lines = file4.readlines()
                                                        for line in lines:
                                                            linija = line.split("|")
                                                            sala = {
                                                                "sala": linija[0],
                                                                "red": linija[2],
                                                                "kolone": linija[3]
                                                            }
                                                            redovi = int(sala["red"])
                                                            kolone = sala["kolone"].strip().split(", ")
                                                            if trening["sala"] == sala["sala"]:
                                                                matrica = [[oznaka for oznaka in kolone] for _ in range(redovi)]
                                                                podaci = mesta["zauzeto"].split(", ")
                                                                for p in range(0, len(podaci), 2):
                                                                    zauzeto.append((podaci[p], int(podaci[p + 1])))
                                                                    for i, j in zauzeto:
                                                                        if i in kolone and 1 <= j <= redovi:
                                                                            kol_idx = kolone.index(i)
                                                                            red_idx = j - 1
                                                                            matrica[red_idx][kol_idx] = 'X'
                                    elif sifra not in zauzeto_sifre:
                                        with open("trening.txt", "r", encoding = "utf-8") as file3:
                                            trening = {}
                                            lines = file3.readlines()
                                            for line in lines:
                                                linija = line.split("|")
                                                trening = {
                                                    "sifra": linija[0],
                                                    "sala": linija[1]
                                                }
                                                if trening["sifra"] in sifra:
                                                    with open("sala.txt", "r", encoding = "utf-8") as file4:
                                                        sala = {}
                                                        lines = file4.readlines()
                                                        for line in lines:
                                                            linija = line.split("|")
                                                            sala = {
                                                                "sala": linija[0],
                                                                "red": linija[2],
                                                                "kolone": linija[3]
                                                            }
                                                            redovi = int(sala["red"])
                                                            kolone = sala["kolone"].strip().split(", ")
                                                            if trening["sala"] == sala["sala"]:
                                                                matrica = [[oznaka for oznaka in kolone] for _ in range(redovi)]
                    for red in matrica:
                        print(" ".join(red))
        

            while True:
                unos = input("Unesite mesto (red, kolona): ")
                try:
                    if ", " not in unos:
                        raise ValueError("Neispravan unos!")
                    unos_kolona, unos_red = unos.split(", ")
                    if not unos_red.isdigit():
                        raise ValueError("Neispravan unos! Red mora biti broj.")
                    unos_red = int(unos_red)
                    unos_kolona = unos_kolona.capitalize()
                    if (unos_kolona, unos_red) in zauzeto:
                        print("Mesto je zauzeto.")
                        continue
                    zauzeto.append((unos_kolona, unos_red))
                    if unos_kolona not in kolone or not (1 <= unos_red <= redovi):
                        print("Pogresan unos. Mesto ne postoji.")
                        continue
                    kol_idx = kolone.index(unos_kolona)
                    red_idx = unos_red - 1
                    matrica[red_idx][kol_idx] = 'X'
                    for red in matrica:
                        print(" ".join(red))
                    with open("mesta.txt", "a", encoding = "utf-8") as fajl:
                        datum = datetime.now()
                        datum_n = datum.strftime("%d.%m.%Y.")
                        fajl.write(unos_ime + "|" + sifra + "|" + unos_kolona + ", " + str(unos_red) + "|" + datum_n + "\n")
                    break
                except (ValueError, IndexError):
                    print("Neispravan unos!")
    jos_inst(k_ime)

def jos_inst(k_ime):
    print("Da li zelite da rezervisete jos mesta?")
    print("1. Da")
    print("2. Ne")
    while True:
        izbor = input("Izaberite opciju: ")
        if izbor == "1":
            rezervacija_instruktor(k_ime)
        elif izbor == "2":
            meni_instruktor(k_ime)
        else:
            print("Pogresan unos. Probajte ponovo.")

def meni_prijavljen(k_ime):
    print("========== MENI ==========")
    print("1. Rezervacija mesta.")
    print("2. Pregled rezervisanih mesta.")
    print("3. Poništavanje rezervacije mesta.")
    print("0. Odjava")
    while True:
        izbor = input("Izaberite opciju: ")
        match izbor:
            case "0":
                meni()
            case "1":
                rezervacija(k_ime)
            case "2":
                rezervisano(k_ime)
            case "3":
                ponistavanje(k_ime)
            case _:
                print("Pogresan unos. ")

def ponistavanje(k_ime):
    print("========== PONISTAVANJE REZERVACIJA ==========")
    print("\n{0:12}|{1:8}|{2:6}|{3:12}".format("Ime", "Sifra", "Mesto", "Datum"))
    print("-"*100)
    nova_lista = []
    pronadjeno = False
    with open("mesta.txt", "r", encoding = "utf-8") as file:
        rez = {}
        danas = datetime.now().date()
        sifre = []
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            rez = {
                "korisnik": linija[0],
                "sifra": linija[1],
                "mesto": linija[2],
                "datum": linija[3].strip()
            }
            if k_ime == rez["korisnik"]:
                sifre.append(rez["sifra"])
                print(k_ime.ljust(12) + "|" + rez["sifra"].ljust(8) + "|" + rez["mesto"].ljust(6) + "|" + rez["datum"].ljust(12))
                print("-"*100)
        with open("dostupni.txt", "r", encoding = "utf-8") as file2:
            if not sifre:
                print("Nemate nijednu aktivnu rezervaciju.")
                return
            while True:
                brisanje = input("Unesite šifru rezervacije koju želite da poništite: ")
                if len(brisanje) == 6 and brisanje[:4].isdigit() and brisanje[4:].isalpha() and brisanje[4:].isupper():
                    dostupni = {}
                    lines2 = file2.readlines()
                    if brisanje in sifre:
                        for line2 in lines2:
                            linija2 = line2.split("|")
                            dostupni = {
                            "sifra": linija2[1],
                            "datum": linija2[2].strip()
                            }
                            if brisanje == dostupni["sifra"]:
                                datum_treninga = datetime.strptime(dostupni["datum"], "%d.%m.%Y.").date()
                                if danas > datum_treninga:
                                    print("Nije moguće poništiti rezervaciju jer je rezervacija istekla.")
                                    meni_prijavljen(k_ime)
                                else:
                                    for line in lines:
                                        if brisanje not in line:
                                            nova_lista.append(line)
                                        else:
                                            pronadjeno = True
                    with open("mesta.txt", "w", encoding="utf-8") as file:
                        file.writelines(nova_lista)
                    if pronadjeno:
                        print("Rezervacija uspešno poništena!")
                        jos_ponistavanje(k_ime)
                else:
                    print("Pogrešan unos. Obratite pažnju na format šifre.")



def jos_ponistavanje(k_ime):
    print("Da li želite da poništite još rezervacija?")
    print("1. Da")
    print("2. Ne")
    while True:
        izbor = input("Izaberite opciju: ")
        if izbor == "1":
            ponistavanje(k_ime)
        elif izbor == "2":
            meni_prijavljen(k_ime)
        else:
            print("Pogresan unos. Probajte ponovo.")       


def rezervisano(k_ime):
    print("========== REZERVACIJE ==========")
    print("\n{0:12}|{1:8}|{2:10}|{3:10}|{4:8}|{5:15}".format("Naziv", "Sifra", "Sala", "Pocetak", "Kraj", "Datum"))
    print("-"*100)
    with open("mesta.txt", "r", encoding = "utf-8") as file1:
        rez = {}
        ispis = ""
        lines = file1.readlines()
        for line in lines:
            linija = line.split("|")
            rez = {
                "korisnik": linija[0],
                "sifra": linija[1],
                "mesto": linija[2],
                "datum": linija[3].strip()
            }
            if k_ime == rez["korisnik"]:
                with open("trening.txt", "r", encoding = "utf-8") as file2:
                    trening = {}
                    lines = file2.readlines()
                    for line in lines:
                        linija = line.split("|")
                        trening = {
                            "sifra": linija[0],
                            "sala": linija[1],
                            "pocetak": linija[2],
                            "kraj": linija[3],
                            "naziv": linija[5].strip()
                        }
                        if trening["sifra"] in rez["sifra"]:
                            ispis = trening["naziv"].ljust(12) + "|" + rez["sifra"].ljust(8) + "|" + trening["sala"].ljust(10) + "|" + trening["pocetak"].ljust(10) + "|" + trening["kraj"].ljust(8) + "|" + rez["datum"]
                            print(ispis)
                            print("-"*100)
        if ispis == "":
            print("Nema podataka.")
    meni_prijavljen(k_ime)        

def rezervacija(k_ime):
    print("========== REZERVACIJE ==========") 
    print("Kako želite da rezervišete termin?")
    print("1. Pretragom.")
    print("2. Direktnim unosom šifre.")
    print("0. Nazad")
    izbor = input("Izaberite jednu od ponuđenih opcija: ")
    with open("ljudi.txt", "r", encoding = "utf-8") as file:
        lines = file.readlines()
        recnik = {}
        for line in lines:
            linija = line.split("|")
            username = linija[0]
            recnik[username] = {
                "status": linija[5]
            }
        match izbor:
            case "0":
                meni_prijavljen(k_ime)
            case "1":
                if recnik[k_ime]["status"] == "aktivan":
                    reg_clan_pretraga1(k_ime)
                else:
                    print("Greška. Korisnik je neaktivan.")
            case "2":
                if recnik[k_ime]["status"] == "aktivan":
                    reg_clan_pretraga2(k_ime)
                else:
                    print("Greška. Korisnik je neaktivan.")
            case _:
                print("Pogrešan unos.")
    rezervacija(k_ime)

def reg_clan_pretraga1(k_ime):
    print("========== REZERVACIJE ==========")
    with open("ljudi.txt", "r", encoding="utf-8") as file:
        ljudi = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            ljudi = {
                "korisnicko ime": linija[0],
                "paket": linija[6]
            }
            if ljudi["korisnicko ime"] == k_ime:
                paket_korisnik = ljudi["paket"]
    print("\n{0:15}{1:8}{2:14}".format("Naziv", "Sifra", "Datum"))
    print("-"*50)
    with open("dostupni.txt", "r", encoding = "utf-8") as file:
        dostupni = {}
        lista_sifri = []
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            dostupni = {
                "trening": linija[0],
                "sifra": linija[1],
                "datum": linija[2].strip()
            }
            print(dostupni["trening"].ljust(15) + "|" + dostupni["sifra"].ljust(8) + "|" + dostupni["datum"].ljust(14))
            print("-"*50)
        sifra = input("Unesite sifru: ")
        if not (len(sifra) == 6 and sifra[:4].isdigit() and sifra[4:].isalpha() and sifra[4:].isupper()):
            print("Pogrešan format šifre.")
            rezervacija(k_ime)
        for line in lines:
            linija = line.split("|")
            dostupni = {
                "trening": linija[0],
                "sifra": linija[1],
                "datum": linija[2].strip()
            }
            if sifra == dostupni["sifra"]:
                trening = dostupni["trening"]
            lista_sifri.append(dostupni["sifra"])
    with open("program.txt", "r", encoding="utf-8") as file:
        program = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            program = {
                "trening": linija[0],
                "paket": linija[5].strip()
            }
            if program["trening"] == trening:
                paket_program = program["paket"] 
    if sifra in lista_sifri and (paket_korisnik == "premium" or paket_korisnik == paket_program):
        slobodna_mesta(k_ime, sifra)
    elif paket_korisnik == "standard" and paket_program == "premium":
        print("Ne možete rezervisati odabrani trening jer nemate odgovarajući paket.")
    else:
        print("Ne postoji.")
    meni_prijavljen(k_ime)

def reg_clan_pretraga2(k_ime):
    print("========== REZERVACIJE ==========")
    with open("ljudi.txt", "r", encoding="utf-8") as file:
        ljudi = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            ljudi = {
                "korisnicko ime": linija[0],
                "paket": linija[6]
            }
            if ljudi["korisnicko ime"] == k_ime:
                paket_korisnik = ljudi["paket"]
    with open("dostupni.txt", "r", encoding = "utf-8") as file:
        dostupni = {}
        lista_sifri = []
        lines = file.readlines()
        sifra = input("Unesite sifru: ")
        if not (len(sifra) == 6 and sifra[:4].isdigit() and sifra[4:].isalpha() and sifra[4:].isupper()):
            print("Pogrešan format šifre.")
            rezervacija(k_ime)
        for line in lines:
            linija = line.split("|")
            dostupni = {
                "trening": linija[0],
                "sifra": linija[1],
                "datum": linija[2].strip()
            }
            if sifra == dostupni["sifra"]:
                trening = dostupni["trening"]
            lista_sifri.append(dostupni["sifra"])
    with open("program.txt", "r", encoding="utf-8") as file:
        program = {}
        lines = file.readlines()
        for line in lines:
            linija = line.split("|")
            program = {
                "trening": linija[0],
                "paket": linija[5].strip()
            }
            if program["trening"] == trening:
                paket_program = program["paket"] 
    if sifra in lista_sifri and (paket_korisnik == "premium" or paket_korisnik == paket_program):
        slobodna_mesta(k_ime, sifra)
    elif paket_korisnik == "standard" and paket_program == "premium":
        print("Ne možete rezervisati odabrani trening jer nemate odgovarajući paket.")
    else:
        print("Ne postoji.")
    meni_prijavljen(k_ime)
        
def slobodna_mesta(k_ime, sifra):
    print("========== REZERVACIJE ==========")
    with open("dostupni.txt", "r", encoding = "utf-8") as file1:
        dostupni = {}
        zauzeto_sifre = []
        lista_sifri = []
        matrica = None
        zauzeto = []
        lines = file1.readlines()
        for line in lines:
            linija = line.split("|")
            dostupni = {"sifra": linija[1]}
            lista_sifri.append(dostupni["sifra"])
            if sifra in lista_sifri:
                with open("mesta.txt", "r", encoding = "utf-8") as file2:
                    mesta = {}
                    lines = file2.readlines()
                    for line in lines:
                        linija = line.split("|")
                        mesta = {
                            "sifra": linija[1],
                            "zauzeto": linija[2],
                            "datum": linija[3]
                        }
                        zauzeto_sifre.append(mesta["sifra"])
                        if sifra == mesta["sifra"]:
                            with open("trening.txt", "r", encoding = "utf-8") as file3:
                                trening = {}
                                lines = file3.readlines()
                                for line in lines:
                                    linija = line.split("|")
                                    trening = {
                                        "sifra": linija[0],
                                        "sala": linija[1]
                                    }
                                    if trening["sifra"] in sifra:
                                        with open("sala.txt", "r", encoding = "utf-8") as file4:
                                            sala = {}
                                            lines = file4.readlines()
                                            for line in lines:
                                                linija = line.split("|")
                                                sala = {
                                                    "sala": linija[0],
                                                    "red": linija[2],
                                                    "kolone": linija[3]
                                                }
                                                redovi = int(sala["red"])
                                                kolone = sala["kolone"].strip().split(", ")
                                                if trening["sala"] == sala["sala"]:
                                                    matrica = [[oznaka for oznaka in kolone] for _ in range(redovi)]
                                                    podaci = mesta["zauzeto"].split(", ")
                                                    for p in range(0, len(podaci), 2):
                                                        zauzeto.append((podaci[p], int(podaci[p + 1])))
                                                        for i, j in zauzeto:
                                                            if i in kolone and 1 <= j <= redovi:
                                                                kol_idx = kolone.index(i)
                                                                red_idx = j - 1
                                                                matrica[red_idx][kol_idx] = 'X'
                        elif sifra not in zauzeto_sifre:
                            with open("trening.txt", "r", encoding = "utf-8") as file3:
                                trening = {}
                                lines = file3.readlines()
                                for line in lines:
                                    linija = line.split("|")
                                    trening = {
                                        "sifra": linija[0],
                                        "sala": linija[1]
                                    }
                                    if trening["sifra"] in sifra:
                                        with open("sala.txt", "r", encoding = "utf-8") as file4:
                                            sala = {}
                                            lines = file4.readlines()
                                            for line in lines:
                                                linija = line.split("|")
                                                sala = {
                                                    "sala": linija[0],
                                                    "red": linija[2],
                                                    "kolone": linija[3]
                                                }
                                                redovi = int(sala["red"])
                                                kolone = sala["kolone"].strip().split(", ")
                                                if trening["sala"] == sala["sala"]:
                                                    matrica = [[oznaka for oznaka in kolone] for _ in range(redovi)]
        for red in matrica:
            print(" ".join(red))
        

    while True:
        unos = input("Unesite mesto (red, kolona): ")
        try:
            if ", " not in unos:
                raise ValueError("Neispravan unos!")
            unos_kolona, unos_red = unos.split(", ")
            if not unos_red.isdigit():
                raise ValueError("Neispravan unos! Red mora biti broj.")
            unos_red = int(unos_red)
            unos_kolona = unos_kolona.capitalize()
            if (unos_kolona, unos_red) in zauzeto:
                print("Mesto je zauzeto.")
                continue
            zauzeto.append((unos_kolona, unos_red))
            if unos_kolona not in kolone or not (1 <= unos_red <= redovi):
                print("Pogresan unos. Mesto ne postoji.")
                continue
            kol_idx = kolone.index(unos_kolona)
            red_idx = unos_red - 1
            matrica[red_idx][kol_idx] = 'X'
            for red in matrica:
                print(" ".join(red))
            with open("mesta.txt", "a", encoding = "utf-8") as fajl:
                datum = datetime.now()
                datum_n = datum.strftime("%d.%m.%Y.")
                fajl.write(k_ime + "|" + sifra + "|" + unos_kolona + ", " + str(unos_red) + "|" + datum_n + "\n")
            break
        except (ValueError, IndexError):
            print("Neispravan unos!")
    jos(k_ime)

def jos(k_ime):
    print("Da li zelite da rezervisete jos mesta?")
    print("1. Da")
    print("2. Ne")
    while True:
        izbor = input("Izaberite opciju: ")
        if izbor == "1":
            rezervacija(k_ime)
        elif izbor == "2":
            meni_prijavljen(k_ime)
        else:
            print("Pogresan unos. Probajte ponovo.")  
    
def pregled():
    print("========== PREGLED DOSTUPNIH PROGRAMA TRENINGA ==========")
    print("\n{0:15}|{1:20}|{2:10}|{3:20}|{4:50}|{5:15}".format("Naziv", "Vrsta", "Trajanje", "Instruktor", "Opis", "Paket"))
    with open("program.txt", "r", encoding = "utf-8") as file:
        program = {}
        linije = file.readlines()
        for line in linije:
            linija = line.split("|")
            program = {
                "naziv": linija[0],
                "plan": linija[1],
                "trajanje": linija[2],
                "instruktor": linija[3],
                "opis": linija[4],
                "paket": linija[5]
            }
            print("-"*150)
            print(program["naziv"].ljust(15) + "|" + program["plan"].ljust(20) + "|" + program["trajanje"].ljust(10) + "|" + program["instruktor"].ljust(20) + "|" + program["opis"].ljust(50) + "|" + program["paket"])
    print("-"*150)
    meni()

def naziv():
    print("========== PRETRAGA PO NAZIVU ==========")
    naziv = input("Unesite naziv programa treninga: ")
    ispis = ""
    print("\n{0:15}|{1:20}|{2:10}|{3:20}|{4:50}|{5:15}".format("Naziv", "Vrsta", "Trajanje", "Instruktor", "Opis", "Paket"))
    print("-"*150)
    with open("program.txt", "r", encoding = "utf-8") as file:
        linije = file.readlines()
        for line in linije:
            linija = line.split("|")
            if linija[0] == naziv:
                ispis = linija[0].ljust(15) + "|" + linija[1].ljust(20) + "|" + linija[2].ljust(10) + "|" + linija[3].ljust(20) + "|" + linija[4].ljust(50) + "|" + linija[5]
                print(ispis)
                print("-"*150)
        if ispis == "":
            print("Ne postoji trening pod unetim nazivom.")
    pretraga()

def vrsta():
    print("========== PRETRAGA PO VRSTI ==========")
    vrsta = input("Unesite vrstu programa treninga: ")
    ispis = ""
    print("{0:15}|{1:20}|{2:10}|{3:20}|{4:50}|{5:15}".format("Naziv", "Vrsta", "Trajanje", "Instruktor", "Opis", "Paket"))
    print("-"*150)
    with open("program.txt", "r", encoding = "utf-8") as file:
        linije = file.readlines()
        for line in linije:
            linija = line.split("|")
            if linija[1] == vrsta:
                ispis = linija[0].ljust(15) + "|" + linija[1].ljust(20) + "|" + linija[2].ljust(10) + "|" + linija[3].ljust(20) + "|" + linija[4].ljust(50) + "|" + linija[5]
                print(ispis)
                print("-"*150)
        if ispis == "":
            print("Ne postoji trening pod unetom vrstom.")
    pretraga()

def trajanje():
    print("========== PRETRAGA PO TRAJANJU ==========")
    minimalno = input("Unesite minimalno trajanje treninga: ")
    maksimalno = input("Unesite maksimalno trajanje treninga: ")
    ispis = ""
    print("{0:15}|{1:20}|{2:10}|{3:20}|{4:50}|{5:15}".format("Naziv", "Vrsta", "Trajanje", "Instruktor", "Opis", "Paket"))
    print("-"*150)
    with open("program.txt", "r", encoding = "utf-8") as file:
        linije = file.readlines()
        for line in linije:
            linija = line.split("|")
            if int(minimalno) <= int(linija[2]) and int(maksimalno) >= int(linija[2]):
                ispis = linija[0].ljust(15) + "|" + linija[1].ljust(20) + "|" + linija[2].ljust(10) + "|" + linija[3].ljust(20) + "|" + linija[4].ljust(50) + "|" + linija[5]
                print(ispis)
                print("-"*150)
        if ispis == "":
            print("Ne postoji trening u izabranom opsegu trajanja.")
    pretraga()

def paket():
    print("========== PRETRAGA PO PAKETU ==========")
    paket = input("Unesite paket programa treninga: ")
    ispis = ""
    print("{0:15}|{1:20}|{2:10}|{3:20}|{4:50}|{5:15}".format("Naziv", "Vrsta", "Trajanje", "Instruktor", "Opis", "Paket"))
    print("-"*150)
    with open("program.txt", "r", encoding = "utf-8") as file:
        linije = file.readlines()
        for line in linije:
            linija = line.split("|")
            if linija[5] == paket + "\n":
                ispis = linija[0].ljust(15) + "|" + linija[1].ljust(20) + "|" + linija[2].ljust(10) + "|" + linija[3].ljust(20) + "|" + linija[4].ljust(50) + "|" + linija[5]
                print(ispis)
                print("-"*150)
        if ispis == "":
            print("Ne postoji trening sa izabranim paketom.")
    pretraga()

def pretraga():
    print("========== PRETRAGA PROGRAMA TRENINGA ==========")
    print("1. Pretraga po nazivu.")
    print("2. Pretraga po vrsti.")
    print("3. Pretraga po trajanju.")
    print("4. Pretraga po paketu.")
    print("0. Nazad.")
    while True:
        izbor = input("Izaberite opciju: ")
        match izbor:
            case "1":
                naziv()
            case "2":
                vrsta()
            case "3":
                trajanje()
            case "4":
                paket()
            case "0":
                meni()
            case _:
                print("Pogresan unos.")
def v_pretraga():
    print("========== VIŠEKRITERIJUMSKA PRETRAGA PROGRAMA TRENINGA ==========")
    print("1. Pretraga po nazivu.")
    print("2. Pretraga po vrsti.")
    print("3. Pretraga po trajanju.")
    print("4. Pretraga po paketu.")
    print("0. Kraj unosa.")
    validne_opcije = {"1", "2", "3", "4"}
    lista_opcija = set()
    while len(lista_opcija) < 4:
        opcija = input("Unesite opcije po kojima želite da pretražujete: ")
        if opcija == "0":
            break
        elif opcija in validne_opcije:
            if opcija not in lista_opcija:
                lista_opcija.add(opcija)
            else:
                print("Opcija je već uneta.")
        else:
            print("Pogrešan unos. Unesite broj između 1 i 4 ili 0 za kraj unosa.")
    vpretraga(lista_opcija)

def vpretraga(lista_opcija):
    with open ("program.txt", "r", encoding = "utf-8") as file:
        programs = [line.strip().split("|") for line in file]
    filtered_programs = programs
    lista_opcija = sorted(lista_opcija)
    for option in lista_opcija:
        if option == "1":
            naziv = input("Unesite naziv treninga: ")
            filtered_programs = [p for p in filtered_programs if p[0] == naziv]
        elif option == "2":
            vrsta = input("Unesite vrstu treninga: ")
            filtered_programs = [p for p in filtered_programs if p[1] == vrsta]
        elif option == "3":
            minimal = eval(input("Unesite minimalno trajanje: "))
            maximal = eval(input("Unesite maksimalno trajanje: "))
            filtered_programs = [p for p in filtered_programs if minimal <= int(p[2]) <= maximal]
        elif option == "4":
            paket = input("Unesite naziv paketa: ")
            filtered_programs = [p for p in filtered_programs if p[5].strip() == paket]
    ispis(filtered_programs)

def ispis(programs):   
    print("========== REZULTATI PRETRAGE ==========")
    if programs:
        print("\n{0:10}|{1:13}|{2:3}|{3:13}|{4:60}|{5:9}".format("Naziv", "Vrsta", "Trajanje", "Instruktor", "Opis", "Paket"))
        print("-"*100)
        for p in programs:
            print(f"{p[0].ljust(10)}|{p[1].ljust(13)}|{p[2].ljust(3)}|{p[3].ljust(13)}|{p[4].ljust(60)}|{p[5].strip().ljust(9)}")
            print("-"*100)
    else:
        print("Nema rezultata koji odgovaraju unetim kriterijumima. ")
    meni()

def t_pretraga():
    print("========== PRETRAGA TERMINA TRENINGA ==========")
    print("1. Pretraga po programu treninga.")
    print("2. Pretraga po salama.")
    print("3. Pretraga po uplaćenom paketu.")
    print("4. Pretraga po datumu održavanja treninga.")
    print("5. Pretraga po vremenu početka i kraja treninga.")
    print("0. Nazad")
    while True:
        izbor = input("Izaberite opciju: ")
        match izbor:
            case "1":
                program()
            case "2":
                sala()
            case "3":
                uplaceni_paket()
            case "4":
                datum()
            case "5":
                vreme()
            case "0":
                meni()
            case _:
                print("Pogresan unos.")

def program():
        print("========== PRETRAGA TERMINA TRENINGA ==========")
        unos = input("Unesite naziv programa treninga: ")
        ispis = ""
        print("\n{0:12}|{1:15}|{2:8}|{3:14}|{4:10}|{5:6}|{6:10}".format("Naziv", "Vrsta", "Sala", "Datum", "Pocetak", "Kraj", "Paket"))
        print("-"*100)
        with open("trening.txt", "r", encoding = "utf-8") as file1:
            trening = {}
            lines = file1.readlines()
            for line in lines:
                linija = line.split("|")
                trening = {
                    "sifra": linija[0],
                    "sala": linija[1],
                    "pocetak": linija[2],
                    "kraj": linija[3],
                    "dan": linija[4],
                    "naziv": linija[5].strip(),
                }
                if unos in trening["naziv"]:
                    with open("dostupni.txt", "r", encoding = "utf-8") as file2:
                        dostupni = {}
                        lines = file2.readlines()
                        for line in lines:
                            linija = line.split("|")
                            dostupni = {
                                "trening": linija[0],
                                "sifra": linija[1],
                                "datum": linija[2].strip()
                            }
                            if trening["sifra"] in dostupni["sifra"]:
                                with open("program.txt", "r", encoding = "utf-8") as file3:
                                    program = {}
                                    lines = file3.readlines()
                                    for line in lines:
                                        linija = line.split("|")
                                        program = {
                                            "trening": linija[0],
                                            "vrsta": linija[1],
                                            "trajanje": linija[2],
                                            "instruktor": linija[3],
                                            "opis": linija[4],
                                            "paket": linija[5].strip(),
                                        }
                                        if unos in program["trening"]:
                                           ispis = program["trening"].ljust(12) + "|" + program['vrsta'].ljust(15) + "|" + trening['sala'].ljust(8) + "|" + dostupni['datum'].ljust(14) + "|" + trening['pocetak'].ljust(10) + "|" + trening['kraj'].ljust(6) + "|" + program['paket'].ljust(10)                                           
                                           print(ispis)
                                           print("-"*100)
        if ispis == "":
            print("Ne postoji trening pod unetim nazivom.")
        t_pretraga()

def sala():
    print("========== PRETRAGA TERMINA TRENINGA ==========")
    unos = input("Unesite naziv sale u kojoj se održava trening: ")
    ispis = ""
    print("\n{0:12}|{1:15}|{2:8}|{3:14}|{4:10}|{5:6}|{6:10}".format("Naziv", "Vrsta", "Sala", "Datum", "Pocetak", "Kraj", "Paket"))
    print("-"*100)
    with open("trening.txt", "r", encoding = "utf-8") as file1:
        trening = {}
        lines = file1.readlines()
        for line in lines:
            linija = line.split("|")
            trening = {
                "sifra": linija[0],
                "sala": linija[1],
                "pocetak": linija[2],
                "kraj": linija[3],
                "dan": linija[4],
                "naziv": linija[5].strip(),
            }
            if unos in trening["sala"]:
                with open("dostupni.txt", "r", encoding = "utf-8") as file2:
                    dostupni = {}
                    lines = file2.readlines()
                    for line in lines:
                        linija = line.split("|")
                        dostupni = {
                            "trening": linija[0],
                            "sifra": linija[1],
                            "datum": linija[2].strip()
                        }
                        if trening["sifra"] in dostupni["sifra"]:
                            with open("program.txt", "r", encoding = "utf-8") as file3:
                                program = {}
                                lines = file3.readlines()
                                for line in lines:
                                    linija = line.split("|")
                                    program = {
                                        "trening": linija[0],
                                        "vrsta": linija[1],
                                        "trajanje": linija[2],
                                        "instruktor": linija[3],
                                        "opis": linija[4],
                                        "paket": linija[5].strip(),
                                    }
                                    if trening["naziv"] in program["trening"]:
                                        ispis = program["trening"].ljust(12) + "|" + program['vrsta'].ljust(15) + "|" + trening['sala'].ljust(8) + "|" + dostupni['datum'].ljust(14) + "|" + trening['pocetak'].ljust(10) + "|" + trening['kraj'].ljust(6) + "|" + program['paket'].ljust(10)
                                        print(ispis)
                                        print("-"*100)
    if ispis == "":
        print("Uneta sala ne postoji ili se nijedan trening ne održava u njoj.")
    t_pretraga()

def uplaceni_paket():
    print("========== PRETRAGA TERMINA TRENINGA ==========")
    unos = input("Unesite naziv uplaćenog paketa treninga: ")
    ispis = ""
    print("\n{0:12}|{1:15}|{2:8}|{3:14}|{4:10}|{5:6}|{6:10}".format("Naziv", "Vrsta", "Sala", "Datum", "Pocetak", "Kraj", "Paket"))
    print("-"*100)
    with open("program.txt", "r", encoding = "utf-8") as file3:
        program = {}
        lines = file3.readlines()
        for line in lines:
            linija = line.split("|")
            program = {
                "trening": linija[0],
                "vrsta": linija[1],
                "trajanje": linija[2],
                "instruktor": linija[3],
                "opis": linija[4],
                "paket": linija[5].strip()
                }
            if unos in program["paket"]:
                with open("trening.txt", "r", encoding = "utf-8") as file1:
                    trening = {}
                    lines = file1.readlines()
                    for line in lines:
                        linija = line.split("|")
                        trening = {
                        "sifra": linija[0],
                        "sala": linija[1],
                        "pocetak": linija[2],
                        "kraj": linija[3],
                        "dan": linija[4],
                        "naziv": linija[5].strip()
                        }
                        if trening["naziv"] in program["trening"]:
                            with open("dostupni.txt", "r", encoding = "utf-8") as file2:
                                dostupni = {}
                                lines = file2.readlines()
                                for line in lines:
                                    linija = line.split("|")
                                    dostupni = {
                                        "trening": linija[0],
                                        "sifra": linija[1],
                                        "datum": linija[2].strip()
                                    }
                                    if trening["sifra"] in dostupni["sifra"]:
                                        ispis = program["trening"].ljust(12) + "|" + program['vrsta'].ljust(15) + "|" + trening['sala'].ljust(8) + "|" + dostupni['datum'].ljust(14) + "|" + trening['pocetak'].ljust(10) + "|" + trening['kraj'].ljust(6) + "|" + program['paket'].ljust(10)
                                        print(ispis)
                                        print("-"*100)
    if ispis == "":
        print("Pogrešan unos ili nepostojeći paket.")
    t_pretraga()

def datum():
    print("========== PRETRAGA TERMINA TRENINGA ==========")
    unos = input("Unesite datum održavanja treninga: ")
    ispis = ""
    print("\n{0:12}|{1:15}|{2:8}|{3:14}|{4:10}|{5:6}|{6:10}".format("Naziv", "Vrsta", "Sala", "Datum", "Pocetak", "Kraj", "Paket"))
    print("-"*100)
    with open("dostupni.txt", "r", encoding = "utf-8") as file2:
        dostupni = {}
        lines = file2.readlines()
        for line in lines:
            linija = line.split("|")
            dostupni = {
                "trening": linija[0],
                "sifra": linija[1],
                "datum": linija[2].strip()
            }
            if unos in dostupni["datum"]:
                with open("trening.txt", "r", encoding = "utf-8") as file1:
                    trening = {}
                    lines = file1.readlines()
                    for line in lines:
                        linija = line.split("|")
                        trening = {
                            "sifra": linija[0],
                            "sala": linija[1],
                            "pocetak": linija[2],
                            "kraj": linija[3],
                            "dan": linija[4],
                            "naziv": linija[5].strip()
                        }
                        if trening["sifra"] in dostupni["sifra"]:
                            with open("program.txt", "r", encoding = "utf-8") as file3:
                                program = {}
                                lines = file3.readlines()
                                for line in lines:
                                    linija = line.split("|")
                                    program = {
                                        "trening": linija[0],
                                        "vrsta": linija[1],
                                        "trajanje": linija[2],
                                        "instruktor": linija[3],
                                        "opis": linija[4],
                                        "paket": linija[5].strip()
                                    }
                                    if trening["naziv"] in program["trening"]:
                                        ispis = program["trening"].ljust(12) + "|" + program['vrsta'].ljust(15) + "|" + trening['sala'].ljust(8) + "|" + dostupni['datum'].ljust(14) + "|" + trening['pocetak'].ljust(10) + "|" + trening['kraj'].ljust(6) + "|" + program['paket'].ljust(10)
                                        print(ispis)
                                        print("-"*100)
    if ispis == "":
        print("Ne postoji trening za uneti datum. Proverite da li ste uneli datum u ispravnom formatu.")
    t_pretraga()

def vreme():
        print("========== PRETRAGA TERMINA TRENINGA ==========")
        unos1 = input("Unesite vreme početka treninga: ")
        unos2 = input("Unesite vreme kraja treninga: ")
        ispis = ""
        print("\n{0:12}|{1:15}|{2:8}|{3:14}|{4:10}|{5:6}|{6:10}".format("Naziv", "Vrsta", "Sala", "Datum", "Pocetak", "Kraj", "Paket"))
        print("-"*100)
        with open("trening.txt", "r", encoding = "utf-8") as file1:
            trening = {}
            lines = file1.readlines()
            for line in lines:
                linija = line.split("|")
                trening = {
                    "sifra": linija[0],
                    "sala": linija[1],
                    "pocetak": linija[2],
                    "kraj": linija[3],
                    "dan": linija[4],
                    "naziv": linija[5].strip(),
                }
                if unos1 in trening["pocetak"] or unos2 in trening["kraj"]:
                    with open("dostupni.txt", "r", encoding = "utf-8") as file2:
                        dostupni = {}
                        lines = file2.readlines()
                        for line in lines:
                            linija = line.split("|")
                            dostupni = {
                                "trening": linija[0],
                                "sifra": linija[1],
                                "datum": linija[2].strip()
                            }
                            if trening["sifra"] in dostupni["sifra"]:
                                with open("program.txt", "r", encoding = "utf-8") as file3:
                                    program = {}
                                    lines = file3.readlines()
                                    for line in lines:
                                        linija = line.split("|")
                                        program = {
                                            "trening": linija[0],
                                            "vrsta": linija[1],
                                            "trajanje": linija[2],
                                            "instruktor": linija[3],
                                            "opis": linija[4],
                                            "paket": linija[5].strip(),
                                        }
                                        if trening["naziv"] in program["trening"]:
                                           ispis = program["trening"].ljust(12) + "|" + program['vrsta'].ljust(15) + "|" + trening['sala'].ljust(8) + "|" + dostupni['datum'].ljust(14) + "|" + trening['pocetak'].ljust(10) + "|" + trening['kraj'].ljust(6) + "|" + program['paket'].ljust(10)
                                           print(ispis)
                                           print("-"*100)
        if ispis == "":
            print("Ne postoji trening za uneto vreme. Proverite da li ste uneli vreme u ispravnom formatu.")
        t_pretraga()

def meni():
    print("========== MENI ==========")
    print("1. Registracija.")
    print("2. Prijava na sistem.")
    print("3. Pregled dostupnih programa treninga.")
    print("4. Pretraga programa treninga.")
    print("5. Višekriterijumska pretraga programa treninga.")
    print("6. Pretraga termina treninga.")
    print("0. Izlaz iz aplikacije.")

    while True:
        izbor = input("Izaberite opciju: ")
        match izbor:
            case "1":
                registracija()
            case "2":
                prijava()
            case "3":
                pregled()
            case "4":
                pretraga()
            case "5":
                v_pretraga()
            case "6":
                t_pretraga()
            case "0":
                exit()
            case _:
                print("Pogresan unos.")
if __name__ == "__main__":
    meni()