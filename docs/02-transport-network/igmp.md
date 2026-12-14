# IGMP
*Internet Group Management Protocol*

> Раздел: Транспорт и сеть

## Суть
Multicast sends one stream to a group address, and the network copies it only where it's wanted: it's how internet providers deliver live TV channels. IGMP is how a device tells its router which groups it wants. Switches listen in (IGMP snooping), so each stream reaches only the ports that asked for it.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Network (Layer 3) |
| Carried in | IP protocol 2 |
| Groups | 224.0.0.0 to 239.255.255.255 |
| Messages | Report, Query, Leave |
| Version in example | IGMPv2 |
| Defined in | RFC 2236 (v3: RFC 3376) |

## Как это работает (шаги)
1. **Pick a channel** — The TV box joins a group
2. **Ask the provider** — The router joins for the home
3. **The channel flows** — Sent only where it was asked for
4. **A second screen** — The laptop tunes in too
5. **Still watching?** — The router checks regularly
6. **Leave** — The laptop stops watching

## Связано с
- [IP](ip.md) — Internet Protocol
- [Ethernet](../04-link-wifi/ethernet.md) — Ethernet and Switches
- [UDP](udp.md) — User Datagram Protocol

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
