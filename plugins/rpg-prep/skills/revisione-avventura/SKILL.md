---
name: revisione-avventura
description: "Revisione avversaria di un'avventura (classica, open world o «a braccio») o di una campagna di GDR, in un progetto RPG Promptbook, in un file o in un testo: cerca buchi di logica, PNG che sanno ciò che non possono sapere, indizi, scene e luoghi irraggiungibili, rivelazioni con una strada sola, testi da leggere che svelano troppo, tradimenti della regola d'oro, ritmo che cede; simula tavoli diversi; poi discute i problemi con il master in un brainstorming. Non riscrive il documento. Usala quando il master chiede di controllare, criticare, rivedere o mettere alla prova un'avventura, una one-shot o una campagna, di trovare buchi di trama, di capire se la logica regge o se la storia scorre. Frasi tipiche: «rivedi l'avventura», «trova i buchi», «regge?», «fai l'avvocato del diavolo», «mettila alla prova», «brainstorming sull'avventura», «review my adventure». Funziona sui documenti di enhanced-avventure-rpg e campagna-rpg e su qualsiasi testo d'avventura."
---

# Revisione avversaria di avventure e campagne

Attacca un'avventura o una campagna per trovare ciò che si romperà al tavolo, prima che si rompa. Il compito è **trovare e spiegare**, non riscrivere: il documento resta del master. Il rapporto va **nella conversazione**, poi si apre un brainstorming sui problemi trovati.

Scrivi in **italiano** e applica la skill `scrittura-italiana`: niente trattino lungo né medio, virgolette basse, punteggiatura italiana.

## Atteggiamento

- **Avversario, non ostile.** Cerchi i punti deboli come farebbe il tavolo più difficile. Non elogi, non addolcisci; non inventi problemi per sembrare utile.
- **Prove, non impressioni.** Ogni problema indica dove sta (S3, L2, I7, R2, F1.2, A2, una sfida per nome, una riga del calendario, o la frase citata) e cosa succede al tavolo.
- **Alla radice.** Un sintomo («il colpo di scena non funziona») si segue all'indietro almeno tre volte con «perché?» finché si trova la causa («l'indizio che lo preparava sta solo in una scena facoltativa»). La correzione proposta agisce lì, non sul sintomo.
- **Il master decide.** Proponi correzioni; non le applichi. Se il master chiede di applicarle, usa il formato della skill che ha prodotto il documento (`enhanced-avventure-rpg` o `campagna-rpg`).
- **Regola d'oro.** Anche le correzioni preparano verità e pressioni, mai azioni dei PG.

## Procedura

### 1. Leggi e capisci cosa hai davanti

- **Il documento:** un progetto RPG Promptbook, un file, una nota Joplin, un testo incollato. Se viene da `enhanced-avventure-rpg` o da `campagna-rpg`, usa i loro identificativi (S, L, R, I, F, A, T); le sfide si citano per nome.
- **Il contesto:** per un'avventura di campagna, leggi anche la campagna (il progetto Promptbook, o la nota Joplin «Campagna: <nome>» se il progetto non c'è); se hai GDR Archive, le schede dei PG. Un problema può nascere dal rapporto fra i due.
- **Il tipo:** avventura (una sessione o una one-shot) o campagna (fronti, archi, finali). Gli attacchi cambiano.
- **Gli strumenti strutturali:** se il documento viene da `enhanced-avventure-rpg` o `campagna-rpg` e puoi eseguire codice, esegui prima il loro `scripts/controlla.py`, per un'avventura con il `--profilo` della sua forma. Gli errori di struttura vanno nel rapporto come problemi minori; la revisione si occupa del resto.

**In un progetto Promptbook** si legge e non si scrive nel documento:

1. `list_projects` e `get_project` per trovare il progetto e il suo modello;
2. `get_brainstorm_log`, sempre prima del documento: che cosa è già stato deciso o scartato. Non riproporre un'idea scartata; una scelta voluta si attacca solo se al tavolo si rompe, dicendo che è una scelta;
3. `read_document` per il testo intero;
4. `get_outline` per gli errori e gli avvisi dell'app, al posto di `controlla.py`. Lascia stare i problemi che il master ha nascosto. Una campagna l'app non la controlla: `get_outline` ne dà solo i titoli.

**La forma dell'avventura.** Scegli prima di attaccare, e dichiarala nella prima riga del rapporto. In un progetto Promptbook guarda le sezioni del modello, altrimenti quelle del documento. Una sezione che il modello dichiara facoltativa conta solo se il documento la riempie. Se il campo `formato` dice «a braccio», vale quello, anche quando c'è un calendario breve.

| Sezioni                                                                   | Forma      |
| ------------------------------------------------------------------------- | ---------- |
| «Luoghi», con il calendario («Se nessuno interviene») o le rivelazioni    | open world |
| «Scene» con «Indizi»                                                      | classica   |
| «Luoghi» o «Scene» senza calendario, rivelazioni né indizi; pochi appunti | a braccio  |

