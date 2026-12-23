---
x-trestle-set-params:
  _bc7cffa1-90a8-49ae-ba10-7051e420238e:
    values:
  _9b4a53b9-91ae-426d-a16a-272c4ad78dca:
    values:
---

# _92f55893-595b-4d3d-80eb-ef8e7b5ed1cb - \[Vorfallserkennung\] Automatisierte Feststellung

## Control Statement

Detektion SOLLTE kritische Vorfälle anhand von {{ insert: param, _bc7cffa1-90a8-49ae-ba10-7051e420238e }} durch {{ insert: param, _9b4a53b9-91ae-426d-a16a-272c4ad78dca }} protokollieren.

## Control guidance

Zur Erfüllung der Anforderung ist es nicht erforderlich, dass alle denkbaren Sicherheitsvorfälle automatisch erkannt werden, sondern nur, dass diejenigen Vorfälle, die in der vorhandenen Infrastruktur automatisch feststellbar sind und mit einem hohen Risiko verbunden sind, automatisch festgestellt werden. Beispiele sind hier ein Virenbefall des zentralen Verzeichnisdienstes, unautorisierte Datenabflüsse oder das Aufbrechen eines Fensters im Sicherheitsbereich. Ressourcen meint hier z.B. Systeme, Zugangskonten, Datenkategorien.
