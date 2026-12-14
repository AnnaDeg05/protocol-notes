# DNS over HTTPS
*DNS queries inside HTTPS*

> Раздел: Имена, адреса, время

## Суть
Ordinary DNS travels in the clear: anyone on the same Wi-Fi, and your internet provider, can read every name you look up and even change the answers. DNS over HTTPS (DoH) sends the same DNS messages inside an encrypted HTTPS connection to the resolver, so on the way they look like any other web traffic.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Port | 443 (HTTPS) |
| Carries | Ordinary DNS messages |
| Hides | Which names you look up |
| Similar | DNS over TLS (port 853) |
| Defined in | RFC 8484 |

## Как это работает (шаги)
1. **Plain DNS** — Readable by anyone on the way
2. **An HTTPS link** — TCP and TLS to dns.google
3. **Sealed question** — A DNS message in an HTTP request
4. **Sealed answer** — The DNS answer in an HTTP response
5. **What still shows** — Hidden on the way, not from the resolver

## Связано с
- [DNS](dns.md) — Domain Name System
- [HTTPS](../01-web/https.md) — HTTP Secure
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security
- [DNSSEC](dnssec.md) — DNS Security Extensions

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
