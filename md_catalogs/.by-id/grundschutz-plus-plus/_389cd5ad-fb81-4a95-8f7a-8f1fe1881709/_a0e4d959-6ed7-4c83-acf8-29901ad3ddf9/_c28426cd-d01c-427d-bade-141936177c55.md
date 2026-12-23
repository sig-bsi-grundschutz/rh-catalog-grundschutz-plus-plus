---
x-trestle-set-params:
  _1ed1a34d-90b5-4fb2-bb96-37101bc2996a:
    values:
---

# _c28426cd-d01c-427d-bade-141936177c55 - \[Schlüsselmanagement\] Kein Transport privater Schlüssel

## Control Statement

Berechtigung KANN den Export privater Schlüssel durch {{ insert: param, _1ed1a34d-90b5-4fb2-bb96-37101bc2996a }} autorisieren.

## Control guidance

Im Allgemeinen ist es sinnvoll, private Schlüssel nur dort zu erzeugen, wo sie auch genutzt werden. Andernfalls könnten sie durch den Export kompromittiert werden. Hiervon sind allerdings zahlreiche Ausnahmen denkbar, z.B. zur Schlüsselerzeugung auf besonders abgesicherten Systemen, zum Transport auf Redundanzsysteme oder zur Datensicherung. Daher ist eine Abwägung sinnvoll, ob der Export zu genehmigen ist.
