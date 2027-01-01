---
name: enhanced-avventure-rpg
description: "Prepara avventure, one-shot e sessioni di GDR come situazioni da giocare, mai copioni per i PG, in un documento costruito per essere consultato al tavolo. Scrive tre forme: classica (scene, orologio, tracker degli indizi), open world (luoghi, moventi dei PNG, calendario, rivelazioni, sfide) e «a braccio» (l'essenziale per improvvisare). Lavora in un progetto di RPG Promptbook o su un file. Usala quando il master vuole preparare una sessione, scrivere o ristrutturare un'avventura o una one-shot, progettare uno scenario, costruire scene, luoghi, sfide, indizi o PNG. Frasi tipiche: «prepara la sessione», «scrivi l'avventura», «nuova one-shot», «avventura open world», «one-shot a braccio», «indagine per Not the End», «mi serve qualcosa per sabato», «sistema questa avventura per il tavolo», «prep my session», «write a one-shot». Per qualsiasi sistema: Not the End, Kulthos, Symbaroum, Il Richiamo di Cthulhu, 7th Sea, Broken Compass, Vileborn, Coriolis, Outgunned, D&D e altri."
---

# Avventure GDR per il tavolo

Aiuta un master a trasformare un'idea, o un'avventura già scritta, in un documento da **consultare durante la sessione**. Il documento non si legge da cima a fondo: si scorre. Ogni scena, luogo o sfida basta a se stessa, si trova con una ricerca, e quello che serve solo prima o dopo la partita sta in fondo.

Il documento è in **italiano**. Le chiavi `visual:` e `mood:` restano in inglese perché altre skill (`atelier-prompts`, `suno-prompts`, `suno-prompt-creator`) le leggono. Applica sempre la skill `scrittura-italiana`: niente trattino lungo né medio, virgolette basse, punteggiatura italiana, anche nei titoli.

## La regola d'oro

In un GDR nessuno sa cosa faranno i giocatori. Il documento prepara **verità e pressioni**, mai **azioni dei personaggi giocanti**. Vale per ogni profilo e per ogni sistema.

Scrivi:

- cosa succede da sé (cosa fanno i PNG del master, cosa accade se nessuno interviene);
- cosa c'è da scoprire e dove;
- cosa sanno i personaggi giocanti, e cosa possono percepire;
- come reagisce il mondo a scelte possibili, in forma condizionale («se…, allora…»);
- le regole speciali della situazione (cosa succede se si usa un potere, quanto costa).

Non scrivere mai:

- che un PG fa, dice, decide, prova o capisce qualcosa («Aimery nota», «Nerissa capisce di poter comandare», «Lucien scappa»);
- un «momento da giocare» che descrive la scena desiderata;
- un elenco di «modi in cui va» che sono in realtà scelte dei giocatori;
- un'apertura in cui i PG hanno già agito: metti la situazione davanti a loro e fermati;
- nel testo da leggere, cosa un PG prova: descrivi ciò che si percepisce, non l'emozione.

Unica eccezione: i **punti fissi** di un flashback o di un canone stabilito (il padre muore, il PG perde il braccio). Dichiarali esplicitamente come fissi, e lascia al giocatore il _come_.

### Personaggi interpretati dai giocatori

Pregenerati e **cast di supporto** (i giocatori interpretano PNG del passato di un PG) sono personaggi giocanti a tutti gli effetti: mai scrivere cosa faranno o quando riveleranno un segreto. La scheda dipende dal sistema:

