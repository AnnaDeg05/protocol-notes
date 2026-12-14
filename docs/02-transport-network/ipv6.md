# IPv6
*IPv6: SLAAC and neighbour discovery*

> Раздел: Транспорт и сеть

## Суть
IPv6 addresses are 128 bits long. A device can usually set itself up with no DHCP server: it makes a link-local address, asks for a router, and builds its global address from the prefix the router advertises (SLAAC). Neighbour discovery, part of ICMPv6, finds MAC addresses and does the work ARP does for IPv4.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Network (Layer 3) |
| Address | 128 bits |
| Addressing | SLAAC: no server needed |
| Replaces ARP | Neighbour discovery |
| DHCPv6 | Optional |
| Defined in | RFC 8200, 4861, 4862 |

## Как это работает (шаги)
1. **Link-local first** — Made by the laptop itself
2. **Any routers?** — A Router Solicitation
3. **Router answers** — Prefix, MTU and DNS in one message
4. **A global address** — Prefix + interface ID
5. **Neighbour lookup** — Who has this address? (ARP's job)
6. **Ready, no DHCP** — And no NAT either

## Связано с
- [IP](ip.md) — Internet Protocol
- [ICMP](icmp.md) — Internet Control Message Protocol
- [DHCP](../03-naming-config/dhcp.md) — Dynamic Host Configuration Protocol
- [Ethernet](../04-link-wifi/ethernet.md) — Ethernet and Switches

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
