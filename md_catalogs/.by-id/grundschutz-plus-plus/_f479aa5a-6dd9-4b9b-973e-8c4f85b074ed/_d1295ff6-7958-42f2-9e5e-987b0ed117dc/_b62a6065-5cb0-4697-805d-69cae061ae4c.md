# _b62a6065-5cb0-4697-805d-69cae061ae4c - \[Überwachung von Aktivitäten\] Integrität von Daten

## Control Statement

Detektion für Daten SOLLTE die Integrität von Daten überwachen.

## Control guidance

Eine Verletzung der Datenintegrität kann sowohl den Inhalt als auch die Struktur, die Metadaten oder die logischen Zusammenhänge von Daten betreffen.

Eine Überwachung der Datenintegrität kann dazu beitragen, unberechtigte oder unbeabsichtigte Veränderungen, Löschungen und Verfälschungen von Daten frühzeitig zu erkennen; beispielsweise könnte Schadsoftware Daten manipulieren, ein Angreifer geschäftskritische Datensätze gezielt verfälschen oder ein technischer Defekt Datenbestände beschädigen. Die frühzeitige Erkennung solcher Integritätsverletzungen kann das Risiko einer Weiterverarbeitung fehlerhafter oder manipulierter Daten und daraus resultierender Fehlentscheidungen reduzieren. Hierzu können beispielsweise (1) hashwertbasierte Vergleiche mit vertrauenswürdigen Referenzwerten, (2) die Überprüfung digitaler Signaturen und kryptografischer Prüfsummen, (3) die Datei-Integritätsüberwachung (File Integrity Monitoring, FIM), (4) die Überprüfung von Datenbankänderungen auf unzulässige oder anomale Veränderungen, sowie (5) automatisierte Konsistenz- und Plausibilitätsprüfungen von Datenbeständen gehören.