- **Di norma, e sempre per il cast di supporto:** vuole, teme, segno distintivo, in cosa è bravo e pessimo, legame, segreto, e una **domanda aperta** senza risposta prevista. Nelle scene il segreto compare solo come pressione che lo tocca («qui c'è chi sa del segreto di Elena»), mai come rivelazione prevista.
- **Pregenerati di Not the End:** solo se il master li chiede, e solo con la creazione del manuale (vedi [sistema-not-the-end.md](references/sistema-not-the-end.md)): niente legame, segreto o domanda aperta.

## Workflow

### 1. Raccogli il contesto prima di inventare

Leggi, in quest'ordine, ciò a cui hai accesso:

1. **RPG Promptbook**, se ci sono i suoi strumenti: il progetto dell'avventura (log dei brainstorm, seme e ispirazione, ricerche) e, per un episodio, quello della campagna, che scrive `campagna-rpg`. Leggi [references/promptbook.md](references/promptbook.md) prima di usarli.
2. **GDR Archive**: brief della campagna, personaggi (desideri, paure, segreti, legami), ultime sessioni, voci del codex.
3. **Joplin**, solo per un episodio la cui campagna non ha un progetto Promptbook: la nota **«Campagna: <nome>»** di `campagna-rpg`. Se ci sono tutti e due, vale il progetto.

Per un episodio di campagna prendi l'arco corrente (la sua funzione, la sua domanda, le sue rivelazioni), la posizione degli orologi dei fronti, i fili aperti e gli agganci dei PG. L'episodio serve la funzione dell'arco senza diventare un copione: i fronti avanzano da sé, i fili si offrono, non si impongono. In un progetto Promptbook l'arco corrente è quello con **Stato:** in corso.

Chiedi al master solo ciò che manca: sistema e genere, chi c'è al tavolo, vincoli pratici (one-shot o episodio, durata, scene che sogna). Se l'avventura tocca temi pesanti, chiedi una volta quali sono i limiti del tavolo. Se il master dà solo un'atmosfera, proponi tre premesse diverse nella struttura e lascia scegliere.

Se la premessa è un **caso reale** (un fatto accaduto, un luogo che esiste, un momento storico preciso), leggi [casi-reali.md](references/casi-reali.md) prima dello scheletro: la ricerca con le fonti viene prima dell'invenzione.

### 2. Scegli il profilo

La forma non dipende dal sistema: un'avventura di Kulthos può essere open world. Decidi così, fermandoti al primo caso che vale:

1. **Il master ha detto quale forma vuole.** Usa quella.
2. **C'è già un progetto Promptbook.** Il suo modello dice già la forma: «Luoghi» è open world, «Scene» con «Indizi» è classico. Se il modello è vuoto o non corrisponde alla richiesta, chiedi.
3. **Né l'uno né l'altro.** Parti dal predefinito, dillo al master in una riga e, se resta un dubbio, chiedi:

| Profilo      | Che cos'è                                                     | Predefinito per                                                                  | Leggi e segui                                                                                                                    |
| ------------ | ------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `a-braccio`  | l'open world ridotto all'essenziale, per chi improvvisa       | una preparazione leggera, «a braccio», con qualunque sistema                     | [profilo-a-braccio.md](references/profilo-a-braccio.md), e [profilo-open-world.md](references/profilo-open-world.md) per i campi |
| `open-world` | luoghi, moventi, calendario, rivelazioni a più strade, sfide  | Not the End                                                                      | [profilo-open-world.md](references/profilo-open-world.md) e [esempio-open-world.md](references/esempio-open-world.md)            |
| `classico`   | scene, orologio, rivelazioni con tre indizi ciascuna, tracker | le indagini nei sistemi con misteri pubblicati (Kulthos, Il Richiamo di Cthulhu) | [profilo-classico.md](references/profilo-classico.md) e [esempio-classico.md](references/esempio-classico.md)                    |

Per un caso che la tabella non copre, proponi la forma che serve meglio la premessa (un'indagine con un'apertura e un climax è classica, un territorio da girare è open world) e chiedi conferma.

Leggi solo i file del profilo scelto. Per **Not the End**, con qualunque profilo, leggi anche [sistema-not-the-end.md](references/sistema-not-the-end.md).

### 3. Costruisci lo scheletro

Segui i passi del profilo, mostra lo scheletro e itera dove il master spinge. Quando chiede di scrivere tutto, scrivi tutto.

Se il master porta un'avventura già scritta, ristrutturala nel profilo giusto senza cambiarne i contenuti, e segnala a parte le frasi che violano la regola d'oro. Se chiede solo i **testi da leggere** che mancano, aggiungi i riquadri, non cambiare nient'altro ed elenca i dettagli inventati (vedi [scrittura.md](references/scrittura.md)).

### 4. Scrivi il documento

Il profilo dà le sezioni e il loro contenuto. In un progetto Promptbook i **nomi** li dà il modello del progetto: come leggerlo, scrivere per sezioni e trattare le parti che il modello non ha sta in [promptbook.md](references/promptbook.md). Non modificare mai un modello senza che il master lo chieda.

**Prima di scrivere o riscrivere un testo, leggi [scrittura.md](references/scrittura.md)**, con qualunque profilo: testi da leggere, contesto, note sui PNG, approfondimenti delle sfide, voce d'apertura, tratti e nomi suggeriti.

Principi validi per ogni profilo:

- **Intestazione YAML**, non `# Titolo`: `titolo`, `sottotitolo`, `sistema`, `formato`, `durata`, `giocatori`, `ambientazione`, `tempi`, `linguetta`, `autore`. `sistema` è sempre compilato; gli altri campi vuoti si tolgono.
- **Quattro riquadri:** `> [!leggi]` per il testo da leggere, `> [!documento] Titolo` per un documento da consegnare, `> [!riquadro] Titolo` per un riquadro, `> [!riquadro|laterale] Titolo` per una nota a lato.
- **Un testo da leggere** per ogni scena, luogo e sfida: 45-80 parole, solo ciò che si percepisce. Nessun nome o fatto che i personaggi non conoscono, nessuna loro emozione o azione. «Voi» va bene solo per la percezione («davanti a voi», «sentite»). Finisce su qualcosa che chiede una reazione.
- **Elenchi e tabelle, non prosa**, in tutto ciò che si consulta giocando. La prosa sta solo dove il profilo la chiede.
- **Una riga vuota prima di ogni campo.** Ogni campo in grassetto (`**In gioco:** …`) è un paragrafo a sé: senza riga vuota si attacca al testo precedente.
- **Reazioni in tabella.** «Se i PG… | Allora…»: la prima colonna è una scelta possibile, mai una previsione.
- **Il vocabolario è quello del sistema.** In Not the End scrivi «eroi» e «narratore», mai «PG» e «master», e la tabella si apre con «Se gli eroi…».
- **Meccaniche dal manuale.** Non inventare statistiche o difficoltà per sistemi con regole pubblicate: se non le conosci, scrivi «[da manuale]». Le varianti della casa si dichiarano come tali.
- **Immagini e musica in appendice.** `visual:` e `mood:` stanno solo in «Appendice: immagini e musica», sotto lo stesso titolo della scena o del luogo.

### 5. Controlla prima di consegnare

1. **Regola d'oro.** Rileggi cercando ogni frase in cui il soggetto è un personaggio giocante e il verbo è un'azione, una decisione o un'emozione. Riscrivila come situazione, pressione o reazione condizionale.
2. **Deragliamenti.** Elenca le 3-5 scelte non previste più probabili per _questo_ tavolo, comprese le soluzioni laterali (usare un PNG, una regola, un patto). Per ognuna il documento offre una conseguenza, mai un muro: una reazione, un passo del calendario o dell'orologio, un PNG che si muove.
3. **I controlli del profilo**, in fondo al suo file.
4. **Il controllo automatico.** In Promptbook usa `get_outline`, non lo script. Per un file, se puoi eseguire codice:

   ```bash
   python3 <cartella della skill>/scripts/controlla.py avventura.md --profilo open-world
   ```

   Passa sempre il profilo che hai scritto (`classico`, `open-world` o `a-braccio`). Correggi ogni errore; valuta gli avvisi.

### 6. Consegna

- **In Promptbook**, se il progetto esiste o il master ne vuole uno. Riferisci errori e avvisi rimasti, chiudi con una voce nel log dei brainstorm e le cose da fare. Il PDF per il tavolo si fa nell'app, con il suo pulsante PDF.
- **In un file**, altrimenti: dove il master chiede, o `avventure/<campagna>/<titolo>.md`. Se il master usa ancora Joplin e lo chiede, crea la nota lì. Il PDF si fa solo in Promptbook: se il master lo vuole per un'avventura che sta in un file, digli che non c'è un'altra strada e proponi di creare un progetto Promptbook a partire dal file. Crealo solo dopo il suo sì, seguendo [promptbook.md](references/promptbook.md).

In tutti e due i casi **elenca al master i dettagli inventati** nei testi da leggere (un odore, un oggetto, un suono), luogo per luogo, così può accettarli o tagliarli uno per uno. In Promptbook l'elenco va anche nella voce del log dei brainstorm.

Alla fine, se c'è un'appendice, proponi di generare immagini o musica con `atelier-prompts` o con le skill di Suno.
