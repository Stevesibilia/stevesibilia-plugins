# Lavorare in RPG Promptbook

Promptbook è l'app dove vivono le avventure del master: documento, ispirazione, ricerche, log dei brainstorm, immagini e musica. Ci si lavora con gli strumenti del suo connettore MCP. Il server manda le istruzioni dettagliate insieme agli strumenti: **se dicono una cosa diversa da questo file, valgono le loro**.

## 1. Trova il progetto

`list_projects`, poi `get_project`. Se il progetto non c'è e il master lo vuole, `create_project`: come seme manda la sua idea con le sue parole, senza riassumerla, perché dopo non si cambia. Se l'avventura appartiene a una campagna, collega la campagna. Per la scelta del modello guarda `list_templates`.

## 2. Leggi prima di inventare

- `get_brainstorm_log`: che cosa è già stato deciso o scartato. È sempre la prima lettura.
- `get_inspiration`: il seme e le fonti.
- `list_research`, poi `get_research_note` per le note che servono.
- Per un episodio, anche il progetto della campagna: `get_brainstorm_log` e `read_document`.

## 3. Il modello del progetto decide i nomi

`get_project` dice quale modello usa il progetto e in quale versione; `get_template` lo legge. Da lì prendi le sezioni, i campi di scene e luoghi, i prefissi degli identificativi, i tipi di riquadro e il segno dei rimandi (`→ Schede:`, `→ Sfide:`). Il **profilo dice che cosa scrivere**, il **modello dice come si chiama**: se i due nomi non coincidono, vince il modello.

- Una sezione del modello che il profilo non prevede si compila lo stesso, se il master la usa; se resta vuota, diglielo.
- Una sezione che il profilo vuole e il modello non ha **si scrive comunque**: Promptbook la conserva e la segnala con un avviso. Il connettore però riempie solo i titoli `##` che esistono già nel documento. Elenca al master i titoli mancanti e il punto in cui vanno, chiedigli di aggiungerli nell'editor dell'app, poi riempili con `replace_section`.
- **Non cambiare mai un modello senza che il master lo chieda.** Se le sezioni mancanti sono molte, digli che un modello che le dichiara eviterebbe il problema.

## 4. Scrivi per sezioni

- L'intestazione (`sistema`, `durata`, `giocatori`…) si compila con `update_project`, non riscrivendo il documento.
- `read_document` sulla sezione, poi `replace_section` con l'hash appena letto. Se il master l'ha cambiata nel frattempo la chiamata viene rifiutata: rileggi e riparti dal suo testo.
- `edit_section` per una modifica piccola; `replace_sections` per più sezioni insieme.
- `add_scene` per una scena o un luogo nuovo: lo mette in fondo alla sezione che il modello usa per le scene, con il prossimo identificativo. Manda il titolo senza identificativo e il corpo senza titolo.
- Una **sfida** nuova si aggiunge riscrivendo la sezione «Sfide».
- Lascia i titoli come sono, con il loro segno di colonna (`{principale}` o `{laterale}`) quando c'è; lo stesso vale per le etichette dei campi.

Due limiti di Promptbook oggi:

- **Le sfide non hanno identificativo.** Il titolo è `### Nome` e il rimando è `→ Sfide: Nome`. Promptbook taglia un rimando al primo punto seguito da uno spazio: «S1. Nome» diventerebbe «S1».
- **La sezione che riassume l'avventura deve essere la prima.** «Voce d'apertura» sta quindi subito dopo «Dettagli dell'indagine».

## 5. Controlla

`get_outline` elenca errori e avvisi per sezione. In Promptbook sostituisce `controlla.py`. Correggi ciò che dipende dal tuo testo e riferisci il resto al master come informazione: i controlli non bloccano mai una modifica, e un avviso può essere una scelta. Lascia stare i problemi che il master ha nascosto.

## 6. Chiudi il lavoro

- `add_brainstorm_entry`: idee, decisioni, idee scartate con il perché, domande aperte.
- `add_todo` per ciò che resta da fare. Non spuntare mai una voce: lo fa il master.
- Non riscrivere mai un seme che ha già un testo.

## 7. Immagini e musica

I prompt stanno nella bacheca del progetto (`get_board`) e non sono compito di questa skill: se il master li vuole, passa alle skill di immagini e musica. Nel documento, `visual:` e `mood:` restano solo in appendice, se il modello la prevede.
