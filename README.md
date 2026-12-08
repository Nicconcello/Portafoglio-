# Gestione Portafoglio Economico (Python Portfolio Tracker)

Applicazione desktop leggera sviluppata in Python per il monitoraggio delle finanze personali, l'analisi dell'allocazione del patrimonio per categorie e la visualizzazione dell'andamento mensile dello stato patrimoniale.

Nato per risolvere un'esigenza reale di tracciamento finanziario, il progetto è progettato con un'architettura **zero-dipendenze**: sfrutta esclusivamente la libreria standard di Python (`csv`, `datetime`, `tkinter`) per garantire portabilità immediata, avvio istantaneo e piena compatibilità con i criteri di sicurezza di Windows 11.

## Anteprima

![Anteprima Grafici Portafoglio](Grafico_portafoglio.png)

## Scelte Tecniche e Architettura

* **Zero Dipendenze Esterne:** In una prima fase il progetto utilizzava `pandas` e `matplotlib`, ma l'esecuzione in ambienti Windows con *Controllo intelligente delle app* attivo comportava il blocco delle DLL non firmate (`pyd`). Il codice è stato quindi rifattorizzato utilizzando esclusivamente moduli ufficiali integrati in Python (`csv` per la persistenza e `tkinter.Canvas` per il rendering vettoriale dei grafici).
* **Rendering Grafico Custom:** Il grafico a torta con legenda dinamica e il grafico cartesiano dell'andamento cumulativo mensile sono calcolati e disegnati nativamente su `Canvas`, gestendo in autonomia il ridimensionamento degli assi e le proporzioni angolari.
* **Separazione tra Conto e Fonte:** Il modello dati distingue la *Categoria patrimoniale* (dove risiede la liquidità, es. Conto, Azioni, Contanti) dalla *Tipologia di entrata* (l'origine del flusso, es. Stipendio, Bonus), permettendo di analizzare l'asset allocation senza perdere lo storico delle fonti di reddito.

## Funzionalità principali

* **Registrazione Entrate e Uscite:** Interfaccia CLI guidata con validazione degli input, gestione automatica della data odierna e normalizzazione dei testi.
* **Persistenza su CSV:** Salvataggio incrementale su file locale (`portafoglio.csv`), facilmente apribile anche con Excel o Google Sheets.
* **Asset Allocation (Grafico a Torta):** Calcola il saldo netto per ogni categoria attiva e mostra ripartizione percentuale e valore in euro nella legenda affiancata.
* **Andamento Patrimoniale (Grafico a Linee):** Aggrega i flussi mensili e applica una somma cumulativa per evidenziare la crescita o la contrazione del patrimonio nel tempo.
* **Integrazione Desktop Windows:** Include uno script batch (`.bat`) configurabile con icona personalizzata per l'avvio rapido con doppio clic.


## Modello Dati (`portafoglio.csv`)

Al primo avvio il programma genera automaticamente il database locale con la seguente struttura:

| Colonna | Tipo | Descrizione | Esempio |
| :--- | :--- | :--- | :--- |
| `Data` | `YYYY-MM-DD` | Data dell'operazione | `2026-12-08` |
| `Tipo` | `String` | Direzione del flusso (`Entrata` / `Spesa`) | `Entrata` |
| `Categoria` | `String` | Comparto patrimoniale di riferimento | `Azioni` |
| `Importo` | `Float` | Valore in euro (salvato negativo per le spese) | `500.0` |
| `Tipologia_Entrata` | `String` | Fonte del reddito oppure `Spesa` | `Bonus` |
