# Profilo classico

L'avventura investigativa a scene: una domanda drammatica, un orologio che avanza da sé, scene autosufficienti, indizi che portano alle rivelazioni e un tracker per spuntarli. È la forma giusta per i sistemi con misteri pubblicati (Kulthos, Il Richiamo di Cthulhu) e per ogni sessione con un'apertura e un climax.

Per calibrare forma e densità, la prima volta leggi anche [esempio-classico.md](esempio-classico.md): è un'avventura vera ristrutturata nel modello.

## Costruisci lo scheletro

0. **La vicenda in breve.** Il canovaccio in cinque blocchi (vedi «Principi»): scrivilo quando lo scheletro è stabile, perché riassume tutto il resto.
1. **Domanda drammatica.** Una domanda aperta sulle scelte dei PG, senza la risposta dentro.
2. **Rivelazioni.** Le 3-5 conclusioni che i PG devono poter raggiungere (R1, R2…). Per ognuna, **almeno tre indizi** (I1, I2…), in almeno due scene diverse. È la regola dei tre indizi: uno si perde, uno si fraintende, il terzo regge.
3. **Orologio.** 4-6 passi di ciò che l'antagonista fa se nessuno interviene, ognuno con il suo segnale percepibile. L'ultimo passo è il climax che arriva da sé. Sostituisce il vecchio «se i giocatori ignorano l'esca».
4. **Inizio forte.** Un evento già in corso che chiede una reazione. Solo ciò che i PG vedono e sentono; poi fermati.
5. **Situazioni.** 4-6 scene per 3-4 ore, senza ordine obbligato salvo apertura e climax. Ognuna con cosa c'è in gioco, cosa succede da sé, reazioni del mondo. Segna come **(facoltativa)** la scena da tagliare per prima se manca il tempo.
6. **PNG.** Vuole, teme, segno distintivo, e **una frase che direbbe**. Per i PNG del master puoi scrivere piani e reazioni. Aggiungi 5-6 nomi di riserva adatti all'ambientazione.
7. **Climax flessibile.** Il piano dell'antagonista, le forze in campo, le regole della situazione, i punti fissi, cosa resta da decidere. Niente percorsi predefiniti.

## Principi

