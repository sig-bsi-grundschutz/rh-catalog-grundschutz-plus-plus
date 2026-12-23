---
x-trestle-set-params:
  _a9e60ae3-c303-4f92-929f-2c8681e028f2:
    values:
---

# _7cfa26e7-7fe5-4a6a-999b-489c9785821e - \[Überwachung von Aktivitäten\] Ressourcenauslastung von Hostsystemen

## Control Statement

Detektion für Hostsysteme SOLLTE die Ressourcenauslastung anhand von {{ insert: param, _a9e60ae3-c303-4f92-929f-2c8681e028f2 }} überwachen.

## Control guidance

Hierzu zählt z.B. die Auslastung der CPU, des Arbeitsspeichers, des Festspeichers. Dazu ist es sinnvoll vorab Schwellwerte zu ermitteln (KPI Baselining). Mögliche Reaktionsmaßnahmen bei zu hoher Auslastung sind z.B. die Lastverteilung auf mehrere Host-Rechner oder die Beschränkung der Ressourcennutzung pro Client.
