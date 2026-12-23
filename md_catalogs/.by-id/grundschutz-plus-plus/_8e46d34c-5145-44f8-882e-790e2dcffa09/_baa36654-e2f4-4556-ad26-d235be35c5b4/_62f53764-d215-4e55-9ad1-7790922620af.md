---
x-trestle-set-params:
  _0e6cb5a0-241a-4a0a-84cc-64357d890873:
    values:
---

# _62f53764-d215-4e55-9ad1-7790922620af - \[Ressourcenauslastung\] Begrenzung der Rechenleistung

## Control Statement

Konfiguration für Anwendungen von Hostsystemen KANN die Rechenleistung pro {{ insert: param, _0e6cb5a0-241a-4a0a-84cc-64357d890873 }} einschränken.

## Control guidance

Kann durch eine Beschränkung der Anzahl verwendeter Rechenkerne, der Rechenleistung pro Rechenkern oder durch eine indirekte Beschränkung (z.B. eine begrenzte Menge an Anfragen oder Eingabetoken) umgesetzt werden. Beispielsweise kann in einem Verzeichnisdienst ein maximaler Schwellwert für die Zeit eingestellt werden, die eine Suchanfrage in Anspruch nehmen darf, um die Auslastung des Verzeichnisdienstes durch einzelne Anfragen nicht zu gefährden.
