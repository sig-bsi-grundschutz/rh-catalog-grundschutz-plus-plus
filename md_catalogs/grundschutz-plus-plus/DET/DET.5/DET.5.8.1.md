---
x-trestle-set-params:
  _fdf9a492-962e-4549-998a-2b4151f005e0:
    values:
  _44be6582-52ce-4345-95c2-ab3298cfe20c:
    values:
---

# _42bf3e91-d270-4a79-8ae9-a22918f94ad7 - \[Management von Schwachstellen\] Automatische Auswertung öffentlicher Quellen

## Control Statement

Detektion KANN öffentliche Quellen auf Hinweise zu eigenen Schwachstellen anhand von {{ insert: param, _fdf9a492-962e-4549-998a-2b4151f005e0 }} überwachen.

## Control guidance

Öffentliche Quellen können Hinweise zu aktuellen Schwachstellen geben oder sogar auf die Vorbereitung von Angriffen geben, beispielsweise auf die Nachahmung von Webseiten oder Marken, sowie Typosquatting. 

Hierzu gehören insbesondere Security Advisories (Sicherheitshinweis) von Herstellern und Dienstleistern . Ein Security Advisory warnt vor bekannten Sicherheitslücken in Software, Hardware oder Diensten. Meistens nennen solche Meldungen betroffene Versionen, den Schweregrad, eine CVE-Nummer sowie Patches oder Workarounds zur Behebung oder Eindämmung von Auswirkungen. 

Auch Datenleaks wie API-Keys oder falsch konfigurierte Cloud-Systeme können durch die Überprüfung öffentlicher Informationen aufgedeckt werden. Relevante öffentliche Quellen können z.B. Schwachstellendatenbanken, Fachmedien, Security Mailing Listen, Dark Web Foren, Code Repositories, Suchmaschinen oder Soziale Medien sein. Als Kriterien zur Auswahl können verschiedene Suchbegriffe oder Suchmuster herangezogen werden, z.B. Bezeichnungen verwendeter Betriebssysteme oder Komponenten, eigene DNS-Domains, E-Mailadressen, API-Schnittstellen, Markennamen. Die Umsetzung kann durch eigenes Personal oder Threat Intelligence Dienstleister erfolgen.
