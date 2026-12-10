# Targeted corrections to legacy skills

Six existing skill files were reviewed against the relevant public API references during v3 integration. Their names and paths are unchanged.

| Skill | Problem corrected |
|---|---|
| trade-error-handling-requotes | Ambiguous request outcomes were grouped with ordinary retries; unresolved intents now require reconciliation before resend. |
| ontradetransaction-async | Local timeout cannot release an unknown intent; finite queue and out-of-order events require reconciliation. |
| timeseries-ticks-copy | Blocking waits moved out of event handlers; explicit array ordering and equal-ms tick boundaries. |
| tester-constraints-optimization | Generated ticks and real-tick mode distinguished; file isolation clarified. |
| hedging-vs-netting | No mandatory interface or assumption that magic alone isolates netting exposure. |
| execution-filling-partial-closes | Nonexistent SYMBOL_FILLING_RETURN removed; policy depends on order type and execution mode. |

Sources: [OrderSend](https://www.mql5.com/en/docs/trading/ordersend), [return codes](https://www.mql5.com/en/docs/constants/errorswarnings/enum_trade_return_codes), [OnTradeTransaction](https://www.mql5.com/en/docs/event_handlers/ontradetransaction), [order properties](https://www.mql5.com/en/docs/constants/tradingconstants/orderproperties), [CopyRates](https://www.mql5.com/en/docs/series/copyrates), [CopyTicks](https://www.mql5.com/en/docs/series/copyticks), [tester modes](https://www.mql5.com/en/book/automation/tester/tester_ticks).

The other original skills remain unchanged. This is not a full native certification of the original set.
