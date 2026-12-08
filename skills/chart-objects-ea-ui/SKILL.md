---
name: chart-objects-ea-ui
description: >-
  Create and manage graphical objects for EA markup/status UI with unique names,
  chart IDs, anchors, and redraws. Use when an Expert Advisor draws levels,
  buttons, labels, or interactive controls.
---

# Chart objects for EA UI

## Essentials

- Objects are per-chart; first parameter is usually chart id (`0` = current)
- Names must be unique on the chart (including subwindows)
- Set time/price or pixel/corner coordinates depending on object type
- Call redraw when needed; clean up objects on `OnDeinit`

## Agent rules

1. Prefix object names with EA magic / short id to avoid collisions
2. Update existing objects instead of recreate storms each tick
3. Wire button/edit interactions via chart events (`chart-events-custom-ipc`)
4. Do not require UI objects for tester-critical trading decisions

## Book sources

`5_8_objects.htm`, `5_8_4_objects_create.htm`–`5_8_7_objects_properties_get_set.htm`, `5_8_10_objects_corner_x_y.htm`, `5_8_29_objects_move.htm`, `5_7_charts.htm`, `5_9_6_events_objects.htm`
