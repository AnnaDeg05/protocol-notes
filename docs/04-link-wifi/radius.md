# RADIUS
*RADIUS and 802.1X (Enterprise Wi-Fi)*

> Раздел: Канальный уровень и Wi-Fi

## Суть
Offices, universities and eduroam use WPA2- or WPA3-Enterprise instead of one shared password: each person or device logs in with its own account or certificate, checked by a RADIUS server. The access point knows no passwords. It passes the login, a series of EAP messages, between the laptop and the server, and lets the laptop in only when the server says yes.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Data Link (Layer 2) |
| Standard | IEEE 802.1X |
| Login | EAP (here EAP-TLS) |
| Checked by | RADIUS, UDP 1812 |
| Keys | Different for every login |
| Defined in | RFC 2865, 3579, 5216 |

## Как это работает (шаги)
1. **Who are you?** — The access point asks for an identity
2. **Ask RADIUS** — The login goes to the server
3. **TLS inside EAP** — The server proves who it is
4. **Laptop's proof** — Its own certificate
5. **Handshake done** — Nothing more to send
6. **Access-Accept** — And a key for the access point
7. **4-way handshake** — As at home, from a different key
8. **Why enterprise** — One account per person

## Связано с
- [Wi-Fi](wifi.md) — Wi-Fi (802.11) with WPA2
- [WPA3](wpa3.md) — Wi-Fi Protected Access 3
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security
- [UDP](../02-transport-network/udp.md) — User Datagram Protocol

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
