# MQL5 Skill-Set-Vorschlag (komplexe EA-Coding-Themen)

**Ziel:** 10–30 Cursor-Skills, die Agenten beim Schreiben von `.mq5` Expert Advisors in schwierigen Bereichen unterstützen — keine Basics (Typen, Schleifen, `if`).

**Quellen:**
- Book CHM: *MQL5 Programming for Traders* (local authoring copy; not redistributed)
- Book TOC extract: 581 HTML topics, Parts 1–7 (see `source-map.json`)
- Öffentliche Book-TOC: [mql5.com/en/book](https://www.mql5.com/en/book) (zur Absicherung der Part-Titel)

**Extraktionsstatus:** CHM erfolgreich mit `extract_chmLib` entpackt (ITSF/LZX). Alle 581 `.htm`-Dateien gelesen/abgeglichen; Kapitel-Titel und Kernaussagen stammen aus dem CHM-Inhalt, nicht nur aus Dateinamen.

---

## Book-Struktur (relevant für Skills)

| Part | Inhalt | HTML-Präfix | Für schwere EAs |
|------|--------|-------------|-----------------|
| 1–2 | Einstieg, Sprache | `1_*`, `2_*` | Nein (Basics) |
| 3 | OOP | `3_*` | Selektiv (EA-Architektur) |
| 4 | Common API | `4_*` | Selektiv (Errors, Files, Env) |
| 5 | Application programs | `5_*` | Ja (Runtime, Timeseries, Indicators, Timer, Charts/Objects, Events) |
| 6 | Trading automation | `6_*` | **Kern** (Symbols, Account, Experts, Tester, DOM) |
| 7 | Advanced tools | `7_*` | Ja, wo EA-relevant (WebRequest, DLL, Calendar, SQLite, Custom Symbols) |

---

## Vorgeschlagene Skills (24)

Pro Skill: **Name** (Folder-tauglich) · Zweck · Book-Quellen · Warum komplex genug.

### 1. `trade-ordersend-lifecycle`
Prüfen und Senden von Trade-Requests (`OrderCheck`, `OrderSend` / `OrderSendAsync`), inklusive `MqlTradeRequest` / `MqlTradeResult` / `MqlTradeCheckResult`.
- **Quellen:** `6_4_experts.htm`, `6_4_3_experts_request_types.htm`, `6_4_9_experts_mqltraderequest.htm`, `6_4_10_experts_mqltradecheckresult.htm`, `6_4_11_experts_ordercheck.htm`, `6_4_12_experts_mqltraderesult.htm`, `6_4_13_experts_ordersend_ordersendasync.htm`, `6_4_14_experts_market_buy_sell.htm`
- **Komplex:** Retcodes, asynchrone Serverantwort und unvollständige „Sync“-Semantik von `OrderSend` sind typische EA-Fehlerquellen.

### 2. `order-deal-position-model`
Korrektes Modell Order → Deal → Position und Mapping der Trade-Entity-APIs in EAs.
- **Quellen:** `6_4_2_experts_order_deal_position.htm`, `6_4_4_experts_order_type.htm`, `6_4_22_experts_order_list.htm`–`6_4_28_experts_positionget_funcs.htm`, `6_4_29_experts_deal_properties.htm`
- **Komplex:** Verwechslung von Ticket/Identifier und Lifecycle bricht SL/TP-, History- und State-Logik.

### 3. `execution-filling-partial-closes`
Fill-Modi (FOK/IOC/RETURN), Symbol-Filling-Flags, volle/partielle Closes und Volumen-Normalisierung.
- **Quellen:** `6_4_5_experts_execution_filling.htm`, `6_1_15_symbols_execution_filling.htm`, `6_4_17_experts_close.htm`, `6_4_18_experts_closeby.htm`, `6_1_12_symbols_point_tick.htm`
- **Komplex:** Broker-/Symbol-Constraints und Partial Closes erzeugen leicht ungültige oder „hängende“ Orders.

### 4. `hedging-vs-netting`
Unterschiede Hedging vs. Netting: Position-Identität, Close-By, gegenläufige Positionen, Account-Limits.
- **Quellen:** `6_3_5_account_netting_hedge.htm`, `6_3_account.htm`, `6_3_6_account_limits_and_restrictions.htm`, `6_4_18_experts_closeby.htm`, `6_4_26_experts_position_list.htm`–`6_4_28_experts_positionget_funcs.htm`
- **Komplex:** Dieselbe Strategie-Logik ist in beiden Account-Modi semantisch unterschiedlich.

### 5. `ontradetransaction-async`
`OnTradeTransaction` / `OnTrade`, Request-IDs, Sync-vs-Async-Trade-Flow und Trade-State-Monitoring.
- **Quellen:** `6_4_33_experts_transaction_type.htm`, `6_4_34_experts_ontradetransaction.htm`, `6_4_35_experts_sync_vs_async.htm`, `6_4_36_experts_ontrade.htm`, `6_4_37_experts_trade_state.htm`
- **Komplex:** Ohne Transaction-Handling entstehen Race Conditions bei Pending/Market und Async-Sends.

### 6. `pending-orders-modify-expire`
Pending setzen/ändern/löschen, Expiration-Typen, Order-Filter und Pending-Lifecycle.
- **Quellen:** `6_4_6_experts_pending_expiration.htm`, `6_4_19_experts_pending.htm`, `6_4_20_experts_modify_order.htm`, `6_4_21_experts_remove_order.htm`, `6_4_25_experts_order_filter.htm`, `6_1_17_symbols_expiration.htm`
- **Komplex:** Expiration, Freeze-Level und Modify-Regeln sind brokerabhängig und leicht falsch.

### 7. `position-sltp-trailing`
Position-Modify (SL/TP), Trailing-Stop-Muster, Margin-/Profit-Vorabkalkulation.
- **Quellen:** `6_4_15_experts_modify_position.htm`, `6_4_16_experts_trailing_stop.htm`, `6_4_7_experts_ordercalcmargin.htm`, `6_4_8_experts_ordercalcprofit.htm`, `6_3_7_account_margin.htm`
- **Komplex:** Stops-Level, Tick-Size und Requotes machen naive Trailing-Implementierungen fehleranfällig.

### 8. `history-deals-orders`
History-Snapshots (`HistorySelect*`), History-Orders/Deals lesen, Position aus History rekonstruieren.
- **Quellen:** `6_4_30_experts_history_select.htm`, `6_4_31_experts_historyorderget_funcs.htm`, `6_4_32_experts_historydealget_funcs.htm`, `6_4_29_experts_deal_properties.htm`
- **Komplex:** Falsche Zeitfenster/Filter und Deal-Typen brechen PnL-, Magic- und Recovery-Logik.

### 9. `multi-symbol-ea`
Multi-Symbol-EAs: fremde Symbole handeln, Sync der Marktdaten, zentrale Portfolio-Steuerung.
- **Quellen:** `6_4_38_experts_multisymbol.htm`, `6_1_2_symbols_select.htm`, `6_1_4_symbols_sync.htm`, `6_1_symbols.htm`, `5_3_1_timeseries_symbol_period.htm`
- **Komplex:** Symbol-Sync, Sessions und unterschiedliche Digits/Stops müssen pro Instrument korrekt sein.

### 10. `icustom-copybuffer-sync`
Indikator-Handles (`iCustom` / `IndicatorCreate`), `BarsCalculated`, `CopyBuffer`, Release und Parameter-Weitergabe.
- **Quellen:** `5_5_indicators_use.htm`, `5_5_1_indicators_descriptors.htm`, `5_5_2_indicators_icustom.htm`, `5_5_3_indicators_barscalculated.htm`, `5_5_4_indicators_copybuffer.htm`, `5_5_8_indicators_indicatorcreate.htm`, `5_5_13_indicators_indicatorrelease.htm`, `5_5_14_indicators_parameters.htm`
- **Komplex:** Zu frühes `CopyBuffer` ohne Wait/Calculated-Check ist ein Standard-Bug in EAs.

### 11. `multi-timeframe-indicators`
Hilfsindikatoren und Timeseries auf fremden Symbolen/Timeframes; New-Bar- und Sync-Muster.
- **Quellen:** `5_5_5_indicators_multitimeframe.htm`, `5_4_16_indicators_multisymbol.htm`, `5_4_17_indicators_newbars.htm`, `5_3_5_timeseries_ibarshift.htm`, `5_3_6_timeseries_copy_funcs_overview.htm`
- **Komplex:** HTF/LTF-Alignment und fehlende Bars erzeugen Lookahead- und Off-by-one-Fehler.

### 12. `timeseries-ticks-copy`
`CopyRates`/`CopyTicks`/`MqlRates`/`MqlTick`, Series-Indexing, technische Speicher-/Sync-Aspekte.
- **Quellen:** `5_3_timeseries.htm`, `5_3_2_timeseries_storage_tech.htm`, `5_3_6_timeseries_copy_funcs_overview.htm`–`5_3_11_timeseries_ticks_mqltick.htm`, `4_3_8_arrays_as_series.htm`
- **Komplex:** Indexrichtung, unvollständige History und Tick-Flags sind subtil und EA-kritisch.

### 13. `ea-events-timers-lifecycle`
EA-Event-Modell: `OnInit`/`OnDeinit`/`OnTick`/`OnTimer`, Millisecond-Timer, Programm-Limits.
- **Quellen:** `5_1_runtime.htm`, `5_1_3_runtime_events_overview.htm`, `5_1_4_runtime_lifecycle.htm`, `5_1_5_runtime_oninit_ondeinit.htm`, `5_6_timer.htm`, `5_6_1_timer_event_set.htm`–`5_6_3_timer_event_set_millisecond.htm`, `6_4_1_experts_ontick.htm`, `6_4_39_experts_limitations.htm`
- **Komplex:** Falsche Event-Wahl (Tick vs. Timer) und Lifecycle-Cleanup verursachen Flapping und Resource-Leaks.

### 14. `tester-constraints-optimization`
Tester-Tick-Modelle, Multicurrency-Tester, Funktions-Limits, `OnTester*` / Frames, Tester-Direktiven.
- **Quellen:** `6_5_tester.htm`, `6_5_1_tester_ticks.htm`, `6_5_4_tester_multicurrency_sync.htm`, `6_5_7_tester_ontester.htm`, `6_5_9_tester_ontester_init_pass_deinit.htm`–`6_5_11_tester_framenext.htm`, `6_5_12_tester_directives.htm`, `6_5_19_tester_limitations.htm`, `5_4_18_indicators_test.htm`
- **Komplex:** Live-fähiger Code scheitert oft still im Tester (Network/Calendar/GUI/Optimization-Limits).

### 15. `oop-ea-architecture`
OOP-Bausteine für wartbare EAs: Klassen, Interfaces, Composition, Module für Signal/Risk/Execution.
- **Quellen:** `3_2_classes_and_interfaces.htm`, `3_2_1_classes_abstraction.htm`–`3_2_5_classes_composition.htm`, `3_2_11_classes_inheritance.htm`, `3_2_14_classes_virtual_override.htm`, `3_2_18_classes_abstract_interfaces.htm`, `3_3_templates.htm` (bei generischen Containern)
- **Komplex:** Ohne Architektur vermischen sich Trade-, State- und Indicator-Logik; Refactors werden riskant.

### 16. `trade-error-handling-requotes`
Runtime-Errors (`GetLastError`), Trade-Retcodes, Requotes/Rejects, Retry- und Fail-Safe-Muster.
- **Quellen:** `4_9_15_env_last_error.htm`, `4_9_16_env_user_error.htm`, `6_4_10_experts_mqltradecheckresult.htm`, `6_4_12_experts_mqltraderesult.htm`, `6_4_13_experts_ordersend_ordersendasync.htm`, `6_1_14_symbols_trade_mode.htm`, `4_9_6_env_connectivity.htm`
- **Komplex:** Retcode-Semantik und Context (Trade-Mode/Connectivity) entscheiden über Retry vs. Abort.

### 17. `symbol-sessions-margin-tradeperm`
Symbol-Trade-Permissions, Sessions, Spreads/Stops, Margin-Rates — Preconditions vor jedem Send.
- **Quellen:** `6_1_6_symbols_sessions.htm`, `6_1_7_symbols_margin_rates.htm`, `6_1_14_symbols_trade_mode.htm`, `6_1_15_symbols_execution_filling.htm`, `6_1_16_symbols_margin.htm`, `6_1_18_symbols_spreads_levels.htm`, `6_3_7_account_margin.htm`
- **Komplex:** Session-/Permission-Checks verhindern „unerklärliche“ Rejects in Live und Tester.

### 18. `chart-objects-ea-ui`
Programmatische Chart-Objects für Markup, Status-UI und interaktive EA-Steuerung.
- **Quellen:** `5_8_objects.htm`, `5_8_4_objects_create.htm`–`5_8_7_objects_properties_get_set.htm`, `5_8_10_objects_corner_x_y.htm`, `5_8_29_objects_move.htm`, `5_7_charts.htm` (Chart-ID/Redraw), `5_9_6_events_objects.htm`
- **Komplex:** Object-Namen, Chart-IDs, Anchor/Timeframes und Event-Kopplung sind fehleranfällig.

### 19. `chart-events-custom-ipc`
`OnChartEvent`, Custom Events und Inter-Program-Kommunikation auf dem Chart.
- **Quellen:** `5_9_events.htm`, `5_9_1_events_onchartevent.htm`–`5_9_7_events_custom.htm`, `5_7_15_charts_keyboard_mouse.htm`
- **Komplex:** Event-IDs/Parameter und Cross-Program-Sync sind ohne klare Konventionen fragil.

### 20. `webrequest-network-ea`
`WebRequest`/HTTP(S) für externe Signale/Daten; Terminal-Allowlist und Tester-Limits beachten.
- **Quellen:** `7_5_network.htm`, `7_5_4_network_http.htm`, `7_5_1_network_push.htm` (Alerts), `6_5_19_tester_limitations.htm`, `4_9_5_env_permissions.htm`
- **Komplex:** URL-Whitelist, Blocking vs. EA-Tick-Loop und Tester-Nichtverfügbarkeit.

### 21. `dll-ex5-libraries`
`#import` von EX5/DLL, Parameter-Grenzen, Pfad/Lookup, Sicherheits-/Hosting-Constraints.
- **Quellen:** `7_7_libraries.htm`, `7_7_1_libraries_export.htm`–`7_7_4_libraries_dll.htm`, `3_1_5_structs_pack_dll.htm`
- **Komplex:** Struct-Packing, unerlaubte Typen und DLL-Policy brechen Builds/Deployments still.

### 22. `economic-calendar-news-ea`
Economic Calendar API, News-Filter/Trading und Calendar-Cache für den Strategy Tester.
- **Quellen:** `7_3_calendar.htm`, `7_3_1_calendar_overview.htm`–`7_3_10_calendar_filter_custom.htm`, `7_3_11_calendar_cache_tester.htm`, `7_3_12_calendar_trading.htm`
- **Komplex:** Online-only Calendar + Cache-Transfer ist ein eigenes Daten-/Tester-Problem.

### 23. `sqlite-ea-persistence`
SQLite für Trade-Journal, State-Recovery, Calendar-/Signal-Caches in EAs.
- **Quellen:** `7_6_sqlite.htm`, `7_6_4_sqlite_db_create_open_close.htm`–`7_6_13_sqlite_transactions.htm`, `7_6_16_sqlite_example_ts.htm`, `4_5_files.htm` (Fallback/Export)
- **Komplex:** Transaktionen, Schema und Dateipfade unter Terminal-/Tester-Sandbox.

### 24. `market-depth-dom`
Depth of Market abonnieren/lesen und in Execution-/Pricing-Logik nutzen.
- **Quellen:** `6_2_marketbook.htm`, `6_2_1_marketbook_add_release.htm`–`6_2_4_marketbook_application.htm`, `6_1_22_symbols_market_depth.htm`
- **Komplex:** Event-getrieben, Symbol-spezifisch, im Tester eingeschränkt — leicht falsch verdrahtet.

---

## Bewusst ausgelassen (nicht „schwer genug“ / nicht EA-primär)

- Parts 1–2 Gesamtheit (Syntax, Typen, Control Flow)
- Reine String-/Math-/Conversion-Kapitel ohne Trade-Kontext
- Python-Integration (`7_9_*`) — außerhalb typischer `.mq5`-EA-Agents
- OpenCL (`7_10_*`), Cryptography (`7_4_*`), reine Resource-/Bitmap-Details — nur bei klarem EA-Bedarf später nachziehbar
- Custom Symbols (`7_2_*`) — eher Spezial-/Research-Tooling als Standard-EA-Skill (optional Nachzug)

---

## Ranking: welche ~12 zuerst bauen

Priorität nach Häufigkeit in komplizierten EA-Tasks und Abhängigkeit (Fundament zuerst):

| Rang | Skill | Begründung |
|------|--------|------------|
| 1 | `trade-ordersend-lifecycle` | Jeder EA sendet Requests |
| 2 | `order-deal-position-model` | Semantik-Fundament für alles Trading |
| 3 | `execution-filling-partial-closes` | Fill/Partial ist Broker-Realität |
| 4 | `hedging-vs-netting` | Account-Modus bestimmt Position-API |
| 5 | `ontradetransaction-async` | Korrekte Async-/State-Maschine |
| 6 | `trade-error-handling-requotes` | Ohne Retcode-Handling kein robuster Live-EA |
| 7 | `icustom-copybuffer-sync` | Fast jede Signal-EA liest Indikatoren |
| 8 | `multi-timeframe-indicators` | Sehr häufige MTF-Fallen |
| 9 | `multi-symbol-ea` | Portfolio-/Basket-EAs |
| 10 | `history-deals-orders` | Recovery, Stats, Magic-Filter |
| 11 | `tester-constraints-optimization` | Verhindert „nur live / nur tester“-Bugs |
| 12 | `ea-events-timers-lifecycle` | Event-Wahl und Cleanup |

**Danach (Welle 2):** `pending-orders-modify-expire`, `position-sltp-trailing`, `symbol-sessions-margin-tradeperm`, `timeseries-ticks-copy`, `oop-ea-architecture`, `chart-objects-ea-ui`.

**Welle 3 (Integrationen):** `webrequest-network-ea`, `economic-calendar-news-ea`, `sqlite-ea-persistence`, `market-depth-dom`, `dll-ex5-libraries`, `chart-events-custom-ipc`.

---

## Annahmen / offene Punkte

1. Fokus ist **`.mq5` Expert Advisors** (nicht reine Indikator-/Python-/OpenCL-Skills).
2. Ausformulierte englische `SKILL.md` liegen unter `skills/<name>/SKILL.md` (Index: `skills/README.md`).
3. CHM entspricht dem englischen Book *MQL5 Programming for Traders*; HTML-Dateinamen im TOC matchen die Kapitelstruktur 1:1.
4. `custom-symbols` und tiefer Socket/WebSocket-Projektstoff (`7_8_*`) sind bewusst nachrangig — bei Patrick-Bedarf nachziehbar.
5. Dieses Proposal bleibt Deutsch; die Skills selbst sind Englisch; Book-Quellen = CHM-HTML-Pfade.
)


---

## Update nach mql5.chm (Reference)

Nach Analyse der offiziellen **MQL5 Reference** wurden Kern-Skills vertieft und auf **31 Skills** erweitert. Details: `mql5-reference-skill-upgrade.md`, Index: `skills/README.md`.
