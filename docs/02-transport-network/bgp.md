# BGP
*Border Gateway Protocol*

> Раздел: Транспорт и сеть

## Суть
The internet is a network of networks, each with its own AS number. BGP is how their border routers tell each other which addresses they can reach. Every router passes on what it learns with its own number added, so each network builds its own map of the paths to every address on the internet.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Port | TCP 179 |
| Between | Networks (ASes) |
| Table | About a million IPv4 routes |
| Path choice | Policy, then shortest |
| Defined in | RFC 4271 |

## Как это работает (шаги)
1. **Many networks** — Each with its own number
2. **Open a session** — TCP to port 179
3. **Say hello** — OPEN, then KEEPALIVE
4. **Announce a route** — The hosting network: "I have these"
5. **Passed on** — Each network adds its number
6. **Follow the route** — Packets go where BGP said
7. **Withdrawn** — Routes can be taken back
8. **Trust problems** — BGP believes its neighbours

## Связано с
- [IP](ip.md) — Internet Protocol
- [TCP](tcp.md) — Transmission Control Protocol
- [IPv6](ipv6.md) — IPv6: SLAAC and neighbour discovery

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