- **In testa, la vicenda in breve.** Il documento si apre sempre con «La vicenda in breve»: il canovaccio per il master, da leggere prima della sessione, perché il colpo d'occhio presuppone che il master conosca già la storia. Cinque blocchi brevi in prosa: il passato (cosa è successo prima e chi l'ha causato), la situazione di stasera (cosa vuole l'antagonista e cosa farà), come si gioca (la forma della serata, luogo per luogo, senza le scelte dei PG), come può finire (gli esiti possibili e cosa li provoca), cosa tiene insieme la serata (i legami dei PG con la storia e la domanda di fondo). Fra 300 e 600 parole. Se i PG hanno un incarico o un motivo per essere lì che va spiegato, segue una sezione «Antefatto» (chi li manda, perché loro, cosa sanno, il viaggio).
- **Prima pagina per orientarsi.** Dopo la vicenda in breve, tutto ciò che sta fra «A colpo d'occhio» e «Inizio forte» entra in una schermata: colpo d'occhio, cose da non perdere, orologio, verità del mondo. Massimo 700 parole.
- **Due livelli di promemoria.** «Da non perdere stasera» (al massimo 5 righe) contiene solo ciò che attraversa tutta la sessione. Ogni scena apre con il suo «Da non perdere qui»: indizi da seminare, momenti meccanici (prove, tiri speciali, risorse), segreti dei PG che la scena tocca. Una cosa sta in un livello solo.
- **Scene autosufficienti.** Dentro la scena c'è tutto ciò che serve per giocarla: chi è presente con la sua frase, le prove, e gli **indizi scritti per esteso** (`- **I4.** Il quaderno di Salvi: … (R1, R2)`), mai solo il loro numero. La tabella «Indizi» in fondo resta come tracker. Le schede complete stanno in «Schede»; la scena dice solo «→ Schede: Donato».
- **Un testo da leggere per ogni scena.** Ogni scena, compreso il climax, apre con un riquadro `> [!leggi]` di 45-80 parole. L'«Inizio forte» può essere più lungo: è l'unico momento in cui il tavolo ascolta e basta.
- **Reazioni in tabella.** «Se i PG… | Allora…»: la prima colonna è una scelta possibile, mai una previsione.
- **Immagini e musica in appendice.** `visual:` e `mood:` stanno solo in «Appendice: immagini e musica», sotto lo stesso titolo della scena (`### S3. Nome`).

## Controlli propri di questo profilo

- **Indizi.** Ogni rivelazione ha almeno tre indizi; ogni indizio compare in almeno una scena.
- **Deragliamenti.** Le risposte alle scelte non previste vanno nella riga «Se deragliano» della scena giusta, e l'elenco in «Prima della sessione».
- **Riflettori.** Ogni PG ha almeno una scena che parla a lui, senza dire cosa ne farà.

## Modello del documento

Segui quest'ordine di sezioni. I titoli di livello 2 (`##`) sono fissi: lo script di controllo li cerca per nome. «La vicenda in breve» apre sempre il documento; «Antefatto» è facoltativa. I commenti fra `<!-- -->` spiegano la regola e non vanno nel documento.

Identificativi:

- **S1, S2…** per le scene, nel titolo `### S1. Nome`;
- **R1, R2…** per le rivelazioni;
- **I1, I2…** per gli indizi.

Il master li trova con una ricerca (Ctrl+F) in Joplin, in un editor o su carta. Non servono collegamenti.

**Righe vuote.** Ogni campo in grassetto è un paragrafo a sé: una riga vuota prima e dopo. Senza riga vuota, Joplin e ogni visualizzatore Markdown attaccano il campo alla riga precedente. Il modello qui sotto le mostra tutte; non toglierle.

```markdown
---
titolo: …
sottotitolo: …
sistema: …
formato: one-shot
durata: 4 ore
giocatori: …
ambientazione: luogo, data, arco di tempo della sessione
tempi: S1 30' · S2-S4 2 ore · S5 1 ora · margine 30'
linguetta: …
autore: …
---

<!-- «sistema» è sempre compilato; «formato» è one-shot o episodio; «linguetta» è una parola breve per il bordo della pagina.
     Un campo che non serve si toglie. Un valore che contiene «: » va fra virgolette dritte.
     Solo per un episodio di campagna, aggiungi: campagna: Nome · arco: A2. Nome · fronti: [F1 a F1.2] · fili: [T3, T5],
     un campo per riga. -->

## La vicenda in breve

<!-- Sempre presente, sempre in testa. È il canovaccio per il master, da leggere prima di giocare:
     chi apre il documento deve capire la storia intera senza leggere le scene.
     Prosa, non elenchi; 300-600 parole; cinque blocchi con l'etichetta in grassetto.
     Adatta le etichette al tempo dell'avventura («Stanotte» o «La giornata», «la serata» o «la giornata»).
     Può dire cosa fanno i PNG e l'antagonista; per i PG descrive la situazione e le
     possibilità, mai le loro scelte. -->

**Il passato.** [Cosa è successo prima della sessione, chi l'ha causato, quali oggetti, luoghi e segreti sono in gioco, e in che modo i PG ne sono già toccati.]

**Stanotte.** [La situazione all'inizio della sessione: cosa vuole l'antagonista, cosa farà se nessuno interviene, quali forze ha in campo, perché proprio ora.]

**Come si gioca la serata.** [La forma della sessione, luogo per luogo, nell'ordine probabile: dove si comincia, cosa si scopre dove, dove sta il climax.]

**Come può finire.** [Gli esiti possibili e cosa li provoca, compreso ciò che accade se i PG non intervengono.]

**Cosa tiene insieme la serata.** [Il legame di ogni PG con la storia (segreti, legami, colpe) e la domanda di fondo.]

## Antefatto

<!-- Facoltativa. Solo se i PG hanno un incarico o un motivo per essere lì che va spiegato
     al master: chi li manda, perché proprio loro, cosa sanno partendo, il viaggio.
     Elenco puntato, al massimo 5 voci. Il testo da leggere ai giocatori sull'incarico
     va in «Inizio forte», prima dell'evento in corso. -->

- **Chi li manda.** …
- **Perché loro.** …
- **Cosa sanno.** …

## A colpo d'occhio

| Dove | Quando | Antagonista | PNG chiave | In gioco stasera |
| ---- | ------ | ----------- | ---------- | ---------------- |
| …    | …      | …           | …          | …                |

**Domanda drammatica:** [una domanda aperta sulle scelte dei PG]

**In una frase:** [la situazione, per il master]

**Rivelazioni**

- **R1.** [conclusione che i PG possono raggiungere] (I1, I2, I3)
- **R2.** …

## Da non perdere stasera

<!-- Al massimo 5 righe. Solo ciò che attraversa tutta la sessione:
     il ritmo dell'orologio, una minaccia che segue i PG, un seme per il futuro,
     il principio di una risorsa del sistema. Ciò che riguarda una scena sola va nella scena. -->

- [ ] …

## Orologio

<!-- 4-6 passi. Ognuno: quando o cosa lo fa scattare, cosa cambia, il segnale che i PG percepiscono.
     L'ultimo passo è ciò che accade se nessuno interviene. -->

- [ ] **1. [Nome] ([quando]).** Cosa cambia. _Segnale:_ cosa si percepisce.
- [ ] **2. …**
- [ ] **Se nessuno interviene.** Cosa accade, e quale occasione resta ai PG.

## Verità del mondo

<!-- Solo per il master. Al massimo 8 voci di una o due righe: ciò che è vero,
     da consultare quando i giocatori chiedono. Niente storia che non cambia le scelte al tavolo. -->

- **[Cosa].** …

## Inizio forte

> [!leggi]
> [Testo da leggere o parafrasare. Solo ciò che i PG vedono, sentono, odorano.
> Nessuna rivelazione, nessuna emozione attribuita ai PG. Finisce su qualcosa che chiede una reazione.]

**Sotto la superficie:** [cosa sa il master di ciò che i PG stanno percependo]

**Cosa possono percepire subito:** …

## Mappa delle scene

<!-- Una riga per scena, compreso il climax. Indica l'ordine solo dove è obbligato. -->

| #   | Scena | Luogo | In gioco | PNG | Indizi |
| --- | ----- | ----- | -------- | --- | ------ |
| S1  | …     | …     | …        | …   | I1, I4 |

Ordine: S1 apre, S5 chiude; S2, S3 e S4 in qualunque ordine. S4 è facoltativa.

## Scene

### S1. [Nome evocativo]

**Luogo e momento:** …

**In gioco:** …

**Da non perdere qui**

- [ ] [indizio da seminare, momento meccanico, segreto di un PG che la scena tocca]

> [!leggi]
> [Testo da leggere quando la scena comincia: 45-80 parole, solo ciò che si percepisce,
> nessuna rivelazione, nessuna emozione dei PG. Finisce su qualcosa che chiede una reazione.]

**Cosa succede da sé**

- …

**Chi c'è**

- **[PNG]**, vuole …; dice: «…» → Schede: [Nome]

**Indizi qui**

<!-- Ogni indizio scritto per esteso, con le rivelazioni a cui porta. Mai solo il numero. -->

- **I1.** [cosa si trova o si sente, e come] (R1)
- **I4.** … (R1, R2)

> [!documento] Titolo
> [Solo se la scena ha un documento da consegnare: il suo testo.]

**Prove e regole:** [termini e difficoltà del sistema, o «[da manuale]»]

| Se i PG…           | Allora…       |
| ------------------ | ------------- |
| [scelta possibile] | [conseguenza] |

**Se deragliano:** [la pressione che resta e li raggiunge comunque]

### S5. [Climax]

<!-- Il climax ha gli stessi campi di ogni scena, compreso il testo da leggere, più questi due. -->

**Regole della situazione**

- **[Condizione].** Cosa accade.

**Cosa decide la notte:** …

## Indizi

<!-- Il tracker: tutti gli indizi, raggruppati per rivelazione, con una casella da spuntare.
     Almeno tre indizi per rivelazione, in almeno due scene diverse.
     Il testo deve coincidere con quello scritto nelle scene. -->

| ID  | Indizio | Rivelazione | Dove | ✓   |
| --- | ------- | ----------- | ---- | --- |
| I1  | …       | R1          | S1   |     |

## PNG

| PNG | Ruolo | Vuole | Teme | Segno distintivo | Frase | Dove |
| --- | ----- | ----- | ---- | ---------------- | ----- | ---- |
| …   | …     | …     | …    | …                | «…»   | S2   |

**Nomi di riserva:** …

## Schede

<!-- Statistiche delle minacce, pregenerati, schede complete dei PNG importanti.
     Una sottosezione per voce, nell'ordine in cui entrano in gioco, con i campi in elenco.
     Se le schede sono già in GDR Archive o in un manuale, qui basta il riassunto
     che serve al tavolo e il riferimento. -->

### [Nome]

- **Tipo:** …
- **Volontà:** …
- **Condotta:** …
- **Talenti:** …

## Prima della sessione

<!-- Ciò che serve prima di sedersi, non durante: materiali da stampare o preparare,
     deragliamenti previsti con la loro risposta, varianti della casa, limiti del tavolo. -->

**Da preparare:** …

**Deragliamenti previsti**

- **[Scelta non prevista].** [Conseguenza, non muro.] (vedi S3)

## Appendice: immagini e musica

<!-- Non serve al tavolo. Le chiavi restano in inglese per midjourney-prompts e per le skill di Suno.
     Stessi titoli delle scene. -->

### S1. [Nome]

visual: [English: concrete subjects, light, era, palette; no PC actions]

mood: [English: emotional register, energy, instrumentation]
```
