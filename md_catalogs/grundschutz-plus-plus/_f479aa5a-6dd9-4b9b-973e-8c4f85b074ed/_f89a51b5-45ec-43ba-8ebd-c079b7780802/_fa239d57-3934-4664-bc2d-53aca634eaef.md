---
x-trestle-set-params:
  _8f9f0eff-4d35-4d83-9e61-1493c8ec5d32:
    values:
---

# _fa239d57-3934-4664-bc2d-53aca634eaef - \[Protokollierung\] Filterung nicht benötigter Inhalte

## Control Statement

Detektion KANN die Protokollierung nicht benötigter Inhalte anhand von {{ insert: param, _8f9f0eff-4d35-4d83-9e61-1493c8ec5d32 }} einschränken.

## Control guidance

Je nach Anwendung und Konfigurationeinstellungen könnten Protokolle auch Daten enthalten, die dort nicht benötigt werden, z.B. um die Vertraulichkeit der Daten zu wahren oder aufgrund von Compliance-Anforderungen. Dem kommt eine noch höhere Bedeutung zu, wenn die Protokolle zwischen Institutionen ausgetauscht, oder bei Cloud-Dienstleistern gespeichert oder analysiert werden. Maßnahmen können z.B. Anonymisierung von IP-Adressen oder anderen personenbezogenen Daten oder Geschäftsgeheimnissen, sowie enge Löschfristen sein. Für Verkehrsdaten kann der BfDI Leitfaden Speicherung Verkehrsdaten als Grundlage genutzt werden. Soweit möglich, ist es sinnvoll, die Filterung minimalinvasiv zu gestalten, d.h. nur diejenigen Daten auszufiltern, deren Speicherung nicht rechtlich oder tatsächlich möglich ist, die restlichen Angaben zum Ergebnis jedoch zu protokollieren.
