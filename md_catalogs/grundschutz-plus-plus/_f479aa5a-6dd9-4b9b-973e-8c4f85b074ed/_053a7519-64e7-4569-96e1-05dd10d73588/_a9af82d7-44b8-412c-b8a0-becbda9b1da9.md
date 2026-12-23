---
x-trestle-set-params:
  _66260286-dc22-45fc-9591-c06a3eabf998:
    values:
  _20dfc48a-6246-4884-bfec-dcffa22afab4:
    values:
---

# _a9af82d7-44b8-412c-b8a0-becbda9b1da9 - \[Management von Schwachstellen\] Risikobasierte Priorisierung

## Control Statement

Detektion KANN erkannte Schwachstellen anhand von {{ insert: param, _66260286-dc22-45fc-9591-c06a3eabf998 }} innerhalb {{ insert: param, _20dfc48a-6246-4884-bfec-dcffa22afab4 }} überprüfen.

## Control guidance

Bei einer risikobasierten Priorisierung wird nicht nur die Ausnutzbarkeit der Schwachstelle im Allgemeinen, z.B. durch einen CVS-Score, zur Priorisierung herangezogen, sondern die Beurteilung erfolgt durch eine Kombination solcher generellen Informationen mit dem individuellen Risikoprofil der betroffenen Assets. Dies ermöglicht es, Schwachstellen deutlich passgenauer zu beurteilen und die wirklich kritischen Schwachstellen zuerst zu patchen oder mitigieren. Hierzu können CVSS-Score, Informationen aus der Threat Intelligence und aus der Risikobewertung von Geschäftsprozessen kombiniert werden. Hierbei können auch automatisierte Verfahren angewendet werden, z.BMultiplikation von Kennzahlen zur Risikobewertung und von CVSS in Kombination mit Schwellwerten. Ergebnisdokument kann z.B. eine Risikomatrix, oder eine eigene CVE-Bewertungsrubrik sein.
