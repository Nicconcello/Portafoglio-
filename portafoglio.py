import csv
from datetime import datetime
import os
import tkinter as tk

FILE_DATI = "portafoglio.csv"
COLONNE = ["Data", "Tipo", "Categoria", "Importo", "Tipologia_Entrata"]
COLORI = [
    "#4E79A7",
    "#F28E2B",
    "#E15759",
    "#76B7B2",
    "#59A14F",
    "#EDC948",
    "#B07AA1",
    "#FF9DA7",
    "#9C755F",
    "#BAB0AC",
]


def inizializza_file():
    if not os.path.exists(FILE_DATI):
        with open(FILE_DATI, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(COLONNE)


def aggiungi_movimento(tipo):
    data_str = input("Data (YYYY-MM-DD) [Invio per oggi]: ").strip()
    if not data_str:
        data_str = datetime.today().strftime("%Y-%m-%d")
    else:
        try:
            datetime.strptime(data_str, "%Y-%m-%d")
        except ValueError:
            print("Formato data non valido. Usa YYYY-MM-DD")
            return

    categoria = (
        input("Categoria patrimonio: ")
        .strip()
        .capitalize()
    )
    if not categoria:
        categoria = "Altro"

    if tipo == "Entrata":
        tipologia = (
            input("Tipologia entrata: ")
            .strip()
            .capitalize()
        )
        if not tipologia:
            tipologia = "Altro"
    else:
        tipologia = "Spesa"

    try:
        importo = float(input("Importo (€): ").replace(",", "."))
        if importo <= 0:
            print("L'importo deve essere maggiore di zero.")
            return
    except ValueError:
        print("Importo non valido.")
        return

    if tipo == "Spesa":
        importo = -abs(importo)

    with open(FILE_DATI, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([data_str, tipo, categoria, importo, tipologia])

    print("Movimento salvato con successo!")


def mostra_grafici():
    patrimonio_cat = {}
    flusso_mensile = {}

    with open(FILE_DATI, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        righe = list(reader)

    if not righe:
        print("Inserisci prima almeno un movimento.")
        return

    for riga in righe:
        cat = riga["Categoria"]
        imp = float(riga["Importo"])
        mese = riga["Data"][:7]  # Estrae AAAA-MM

        patrimonio_cat[cat] = patrimonio_cat.get(cat, 0.0) + imp
        flusso_mensile[mese] = flusso_mensile.get(mese, 0.0) + imp

    # Filtra solo categorie con saldo positivo
    cat_attive = {k: v for k, v in patrimonio_cat.items() if v > 0}

    # Calcola stato patrimoniale cumulativo mese per mese
    mesi_ordinati = sorted(flusso_mensile.keys())
    valori_cumulativi = []
    totale_progressivo = 0.0
    for m in mesi_ordinati:
        totale_progressivo += flusso_mensile[m]
        valori_cumulativi.append(totale_progressivo)

    # Creazione finestra grafica nativa
    root = tk.Tk()
    root.title("Analisi Portafoglio Economico")
    canvas = tk.Canvas(root, width=1120, height=520, bg="white")
    canvas.pack()

    # --- 1. GRAFICO A TORTA + LEGENDA ---
    canvas.create_text(
        260,
        35,
        text="Suddivisione Patrimonio",
        font=("Segoe UI", 13, "bold"),
        fill="#222222",
    )

    totale_attivo = sum(cat_attive.values())
    if totale_attivo > 0:
        angolo_inizio = 0.0
        for i, (cat, val) in enumerate(cat_attive.items()):
            colore = COLORI[i % len(COLORI)]
            percentuale = (val / totale_attivo) * 100
            estensione = (val / totale_attivo) * 360.0
            if estensione >= 360.0:
                estensione = 359.9  # Evita bug grafico di tkinter al 100%

            canvas.create_arc(
                50,
                90,
                330,
                370,
                start=angolo_inizio,
                extent=estensione,
                fill=colore,
                outline="white",
                width=2,
            )
            angolo_inizio += estensione

            # Voce nella legenda accanto alla torta
            y_leg = 100 + (i * 30)
            canvas.create_rectangle(
                355, y_leg, 375, y_leg + 18, fill=colore, outline=""
            )
            canvas.create_text(
                385,
                y_leg + 9,
                anchor="w",
                text=f"{cat}: {val:,.2f} € ({percentuale:.1f}%)",
                font=("Segoe UI", 10),
                fill="#333333",
            )

        canvas.create_text(
            190,
            410,
            text=f"Totale Attivo: {totale_attivo:,.2f} €",
            font=("Segoe UI", 11, "bold"),
            fill="#1B4F72",
        )
    else:
        canvas.create_text(
            260,
            230,
            text="Nessuna categoria con saldo positivo",
            font=("Segoe UI", 11),
            fill="#666666",
        )

    # Linea separatrice centrale
    canvas.create_line(580, 30, 580, 490, fill="#E0E0E0", width=2)

    # --- 2. GRAFICO ANDAMENTO MENSILE ---
    canvas.create_text(
        850,
        35,
        text="Andamento Mensile Stato Patrimoniale",
        font=("Segoe UI", 13, "bold"),
        fill="#222222",
    )

    x0, y0 = 650, 420  # Origine assi
    x1, y1 = 1070, 90  # Limite superiore destro
    canvas.create_line(x0, y0, x1, y0, width=2, fill="#444444")  # Asse X
    canvas.create_line(x0, y0, x0, y1, width=2, fill="#444444")  # Asse Y

    min_val = min(0.0, min(valori_cumulativi))
    max_val = max(valori_cumulativi)
    if max_val == min_val:
        max_val += 100.0

    n_punti = len(mesi_ordinati)
    passo_x = (
        (x1 - x0 - 40) / max(1, n_punti - 1)
        if n_punti > 1
        else (x1 - x0) / 2
    )

    punti_coord = []
    for i, val in enumerate(valori_cumulativi):
        px = x0 + 20 + (i * passo_x) if n_punti > 1 else x0 + (x1 - x0) / 2
        rapporto = (val - min_val) / (max_val - min_val)
        py = y0 - (rapporto * (y0 - y1 - 30))
        punti_coord.append((px, py, mesi_ordinati[i], val))

    # Disegna linee di collegamento
    for i in range(len(punti_coord) - 1):
        canvas.create_line(
            punti_coord[i][0],
            punti_coord[i][1],
            punti_coord[i + 1][0],
            punti_coord[i + 1][1],
            fill="#2E86C1",
            width=3,
        )

    # Disegna punti ed etichette
    for px, py, mese_lbl, val in punti_coord:
        canvas.create_oval(
            px - 5,
            py - 5,
            px + 5,
            py + 5,
            fill="#1B4F72",
            outline="white",
            width=1.5,
        )
        canvas.create_text(
            px,
            py - 15,
            text=f"{val:,.0f}€",
            font=("Segoe UI", 9, "bold"),
            fill="#1B4F72",
        )
        canvas.create_text(
            px, y0 + 18, text=mese_lbl, font=("Segoe UI", 9), fill="#333333"
        )

    root.mainloop()


def avvia():
    inizializza_file()
    while True:
        print("\n=== GESTIONE PORTAFOGLIO ECONOMICO ===")
        print("1. Aggiungi Entrata")
        print("2. Aggiungi Spesa")
        print("3. Vedi Grafici")
        print("4. Esci")

        scelta = input("Scegli: ").strip()
        if scelta == "1":
            aggiungi_movimento("Entrata")
        elif scelta == "2":
            aggiungi_movimento("Spesa")
        elif scelta == "3":
            mostra_grafici()
        elif scelta == "4":
            break
        else:
            print("Scelta non valida.")


if __name__ == "__main__":
    avvia()