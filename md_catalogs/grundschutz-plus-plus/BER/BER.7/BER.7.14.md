---
x-trestle-set-params:
  _d5f5e203-f36d-4a77-b99e-c5b923b6fa34:
    values:
---

# _681822fa-f526-4580-9436-7c7d4c94edf3 - \[Schlüsselmanagement\] Schlüssel vor Ablauf prüfen

## Control Statement

Berechtigung SOLLTE Schlüssel auf das baldige Auslaufen der Nutzungszeit {{ insert: param, _d5f5e203-f36d-4a77-b99e-c5b923b6fa34 }} überprüfen.

## Control guidance

Wird die Gültigkeit von Schlüsseln vor dem Auslaufen nicht überwacht, so könnten Schlüssel ungültig werden, wodurch Schnittstellen oder Anwendungen plötzlich nicht mehr verfügbar sein könnten. Läuft ein Schlüssel bald ab, obwohl der Zweck weiterhin bestehen bleibt, so ist es sinnvoll den Schlüssel rechtzeitig durch einen neuen zu ersetzen. Hierbei ist zu beachten, dass bei Schlüsselwechsel verschlüsselte Daten entschlüsselt und erneut verschlüsselt werden.
