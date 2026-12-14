# PPPoE
*Point-to-Point Protocol over Ethernet*

> Раздел: Канальный уровень и Wi-Fi

## Суть
Many DSL and fibre providers make the home router log in before it gets online. PPPoE is how: the router finds the provider's access server and opens a session with it, then runs PPP inside, agreeing on the link's settings, logging in and receiving its public IP address. Every packet then carries an 8-byte PPPoE header.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Data Link (Layer 2) |
| Discovery | PADI, PADO, PADR, PADS |
| Login | CHAP or PAP |
| Address | From IPCP |
| Overhead | 8 bytes (MTU 1,492) |
| Defined in | RFC 2516, RFC 1661 |

## Как это работает (шаги)
1. **Anyone there?** — The router looks for an access server
2. **Pick a server** — A session number for the line
3. **Link settings** — LCP agrees on size and login
4. **Log in** — A password check without the password
5. **Get an address** — IPCP hands out the public IP
6. **Online** — Every packet in an 8-byte wrapper

## Связано с
- [Ethernet](ethernet.md) — Ethernet and Switches
- [IP](../02-transport-network/ip.md) — Internet Protocol
- [DHCP](../03-naming-config/dhcp.md) — Dynamic Host Configuration Protocol

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
