---
x-trestle-set-params:
  _63becbb2-b938-4b14-854b-9e70c382db10:
    values:
---

# _426ad852-4455-43a4-b4ff-795ee2caa47b - \[Schlüsselmanagement\] Kriterien für die Qualität von Zufallszahlen

## Control Statement

Berechtigung SOLLTE {{ insert: param, _63becbb2-b938-4b14-854b-9e70c382db10 }} für die Qualität von Zufallszahlen bei der Schlüsselerzeugung verankern.

## Control guidance

Wenn bei der Schlüsselerzeugung ein ungeeigneter Zufallszahlengenerator verwendet wird, könnte ein Angreifer Schlüssel errechnen. Daher sind Kriterien für Zufallszahlengeneratoren zu wählen, z.B. Verwendung etablierter, durch unabängige Dritte geprüfter Zufallszahlengeneratoren. Für Details siehe BSI TR-02102-1. Wichtig ist dabei auch, dass die verwendete Zufallsquelle tatsächlich eine nicht vorhersagbare Zahlenerzeugung erreicht. Inbesondere virtualisierte Systeme könnten ungeeignet sein zur Schlüsselerzeugung, da ihre Zufallszahlenquellen nicht direkt auf Hardwarefunktionen zurückgreifen.
