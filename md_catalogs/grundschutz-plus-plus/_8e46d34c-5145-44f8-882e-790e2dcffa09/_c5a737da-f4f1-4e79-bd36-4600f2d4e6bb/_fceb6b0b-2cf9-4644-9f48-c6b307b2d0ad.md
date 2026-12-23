---
x-trestle-set-params:
  _3b27a31f-6b3f-4461-a448-4d6f8d2ad7a1:
    values:
---

# _fceb6b0b-2cf9-4644-9f48-c6b307b2d0ad - \[Konfiguration von Systemen\] Automatische Konfigurationsverwaltung

## Control Statement

Konfiguration für IT-Systeme KANN die Überprüfung der Konfiguration durch {{ insert: param, _3b27a31f-6b3f-4461-a448-4d6f8d2ad7a1 }} aktivieren.

## Control guidance

Eine automatische Konfigurationsverwaltung ermöglicht eine einheitliche Konfiguration, z.B. für Passwortvorgaben, Verschlüsselung oder automatische Updates. Insbesondere bei der Verwaltung zahlreicher Endgeräte oder einer Bring Your Own Device Strategie (BYOD) bietet eine solche Verwaltung den einzig praktikablen Ansatz die Sicherheitsparameter der Geräte zu kontrollieren. Dies kann über selbst betriebenes zentrales Managementsystem (UEM oder MDM), Cloud-Dienste wie Intune oder Konfigurationsmanagement-Werkzeuge wie Ansible umgesetzt werden. Bei Abweichungen kann entweder ein automatisierter Mechanismus die erforderliche Konfiguration vornehmen, oder eine manuelle Entscheidung über die passende Behandlung erfolgen.
