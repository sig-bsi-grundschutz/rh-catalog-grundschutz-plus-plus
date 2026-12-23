---
x-trestle-set-params:
  _5a35aa83-f5cb-41cd-95d7-e4cd3d0c85ff:
    values:
---

# _b443fd60-5e58-454b-8d57-baec8a876d22 - \[Datensicherung\] Verschlüsselte Datensicherung

## Control Statement

Notfallplanung SOLLTE die Datensicherung durch {{ insert: param, _5a35aa83-f5cb-41cd-95d7-e4cd3d0c85ff }} verschlüsseln.

## Control guidance

Die Datensicherung enthält typischerweise eine große Menge schützenswerter Daten. Durch Verschlüsselung wird die Vertraulichkeit und Integrität geschützter Informationen auch nach einem schwerwiegenden Vorfall gewährleistet. Dies kann besonders bei einem Datenleck (engl. Data Breach) oder Diebstahl von Speichermedien helfen, da die Offenlegung sensibler Daten selbst bei unbefugtem Zugriff verhindert werden kann. Für anerkannte Algorithmen siehe BSI TR-02102. Technisch kann die Festplattenverschlüsselung auf dem Sicherungsspeicher (Disk Encryption) genutzt werden, aber auch die dateibasierte Verschlüsselung jedes einzelnen Sicherungs-Archives. Wichtig ist es, dabei auch auf die Verwaltung der kryptographischen Schlüssel (Key Management) zu achten, damit diese weder einem unbeugten Zugriff ausgesetzt sind, noch der Zugriff auf die Datensicherung im Ernstfall durch fehlende Zugangsdaten unmöglich wird.
