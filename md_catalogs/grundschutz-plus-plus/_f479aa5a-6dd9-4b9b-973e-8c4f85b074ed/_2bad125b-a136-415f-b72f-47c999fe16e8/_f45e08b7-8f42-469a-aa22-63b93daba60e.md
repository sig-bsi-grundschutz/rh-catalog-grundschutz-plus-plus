---
x-trestle-set-params:
  _a9920e31-a737-4bad-8630-aab5123336e2:
    values:
  _33999ddf-eda2-4315-bef8-3974d2d80f38:
    values:
---

# _f45e08b7-8f42-469a-aa22-63b93daba60e - \[Vorfallserkennung\] Automatische Alarmierung

## Control Statement

Detektion SOLLTE bei sicherheitskritischen Ereignissen eine Alarmierung von {{ insert: param, _a9920e31-a737-4bad-8630-aab5123336e2 }} durch {{ insert: param, _33999ddf-eda2-4315-bef8-3974d2d80f38 }} ausführen.

## Control guidance

Für die Definition eines sicherheitskritischen Ereignisses, siehe Glossar (Namensräume des Grundschutz++). Bewährt hat sich hierzu der Einsatz eines Security Information and Event Management Systems (SIEM), das die Audit Logs verschiedener Hersteller auf Ereignisse überprüfen und diese korrelieren kann. Passen Sie Schwellwerte und Kriterien so an, dass keine Alarmmüdigkeit (alert fatigue) beim Personal aufkommt.
