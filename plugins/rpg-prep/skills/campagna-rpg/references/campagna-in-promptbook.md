# La campagna in RPG Promptbook

Come si lavora in un progetto sta in [promptbook.md](../../enhanced-avventure-rpg/references/promptbook.md) di `enhanced-avventure-rpg`: leggilo prima di usare gli strumenti. Lì il «profilo» è quello di un'avventura; per una campagna, al suo posto vale [modello.md](modello.md). Qui c'è solo ciò che cambia.

## 1. Trova o crea il progetto

- `list_projects` con la categoria `campaign`. Se il progetto c'è, leggi `get_project`, `get_brainstorm_log` e `read_document` prima di proporre qualcosa.
- Se non c'è, `create_project` con la categoria `campaign` e l'idea del master come seme, con le sue parole. Il modello è quello predefinito del master per le campagne, a meno che ne indichi un altro: `list_templates` con il tipo `campaign` li elenca.
- Se della campagna esiste solo una nota Joplin, chiedi al master se portarla in Promptbook. Dopo il sì, il progetto è la copia che vale e la nota non si aggiorna più: due copie si contraddicono.

## 2. Il modello del progetto decide le sezioni

Leggi il modello con `get_template` e confrontalo con [modello.md](modello.md) prima di scrivere. Per una sezione che hanno tutti e due, il contenuto è quello di `modello.md` e il nome è quello del modello del progetto. Promptbook aiuta, non comanda: **non forzare il modello e non tagliare il contenuto**. Le differenze si riferiscono al master, in un solo messaggio, con il testo già pronto per ciò che non ha un posto; decide lui.

Con il modello «Campagna» incluso in Promptbook le differenze sono queste. Controllale sul modello che hai letto: può essere cambiato, e il master può usarne uno suo.

| In `modello.md`                        | Nel progetto                                                                                |
| -------------------------------------- | ------------------------------------------------------------------------------------------- |
| `# Campagna: [Nome]`, **Sistema**      | titolo e campo `sistema` dell'intestazione, con `update_project`                            |
| **Tono**, **Sessioni**                 | nessun campo nell'intestazione: «Prima della campagna», in **Tono** e **Aspettative**       |
| **Tavolo**                             | nessun campo nell'intestazione: il **Giocatore** di ogni PG                                 |
| **Arco corrente**                      | nessun campo nell'intestazione: è l'arco con **Stato:** in corso                            |
| «A colpo d'occhio»: premessa, domanda  | «Premessa»                                                                                  |
| «A colpo d'occhio»: temi               | «Temi e motivi»                                                                             |
| «A colpo d'occhio»: tabella dei fronti | **manca**: riferiscilo; i dati sono già in «Fronti»                                         |
| «Controllo»                            | **manca**: fai il controllo e riferiscine l'esito al master                                 |
| non c'è                                | «PNG ricorrenti»: chi torna in più archi. Chiedi se il master la usa; se resta vuota, dillo |

Tutte le altre sezioni hanno lo stesso nome. «Arco corrente» conta: `enhanced-avventure-rpg` lo ricava dallo stato degli archi, quindi **un solo arco** è «in corso».

## 3. Controlla prima di scrivere

L'app non controlla le campagne: `get_outline` ne elenca solo i titoli. Se puoi eseguire codice, lo script della skill serve ancora:

- **Campagna nuova:** componi tutta la campagna in un file temporaneo, nella forma di `modello.md`, e passala a `controlla.py`. Quando non ci sono errori, distribuisci il testo nelle sezioni del progetto.
- **Aggiornamento:** salva in un file temporaneo il testo di `read_document`, applica le modifiche e passa il file allo script. Le segnalazioni sulle parti che il modello del progetto non ha (le sezioni mancanti o fuori modello della tabella qui sopra, il titolo, **Sessioni** e **Arco corrente** nell'intestazione) sono attese: non correggerle. Tutte le altre contano.

## 4. Scrivi e aggiorna

- Una sezione alla volta, o più insieme con `replace_sections`, sempre con l'hash appena letto. I titoli `###` (F1, A1, i PG) stanno dentro la loro sezione e si possono aggiungere.
- Per avanzare un orologio o cambiare lo stato di un filo basta `edit_section` su quella riga.
- Mostra il riassunto dei cambiamenti e aspetta il sì del master prima di modificare una campagna esistente, come nella modalità B.

## 5. Chiudi

Una voce con `add_brainstorm_entry` (decisioni, idee scartate con il perché, domande aperte) e, per ciò che resta da fare, `add_todo`. Non spuntare mai una voce. Le avventure della campagna sono progetti a parte: `enhanced-avventure-rpg` li collega a questo.
