# _21b26dd1-6d7a-4187-be8c-cac4bf2412c2 - \[Vertrauenswürdige Basisdienste\] Automatischer Rückfallmodus

## Control Statement

Konfiguration für IT-Systeme SOLLTE einen automatischen Rückfallzustand (Fallback-Modus) aktivieren.

## Control guidance

Ein automatischer Rückfallzustand (engl. Fallback Mode, je nach Ausprägung auch Fail-safe Mode oder Degraded Mode) bezeichnet einen vordefinierten, kontrollierten Betriebszustand, in den ein IT-System bei Eintritt bestimmter Bedingungen, insbesondere bei technischen Störungen von Basisdiensten oder der Netzverbindung, oder dem Wegfall anderer betriebsnotwendiger Abhängigkeiten, selbstständig und ohne manuelles Eingreifen übergeht. Dieser Betriebszustand zeichnet sich durch eine gezielte Einschränkung des Funktionsumfangs, die Verwendung alternativer Funktionsmechanismen oder den Rückgriff auf eine nachweislich funktionsfähige und sicherheitsgerechte Konfiguration aus, wobei die Aufrechterhaltung wesentlicher Schutzfunktionen berücksichtigt wird.

Ohne einen automatischen Rückfallzustand könnte eine technische Störung verbundener Dienste zu unkontrollierten Systemzuständen, vollständigen Dienstausfällen oder einer unbeabsichtigten Außerkraftsetzung von Sicherheitsmechanismen führen. Der automatische Übergang in einen definierten Rückfallzustand kann die Auswirkungen solcher Störungen begrenzen, sicherheitskritische Fehlfunktionen verhindern und die Verfügbarkeit wesentlicher Funktionen der Institution erhalten. Mögliche Umsetzungsvarianten sind beispielsweise der automatische Rückgriff auf eine zuletzt als funktionsfähig bestätigte Konfiguration (Last Known Good Configuration), der Wechsel auf eine restriktive Sicherheitskonfiguration (Fail-closed), der Übergang in einen funktional eingeschränkten Notbetrieb oder die automatische Umschaltung auf einen alternativen, sicherheitsgerechten Betriebsmechanismus.
