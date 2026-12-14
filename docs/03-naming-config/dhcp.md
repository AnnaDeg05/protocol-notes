# DHCP
*Dynamic Host Configuration Protocol*

> Раздел: Имена, адреса, время

## Суть
DHCP hands a device everything it needs to use a network: an IP address, the subnet mask, the router to send traffic through and the DNS servers to ask. Addresses are leased for a set time and renewed while the device stays on the network.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Ports | UDP 67 (server), 68 (client) |
| Hands out | IP, mask, gateway, DNS |
| Exchange | Discover, Offer, Request, Ack |
| Lease | Renewed at half its time |
| Defined in | RFC 2131, RFC 2132 |

## Как это работает (шаги)
1. **No address yet** — The laptop joins the network
2. **Discover** — Shout to the whole network
3. **Offer** — The router proposes an address
4. **Request** — Accept, out loud
5. **Acknowledge** — The address is the laptop's
6. **Renew** — Halfway through the lease

## Связано с
- [UDP](../02-transport-network/udp.md) — User Datagram Protocol
- [IP](../02-transport-network/ip.md) — Internet Protocol
- [DNS](dns.md) — Domain Name System
- [IPv6](../02-transport-network/ipv6.md) — IPv6: SLAAC and neighbour discovery
- [Captive Portal](../04-link-wifi/captive-portal.md) — Wi-Fi login pages
- [Ethernet](../04-link-wifi/ethernet.md) — Ethernet and Switches

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
