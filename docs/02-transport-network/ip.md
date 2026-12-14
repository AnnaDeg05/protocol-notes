# IP
*Internet Protocol*

> Раздел: Транспорт и сеть

## Суть
IP gives every device an address and moves packets from network to network. Each router looks only at the destination address to choose the next hop. IP is best effort: it doesn't promise delivery or order. TCP adds those on top.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Network (Layer 3) |
| Address | 32 bits (IPv4), 128 (IPv6) |
| Header | 20-60 bytes (IPv4) |
| TTL | Lowered by 1 at each router |
| Delivery | Best effort |
| Defined in | RFC 791, RFC 8200 (IPv6) |

## Как это работает (шаги)
1. **Local or not?** — Compare the address with the subnet
2. **Find the router** — ARP turns an IP into a MAC
3. **Send the packet** — Addresses, TTL and protocol
4. **NAT, then hop by hop** — The router rewrites and forwards
5. **The reply comes back** — NAT translates it for the laptop

## Связано с
- [IPv6](ipv6.md) — IPv6: SLAAC and neighbour discovery
- [ICMP](icmp.md) — Internet Control Message Protocol
- [BGP](bgp.md) — Border Gateway Protocol
- [TCP](tcp.md) — Transmission Control Protocol
- [UDP](udp.md) — User Datagram Protocol
- [Ethernet](../04-link-wifi/ethernet.md) — Ethernet and Switches
- [DHCP](../03-naming-config/dhcp.md) — Dynamic Host Configuration Protocol

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
