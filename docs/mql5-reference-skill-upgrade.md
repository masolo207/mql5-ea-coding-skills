# mql5.chm Referenz-Analyse → Skill-Upgrade

**Ziel:** Senior-/Experten-Niveau für `.mq5` EA-Coding.  
**Quelle neu:** MQL5 Reference CHM (~4134 HTML; local authoring copy, not redistributed; see `source-map.json`)  
**Quelle bisher:** Book-CHM `mql5book.chm` + bestehende 24 Skills.

## Was die Reference gegenüber dem Book liefert

| Bereich | Mehrwert für Senior-Skills |
|---|---|
| Trade Server Return Codes | Vollständige Retcode-Tabelle inkl. FIFO, LIMIT_POSITIONS-Unterschied Netting/Hedging, HEDGE_PROHIBITED |
| OrderSend-Doku | Explizit: `true` ≠ Ausführung, nur Annahme in die Trade-Pipeline |
| OnTradeTransaction | ENUM-Typen + `MqlTradeTransaction`-Felder + REQUEST→request/result |
| Trade Permission | Pflicht-Checkliste Terminal/Account/Programm |
| Program Running | Thread-Modell (EA eigen; Indicators pro Symbol shared) |
| Testing | Tick-Modi, Multicurrency, `tester_*` Properties, Limits |
| Standard Library | `CTrade`/`CPositionInfo`/… und `CExpert`-Module |
| Database* | Kanonische SQLite-API-Namen |
| Network | WebRequest-Overloads + Socket/TLS |
| ONNX | ML-Inference in EAs + Tester |

## Änderungen an der Skill-Sammlung

- **10 Skills vertieft** (Reference-Semantik, Checklisten, Retcodes/Threading/Tester)
- **7 Skills neu:** `trade-permission-guards`, `mql5-program-threading-model`, `ctrade-standard-library`, `cexpert-strategy-modules`, `optimization-frames-api`, `socket-tls-networking`, `onnx-ml-in-ea`
- **Gesamt: 31 Skills** unter `skills/`

## Bewusst nicht als eigene Skills (vorerst)

- MQL4-Migration (nur bei Bedarf)
- Trade Signals (MQL5.com Signals API) — Rand für die meisten Coding-EAs
- DirectX/OpenCL/Canvas-Tiefgang — nicht EA-Execution-Kern
- Python-Integration — außerhalb typischer `.mq5`-Agent-Arbeit

## Senior-Lernpfad

Siehe Reihenfolge in `skills/README.md` (Threading → Permissions → Send/Retcodes/Transactions → Entities → CTrade → Data → Tester → Architecture/Integrations).
