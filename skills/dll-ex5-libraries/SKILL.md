---
name: dll-ex5-libraries
description: >-
  Import EX5/DLL libraries into MQL5 with correct #import usage, path lookup,
  and DLL parameter packing limits. Use when an EA depends on shared native
  modules or .NET/DLL bridges.
---

# EX5/DLL libraries

## Basics

- `#import` for EX5 or DLL exports
- Path/lookup rules matter for deployment
- DLL parameter marshalling is restricted (no arbitrary MQL strings/objects as if they were C++ types without care)
- Struct packing chapter matters for binary layouts (`structs_pack_dll`)

## Agent rules

1. Prefer pure MQL5/EX5 when possible for Market/tester portability
2. Isolate DLL calls behind a facade; fail gracefully if DLL disabled
3. Document required terminal “Allow DLL imports” setting
4. Never pass unsupported types across the DLL boundary

## Book sources

`7_7_libraries.htm`, `7_7_1_libraries_export.htm`–`7_7_4_libraries_dll.htm`, `3_1_5_structs_pack_dll.htm`
