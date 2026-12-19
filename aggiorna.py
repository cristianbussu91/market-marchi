import os, json, csv, time

CARTELLA = r"C:\Transito\Copie_EE"
CSV_PATH = r"C:\Users\Utente\Desktop\auto-prezzi\prezzi.csv"
GIA_VISTI = set()

print("Controllo la cartella:", CARTELLA)
print("Aspetto un nuovo file Rainus... non chiudere questa finestra")

while True:
    try:
        files = [f for f in os.listdir(CARTELLA) if f.startswith("rainus_")]
    except FileNotFoundError:
        files = []
    for nome in files:
        if nome in GIA_VISTI:
            continue
        GIA_VISTI.add(nome)
        percorso = os.path.join(CARTELLA, nome)
        print(f"\nNuovo file: {nome}")
        try:
            with open(percorso, encoding="utf-8", errors="ignore") as f:
                dati = json.load(f)
            with open(CSV_PATH, newline="", encoding="utf-8-sig", errors="ignore") as f:
                righe = list(csv.reader(f, delimiter=";"))
            aggiornati = 0
            for prod in dati.get("product", []):
                info = prod.get("prInfo", [])
                if len(info) < 4:
                    continue
                dicitura = str(info[2]).strip().upper()
                barcode = str(info[1]).strip()
                interno = str(info[0]).strip()
                try:
                    prezzo_nuovo = float(str(info[3]).replace(",", "."))
                except:
                    continue
                for r in righe:
                    testo_riga = " ".join(r).upper()
                    if dicitura in testo_riga or barcode in testo_riga or interno in testo_riga:
                        if len(r) > 19:
                            r[19] = f"{prezzo_nuovo:.2f}".replace(".", ",")
                            aggiornati += 1
                            print(f"Trovato: {dicitura} -> {prezzo_nuovo}")
                        break
            with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f, delimiter=";")
                w.writerows(righe)
            print(f"Fatto! Prezzi aggiornati: {aggiornati}")
        except Exception as e:
            print("Errore:", e)
    time.sleep(2)