---
x-trestle-set-params:
  _78da6ae2-7e70-4879-a6f6-943dbf3df198:
    values:
  _f3886dfd-a83a-47e9-89e8-5e68b7a2edc1:
    values:
---

# _1d98ecfc-cf7a-4cf5-a108-169802a7b364 - \[Protokollierung\] Unbestreitbarkeit

## Control Statement

Detektion für Daten KANN Nachweise für den Zusammenhang {{ insert: param, _78da6ae2-7e70-4879-a6f6-943dbf3df198 }} mit {{ insert: param, _f3886dfd-a83a-47e9-89e8-5e68b7a2edc1 }} dokumentieren.

## Control guidance

Für Handlungen, die eine besondere Bedeutung für die rechtliche Compliance oder die korrekte Verarbeitung von Daten in kritischen Geschäftsprozessen haben, kann es sinnvoll sein, eine zweifelsfreie Zuordnung des Ereignisses zu einer Person zu gewährleisten. Beispiele können das Senden von Nachrichten als Geschäftsleitung, die Überweisung hoher Beträge auf Konten im Ausland oder der Zugang einer Nachricht mit großer rechtlicher Bedeutung sein. Für einen zweifelsfreien Nachweis reicht die einfache Zuordnung zu einem Zugangskonto oft nicht aus, da das Konto auch von anderen missbraucht worden sein könnte. Zum Nachweis können verschiedene Maßnahmen eingesetzt werden: Digitale Signaturen auf Basis asymmetrischer Kryptographie können die Urheberschaft von Dokumenten verifizieren, während Zeitstempel von vertrauenswürdigen Zeitservern die chronologische Integrität sicherstellen. Eine dezentrale Speicherung der Logs auf verschiedenen Systemen erschwert Manipulationsversuche; ergänzend erhöht die Implementierung einer Blockchain-Technologie mit verketteten Hashwerten die Fälschungssicherheit erheblich. Hardwarebasierte Sicherheitsmodule (HSMs) können kryptografische Schlüssel vor unbefugtem Zugriff schützen.
