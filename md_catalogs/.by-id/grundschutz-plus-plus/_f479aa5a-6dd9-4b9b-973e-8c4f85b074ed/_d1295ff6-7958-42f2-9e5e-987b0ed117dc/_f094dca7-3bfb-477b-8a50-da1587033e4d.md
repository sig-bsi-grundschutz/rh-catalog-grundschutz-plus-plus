---
x-trestle-set-params:
  _bdcc005c-c114-4466-bb30-a95f30afdbbc:
    values:
---

# _f094dca7-3bfb-477b-8a50-da1587033e4d - \[Überwachung von Aktivitäten\] Ressourcenauslastung der Server-Dienste

## Control Statement

Detektion für Anwendungen KANN die Ressourcenauslastung der für die Anwendung verwendeten Server-Dienste anhand von {{ insert: param, _bdcc005c-c114-4466-bb30-a95f30afdbbc }} überwachen.

## Control guidance

Hierzu zählt z.B. die Auslastung der CPU, des Arbeitsspeichers, des Festspeichers und Anzahl der verbundenen Clients. Dazu ist es sinnvoll vorab Schwellwerte zu ermitteln (KPI Baselining). Mögliche Reaktionsmaßnahmen bei zu hoher Auslastung sind z.B. die Lastverteilung auf mehrere Host-Rechner oder die Beschränkung der Ressourcennutzung pro Client.
