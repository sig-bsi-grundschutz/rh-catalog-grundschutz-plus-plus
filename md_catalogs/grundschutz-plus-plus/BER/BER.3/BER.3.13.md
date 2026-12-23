---
x-trestle-set-params:
  _dda9ee5e-05d9-4b49-9bed-3b384eec70b6:
    values:
---

# _5c8bb88d-6692-4904-908a-ed3f7a81b34e - \[Zugangskonten\] Sperre der Anwendung bei Inaktivität

## Control Statement

Berechtigung für Anwendungen SOLLTE eine Sperre bei Inaktivität nach {{ insert: param, _dda9ee5e-05d9-4b49-9bed-3b384eec70b6 }} aktivieren.

## Control guidance

Kann je nach Anmeldeweg durch eine Abmeldung (Automatic Session Locking) direkt an der Anwendung, über Single-Sign-On oder (bei Anmeldung über das Netz) die Trennung der Netzverbindung umgesetzt werden. Eine längere Inaktivität kann z.B. 5-15 Minuten lang sein. Verfügt die Anwendung über keine eigene Authentifizierungsmethode, so ist die Anforderung entbehrlich.
