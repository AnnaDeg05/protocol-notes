# DNS
*Domain Name System*

> Раздел: Имена, адреса, время

## Суть
DNS turns names like www.example.com into the IP addresses computers use to reach each other. No single server knows every name: the system is a hierarchy of servers, and answers are cached along the way so most lookups never have to go far.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Port | 53, UDP (TCP if large) |
| Turns | Names into IP addresses |
| Hierarchy | Root -> TLD -> authoritative |
| Caching | For each record's TTL |
| Defined in | RFC 1034, RFC 1035 |

## Как это работает (шаги)
1. **Ask the resolver** — The laptop hands the question off
2. **Root server** — Points the way to .com
3. **.com TLD server** — Points the way to example.com
4. **Authoritative server** — Gives the actual answer
5. **Answer & cache** — The laptop gets its address

## Связано с
- [UDP](../02-transport-network/udp.md) — User Datagram Protocol
- [DNS over HTTPS](doh.md) — DNS queries inside HTTPS
- [DNSSEC](dnssec.md) — DNS Security Extensions
- [DHCP](dhcp.md) — Dynamic Host Configuration Protocol
- [HTTP](../01-web/http.md) — Hypertext Transfer Protocol
- [SMTP](../05-mail-files-remote/smtp.md) — Simple Mail Transfer Protocol

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
