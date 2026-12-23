# _a5c394cb-2eb8-4b5d-b842-cb5ee9314cf1 - \[Protokollierung\] Gesonderte Aufbewahrung

## Control Statement

Detektion SOLLTE auditrelevanten Protokolldaten einen gesonderten, dedizierten Speicherort zuweisen.

## Control guidance

Auditrelevante Protokolldaten (Audit Logs) sind alle ereignisbezogenen Aufzeichnungen, die der Überprüfung oder Nachvollziehbarkeit sicherheitsrelevanter Aktivitäten, Systemzustände und administrativer Handlungen dienen, beispielsweise Anmeldeereignisse, Berechtigungsänderungen oder Änderungen sicherheitsrelevanter Konfigurationen. Ein gesonderter, dedizierter Speicherort (Dedicated Log Storage) bezeichnet einen physisch oder logisch vom ereigniserzeugenden IT-System abgegrenzten Speicherbereich, der ausdrücklich für die Aufnahme auditrelevanter Protokolldaten vorgesehen und von sonstigen Betriebs-, Anwendungs- und Nutzdaten getrennt ist. Die Abgrenzung kann sowohl auf Ebene der Speicherinfrastruktur als auch innerhalb gemeinsam genutzter Speichersysteme erfolgen.

Die gesonderte Speicherung kann die Verfügbarkeit, Integrität und gezielte Auswertbarkeit auditrelevanter Protokolldaten unterstützen und deren unabhängige Absicherung erleichtern. Eine gemeinsame Speicherung mit anderen Daten könnte hingegen zum unbeabsichtigten Verlust, zur unberechtigten Veränderung oder zur gezielten Beseitigung von Nachweisen führen, etwa bei der Bereinigung betrieblicher Protokolldaten oder der Kompromittierung eines protokollerzeugenden Systems. Als Umsetzungsvarianten kommen beispielsweise (1) selbst betriebene Protokollserver (Dedicated Log Servers) oder (2) verschlüsselte Cloud-Speicher in Frage, die nicht beim selben Cloud-Provider liegen wie die auditierten IT-Systeme.
