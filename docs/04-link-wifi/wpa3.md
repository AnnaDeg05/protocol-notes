# WPA3
*Wi-Fi Protected Access 3*

> Раздел: Канальный уровень и Wi-Fi

## Суть
WPA3 is the current Wi-Fi security standard. Its Personal mode keeps the simple shared password but changes how it is checked: SAE, a password exchange that no recording can attack offline, gives every connection a fresh key. It also makes protected management frames compulsory.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Data Link (Layer 2) |
| Password check | SAE (Dragonfly) |
| Then | The 4-way handshake |
| Required | Protected management frames |
| Since | 2018 |
| Defined in | IEEE 802.11-2020, RFC 7664 |

## Как это работает (шаги)
1. **A WPA3 network** — The beacon asks for SAE
2. **SAE commit** — Each side commits to the password
3. **SAE confirm** — Proof, without the password
4. **Join, handshake** — Then the 4-way handshake, as in WPA2
5. **Why it's safer** — Forged disconnects stop working

## Связано с
- [Wi-Fi](wifi.md) — Wi-Fi (802.11) with WPA2
- [RADIUS](radius.md) — RADIUS and 802.1X (Enterprise Wi-Fi)

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
