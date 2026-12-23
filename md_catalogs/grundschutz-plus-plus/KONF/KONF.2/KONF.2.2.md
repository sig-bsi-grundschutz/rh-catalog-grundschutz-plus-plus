---
x-trestle-set-params:
  _4024f827-bfb0-4289-a6af-8b3bf5ff87b9:
    values:
---

# _e4570c64-4790-4a5c-95e4-4c168d447566 - \[Konfiguration von Systemen\] Kryptographische Verfahren in IT-Systemen

## Control Statement

Konfiguration für IT-Systeme SOLLTE kryptographische Verfahren nach {{ insert: param, _4024f827-bfb0-4289-a6af-8b3bf5ff87b9 }} im Einklang mit den zugehörigen Anforderungen zum Identitäts- und Berechtigungsmanagement aktivieren.

## Control guidance

Kryptographie wird für die Authentifizierung, Verschlüsselung und Integritätprüfung in Systemen verwendet, z.B. bei der Verschlüsselung von Speichermedien, bei der Anmeldung am System, Transportverschlüsselung von Systemupdates oder Integritätsprüfung von Systemfunktionen. Die Formulierung "im Einklang mit den zugehörigen Anforderungen zum Identitäts- und Berechtigungsmanagement" bedeutet, dass die Funktionen so zu konfigurieren sind, wie in der Praktik Berechtigung (BER) festgelegt. Hierzu gehört insbesondere die Verwendung aktueller kryptographischer Verfahren. Aktuelle etablierte Algorithmen sind in der Reihe BSI TR-02102 zu finden. Für weitere Details zur Implementierung siehe Detailspezifikation kryptografischer Abläufe und Mechanismen des BSI.
