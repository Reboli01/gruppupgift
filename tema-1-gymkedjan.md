# Tema 1: Gymkedjan

Gruppen gör endast detta tema. Gemensamma krav står i `inlämningsuppgift.md`.

## **Kund**

En kund är en medlem.

- `customer_id`: `str`, unikt medlemsnummer
- `name`: `str`
- `city`: `str`
- `membership_months`: `int`
- `days_since_last_visit`: `int`
- `monthly_fee`: `float`, kronor

```csv
customer_id,name,city,membership_months,days_since_last_visit,monthly_fee
M001,Sara Lind,Malmö,2,3,349
```

Minst 12 giltiga medlemmar, minst en i varje segment, och minst en ogiltig rad.

## **Segment**

Exakt dessa tre, plus Övriga sist. Alla fyra ärver från basklassen `Segment`. Första träff. Gränserna är inklusive.

| Ordning | Segment | Subklass till `Segment` | Regel | Kampanj |
| --- | --- | --- | --- | --- |
| 1 | Sovande medlem | `SleepingMember` | `days_since_last_visit >= 30` | Kom tillbaka |
| 2 | Ny medlem | `NewMember` | `membership_months <= 3` | Välkomstprogram |
| 3 | Trogen medlem | `LoyalMember` | `membership_months >= 12` och `days_since_last_visit <= 14` | Tack-erbjudande |
| 4 | Övriga | `OtherMember` | Alla som blir kvar | Ingen kampanj |

## **Kampanjlista**

En rad per medlem. Minst medlemsnummer, namn, stad och dagar sedan senaste besöket. Listan ska gå att skriva för vilket segment som helst.

## **Ogiltig data**

- Tomt namn eller tomt medlemsnummer.
- Negativt antal månader eller dagar.
- Månadsavgift som är noll, negativ eller inte ett tal.
