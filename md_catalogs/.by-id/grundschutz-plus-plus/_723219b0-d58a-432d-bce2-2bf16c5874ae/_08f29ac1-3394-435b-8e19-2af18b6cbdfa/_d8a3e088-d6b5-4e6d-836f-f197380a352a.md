# _d8a3e088-d6b5-4e6d-836f-f197380a352a - \[Notfallvorsorge\] Automatische Wiederherstellung von Daten

## Control Statement

Notfallplanung für Daten KANN die automatische Wiederherstellung von Daten aktivieren.

## Control guidance

Die automatische Wiederherstellung von Daten (Automated Data Recovery bzw. Automated Restore) bezeichnet die selbsttätige Rekonstruktion oder Rücksicherung eines nutzbaren Datenbestands aus vorhandenen Sicherungen, Replikaten oder früheren Datenständen anhand vordefinierter Auslöser und Wiederherstellungsabläufe ohne unmittelbaren manuellen Eingriff. Eine ausschließlich manuelle Wiederherstellung könnte insbesondere bei umfangreichen Datenverlusten, technischen Ausfällen oder eingeschränkter Verfügbarkeit von Fachpersonal zu erheblichen Verzögerungen und verlängerten Betriebsunterbrechungen führen. Die Automatisierung kann Wiederherstellungszeiten verkürzen, die Abhängigkeit von personellen Ressourcen reduzieren und die Einhaltung angestrebter Wiederherstellungszeitziele (Recovery Time Objectives, RTO) unterstützen.

Die automatische Wiederherstellung kann ereignisgesteuert bei erkannten Datenverlusten oder Systemausfällen erfolgen und anhand vordefinierter Kriterien geeignete, integre Wiederherstellungspunkte auswählen. Dabei kann die Wiederherstellung von kompromittierten oder fehlerhaften Datenständen sowie das unbeabsichtigte Überschreiben intakter Datenbestände durch automatisierte Integritätsprüfungen und definierte Auslösebedingungen vermieden werden. Dabei kann es sich beispielsweise um (1) ereignisgesteuerte Rücksicherungen aus Datensicherungen, (2) automatisierte Wiederherstellungen aus unveränderbaren Snapshots oder (3) skriptgesteuerte Wiederherstellungen von Datenbanken auf einen definierten Zeitpunkt (Point-in-Time Recovery, PITR) handeln.
