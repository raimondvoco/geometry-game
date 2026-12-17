# CI kontrollimine

CI töövoog kasutab Python 3.12-t, paigaldab `requirements.txt`-is loetletud sõltuvused, kontrollib süntaksit käsuga `python -m compileall -q .` ning käivitab rakenduse käsuga `python main.py`.

Allolevad veakatsed tehti eraldatud näidiskoodiga, et vigaseid muudatusi projekti mitte jätta. Süntaksit prooviti Pythoni kompileerimisel, käitusaega koodi käivitamisel ning loogikaviga vale pindala arvutava näitega. Praegune rakendus läbis CI-ga samad süntaksi- ja käivituskäsud kohalikus Python 3.10.12 keskkonnas; töövoog ise kasutab Python 3.12-t.

| Katse | Oodatav tulemus | Tegelik tulemus | Selgitus |
|-------|-----------------|-----------------|----------|
| Korrektne programm | CI läbib kõik sammud. | Läbis: `compileall` lõpetas veata ja `main.py` väljastas „Geometry Game is running!”. | Programm on süntaktiliselt korrektne ning käivitub veata. Kohalik kontroll kasutas Python 3.10.12; töövoog määrab Python 3.12. |
| Süntaksiviga | CI ebaõnnestub süntaksikontrollis. | Näidiskoodi kompileerimine andis `SyntaxError`; sama viga Python-failis paneks `compileall` sammu ebaõnnestuma. | `compileall` kontrollib, kas Python-failide süntaks on parsitav. |
| Käitusaegne viga | CI ebaõnnestub programmi käivitamisel. | Näidiskood tekitas `RuntimeError`; kui viga tekib `main.py` käivitamisel, annab see samm ebaõnnestumise. | CI käivitab rakenduse, kuid see katab vaid tegelikult käivitatud koodi. |
| Loogikaviga | CI tuvastab vale arvutustulemuse. | Näidisfunktsioon arvutas mõõtudega 2 ja 3 pindalaks 5, kuid programm lõpetas edukalt; CI loogikaviga ei tuvastaks. | CI ei kontrolli arvutuste või tulemuste õigsust; tal pole praegu automaatseid üksusteste. |

## Järeldused

1. **Milliseid vigu suudab meie CI tuvastada?** Süntaksivigu Python-failides ning käivitamisel tekkivaid vigu, mis panevad rakenduse ebaõnnestunult lõppema. Samuti ebaõnnestuvad sõltuvuste paigaldamise vead.
2. **Milliseid vigu meie CI veel ei tuvasta?** Loogikavigu, vale arvutustulemust, valesid piirjuhtude käsitlusi ega probleeme kooditeel, mida rakenduse käivitamine ei läbi. Praegune töövoog ei käivita teste ega võrdle programmi väljundit oodatud tulemusega.
3. **Miks on vaja üksusteste?** Üksustestid kontrollivad väikeste funktsioonide ja klasside käitumist konkreetsete sisendite ning eeldatavate väljunditega. Nii leiavad need loogikavead ja regressioonid, mida pelk süntaksikontroll ning programmi käivitamine ei märka.
