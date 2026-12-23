---
x-trestle-set-params:
  _8a588cf0-4adb-4b3e-825d-0e79086e84b9:
    values:
---

# _951aea5d-e4c2-47c8-9a21-b1d00e3d499f - \[Vertrauensbeziehungen\] Erraten von Zugriffslinks

## Control Statement

Konfiguration für Webanwendungen SOLLTE das Durchprobieren von Zugriffslinks durch {{ insert: param, _8a588cf0-4adb-4b3e-825d-0e79086e84b9 }} blockieren.

## Control guidance

Ermöglichen Links den Zugriff auf vertrauliche Daten ohne Authentifizierung, so könnten Angreifer versuchen diese zu finden, z.B. mit Durchprobieren von Meeting-Links oder Ressourcen-URLs. Mögliche Maßnahmen sind Nicht-Sequentielle IDs mit hoher Entropie, Rate Limiting von Anfragen oder CAPTCHA. Hierbei bietet sich eine Kombination von Maßnahmen an, die Anzahl erwarteter Zugriffe, Verfügbarkeits- und Usability-Kriterien ebenso beachtet wie das Risikoprofil der Anwendung. Bietet die Webanwendung keinerlei Zugriff auf schützenswerte Informationen ohne Authentifizierung, so ist die Anforderung entbehrlich.
