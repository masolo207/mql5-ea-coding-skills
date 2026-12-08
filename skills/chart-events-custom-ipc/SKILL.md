---
name: chart-events-custom-ipc
description: >-
  Handle OnChartEvent for keyboard/mouse/object events and custom events for
  inter-program communication on a chart. Use for EA panels, hotkeys, and
  indicator↔EA signaling.
---

# Chart events & custom IPC

## Capabilities

- `OnChartEvent` for chart, key, mouse, object, and **custom** events
- Custom events enable signaling between MQL programs on a chart when designed carefully

## Patterns

1. Define a documented event id range + parameter meaning for your project
2. Keep payload small (ids/codes); put bulky data in shared files/globals/DB if needed
3. Debounce UI spam (drag/move events)
4. Validate sender assumptions — another program may inject events

## Book sources

`5_9_events.htm`, `5_9_1_events_onchartevent.htm`–`5_9_7_events_custom.htm`, `5_7_15_charts_keyboard_mouse.htm`
