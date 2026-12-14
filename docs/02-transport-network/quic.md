# QUIC
*HTTP/3 over QUIC*

> Раздел: Транспорт и сеть

## Суть
QUIC is a newer transport that runs over UDP and has TLS 1.3 built in. Its first packets do the transport and the encryption handshakes together, so a page request can leave after one round trip. It carries many streams at once, so one lost packet doesn't hold up the rest, and it survives a change of network. HTTP/3 is HTTP running over QUIC.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Transport (Layer 4) |
| Runs over | UDP, port 443 |
| Encryption | TLS 1.3, always |
| Handshake | 1 round trip (0 when returning) |
| Streams | Many, independent |
| Defined in | RFC 9000, RFC 9114 |

## Как это работает (шаги)
1. **Choosing HTTP/3** — An earlier visit said it can
2. **Initial packets** — The Client Hello, straight away
3. **Server Hello** — Then the certificate, encrypted
4. **Finished + GET** — The request, one round trip in
5. **The response** — On its own stream
6. **New network** — Known by ID, not by address

## Связано с
- [UDP](udp.md) — User Datagram Protocol
- [TCP](tcp.md) — Transmission Control Protocol
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security
- [HTTP](../01-web/http.md) — Hypertext Transfer Protocol
- [HTTPS](../01-web/https.md) — HTTP Secure

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
