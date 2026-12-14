# HTTPS
*HTTP Secure*

> Раздел: Веб и прокси

## Суть
HTTPS is HTTP sent through an encrypted TLS connection. TLS proves the server is who it claims to be with a certificate, agrees on fresh encryption keys, and then protects every request and response from being read or changed on the way.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (HTTP over TLS) |
| Default port | 443 |
| Transport | TCP |
| Security | TLS 1.3 (1.2 still common) |
| Proves | Server identity (certificate) |
| Defined in | RFC 9110, RFC 8446 |

## Как это работает (шаги)
1. **Secure request** — Browser asks for https://
2. **DNS lookup** — Same lookup as HTTP, not encrypted
3. **TCP handshake** — Opens a connection to port 443
4. **TLS handshake** — Agrees on keys, checks the certificate
5. **Encrypted exchange** — HTTP inside TLS records
6. **Page rendering** — Browser shows the padlock

## Связано с
- [HTTP](http.md) — Hypertext Transfer Protocol
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security
- [TCP](../02-transport-network/tcp.md) — Transmission Control Protocol
- [DNS](../03-naming-config/dns.md) — Domain Name System
- [DNS over HTTPS](../03-naming-config/doh.md) — DNS queries inside HTTPS

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