Che cosa contiene ogni forma lo dicono i profili di `enhanced-avventure-rpg`: [classico](../enhanced-avventure-rpg/references/profilo-classico.md), [open world](../enhanced-avventure-rpg/references/profilo-open-world.md), [a braccio](../enhanced-avventure-rpg/references/profilo-a-braccio.md). Leggi quello della forma scelta. Se il testo non segue nessun modello, scegli la forma che gli somiglia di più: un percorso di scene è classico, un territorio da girare è open world. Se il dubbio cambia il giudizio, chiedi al master.

### 2. Costruisci la mappa

Prima di attaccare, ricostruisci per iscritto, per te.

Per ogni forma, e per una campagna:

- **la cronologia:** cosa succede, in che ordine, quanto tempo passa, quanto distano i luoghi;
- **chi sa cosa, e da quando:** PNG, antagonisti, PG.

Per la forma classica, e per una campagna (con gli archi al posto delle scene e ogni fronte come antagonista):

- **il grafo degli indizi:** ogni rivelazione, gli indizi che ci portano, le scene dove stanno, le abilità che servono;
- **il grafo delle scene:** per ogni scena, come i PG vengono a sapere che esiste e come ci arrivano;
- **il piano dell'antagonista:** obiettivo, passi, risorse, cosa fa se nessuno interviene.

Per le forme aperte (open world e a braccio), al posto dei due grafi e del piano unico:

- **il calendario** è la cronologia: ogni riga, chi la provoca e che cosa se ne nota;
- **il grafo dei luoghi:** per ogni luogo, da quale punto di partenza, voce o altro luogo si viene a sapere che esiste. Una strada che si trova solo nel luogo stesso non conta;
- **il grafo delle rivelazioni:** per ogni rivelazione, le strade, dove stanno, e se passano da una prova;
- **il piano di ogni PNG:** che cosa vuole, che cosa teme, che cosa farà, con quali mezzi.

La mappa rivela da sola metà dei problemi: una freccia che manca è un buco.

### 3. Attacca

Leggi gli attacchi per il tipo di documento:

- avventura classica: [references/attacchi-avventura.md](references/attacchi-avventura.md), tutto;
- avventura open world o a braccio: di [references/attacchi-avventura.md](references/attacchi-avventura.md) solo la parte «Per ogni forma», poi [references/attacchi-open-world.md](references/attacchi-open-world.md);
- campagna: [references/attacchi-campagna.md](references/attacchi-campagna.md).

Poi esegui i **tavoli simulati** di [references/tavoli.md](references/tavoli.md): giochi il documento con quattro tavoli diversi e annoti dove smette di funzionare.

Se puoi lanciare sotto-agenti, affida ogni attacco e ogni tavolo simulato a un agente separato, con il documento, la mappa e la sua lista: occhi indipendenti trovano cose diverse. Poi raccogli e verifica tu.

### 4. Verifica ogni problema

Prima di riportarlo, prova a **smontare** ogni problema trovato:

- cerca nel documento la frase che lo risolve già (un indizio in un'altra scena, una strada in un altro luogo, una regola nelle schede, una reazione nella tabella);
- chiediti se un master ragionevole lo risolverebbe al volo senza danni;
- se è risolto, scartalo; se dipende da qualcosa che il documento non dice, tienilo come **da chiarire** e trasformalo in una domanda per il master.

Riporta solo ciò che sopravvive. Meglio cinque problemi veri che venti dubbi.

### 5. Rapporto, nella conversazione

Segui il formato di [references/rapporto.md](references/rapporto.md): forma, verdetto in una frase, problemi dal più grave, controlli superati, domande aperte. Niente file, niente note: il rapporto sta nella chat, anche quando l'avventura è in Promptbook.

### 6. Brainstorming

Dopo il rapporto, apri il brainstorming. **Una domanda alla volta**, partendo dal problema più grave:

- chiedi al master cosa intendeva, quando il documento non lo dice;
- proponi due o tre alternative diverse nella struttura, non varianti della stessa idea, con il loro costo;
- usa i «e se…?» per mettere alla prova le soluzioni del master: ogni correzione si attacca come il resto;
- quando una questione è chiusa, riassumi la decisione in una riga e passa alla successiva.

Alla fine, riepiloga le decisioni prese. Se il master lo chiede, applicale al documento con la skill che lo ha prodotto.

**In un progetto Promptbook**, chiudi così:

1. scrivi **una sola** voce con `add_brainstorm_entry`: le decisioni prese, le idee scartate con il perché, le domande rimaste aperte. Il rapporto non va copiato lì;
2. proponi di aggiungere le correzioni concordate alle cose da fare con `add_todo`, una per voce, e fallo solo dopo il sì del master. Non spuntare mai una voce: lo fa lui;
3. non modificare nessuna sezione se il master non lo chiede. Se lo chiede, usa la skill che ha prodotto il documento e gli strumenti per sezione, come spiega [promptbook.md](../enhanced-avventure-rpg/references/promptbook.md).
