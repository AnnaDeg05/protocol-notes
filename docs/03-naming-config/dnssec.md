# DNSSEC
*DNS Security Extensions*

> Раздел: Имена, адреса, время

## Суть
Plain DNS answers can be forged. DNSSEC lets a resolver check that an answer really comes from the domain's owner. Every set of records is signed; each zone's key is vouched for by its parent, up to the root, whose key resolvers have built in. DNSSEC proves answers are genuine; it doesn't hide them.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Adds records | RRSIG, DNSKEY, DS |
| Checked by | The resolver |
| Trust anchor | The root's key (built in) |
| Hides queries | No (that's DoH) |
| Defined in | RFC 4033, 4034, 4035 |

## Как это работает (шаги)
1. **Ask as usual** — The laptop's question doesn't change
2. **Signed answer** — An RRSIG comes with the A record
3. **The zone's keys** — DNSKEY records, signed too
4. **Vouched by .com** — The parent's DS record
5. **Up to the root** — Where the chain ends
6. **A checked answer** — With the AD flag

## Связано с
- [DNS](dns.md) — Domain Name System
- [DNS over HTTPS](doh.md) — DNS queries inside HTTPS
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
