# ICMP
*Internet Control Message Protocol*

> Раздел: Транспорт и сеть

## Суть
ICMP is how the network reports back: a router says a packet's time ran out, a server says nothing is listening on a port. Tools like ping and traceroute are built from these messages. It travels inside IP but carries no application data.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Network (Layer 3) |
| Carried in | IP (protocol 1) |
| Messages | A type and a code |
| Tools | ping, tracert / traceroute |
| Often | Filtered by firewalls |
| Defined in | RFC 792 (IPv6: RFC 4443) |

## Как это работает (шаги)
1. **Ping** — Echo request
2. **Echo reply** — Round-trip time
3. **TTL 1** — The first router answers
4. **TTL 2** — The next router answers
5. **That's traceroute** — TTL 1, 2, 3 ... until it arrives
6. **Unreachable** — Nothing listening on that port

## Связано с
- [IP](ip.md) — Internet Protocol
- [IPv6](ipv6.md) — IPv6: SLAAC and neighbour discovery
- [UDP](udp.md) — User Datagram Protocol

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
