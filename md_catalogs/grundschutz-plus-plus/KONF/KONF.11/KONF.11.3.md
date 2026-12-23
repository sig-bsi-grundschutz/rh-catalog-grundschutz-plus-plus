---
x-trestle-set-params:
  _0d313e24-cc77-4656-a9d4-9423ebb48c3f:
    values:
---

# _24d7bd4d-9ae9-4871-b6da-4c5186351b46 - \[Vertrauensbeziehungen\] Veröffentlichung von Domain-Infomationen

## Control Statement

Konfiguration für DNS-Server SOLLTE die Veröffentlichung von Domain-Infomationen anhand von {{ insert: param, _0d313e24-cc77-4656-a9d4-9423ebb48c3f }} einschränken.

## Control guidance

Angreifer nutzen häufig DNS um das Netz zu erkunden (DNS-Reconnaissance). Veröffentlichen Sie Domain-Informationen nur, wenn diese zu einem Dienst gehören, der zur externen Nutzung gedacht ist. Nur intern benötigte DNS-Einträge dagegen bleiben intern. Kriterien können z.B. Domains oder Subdomain sein (intern.domain.com vs www.domain.com).
