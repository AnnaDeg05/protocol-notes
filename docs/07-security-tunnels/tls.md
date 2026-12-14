# TLS/SSL
*Transport Layer Security*

> Раздел: Шифрование и туннели

## Суть
TLS puts a secure channel on top of TCP. It proves the server's identity with a certificate, agrees on fresh keys, then encrypts and authenticates everything sent. HTTPS, secure email and many other protocols run inside it. SSL was the name of its predecessor.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Sits | Between TCP and the app |
| OSI layer | Often placed at 6 |
| Current | TLS 1.3 (RFC 8446) |
| Retired | SSL 2 and 3, TLS 1.0 and 1.1 |
| Proves | Server identity (certificate) |
| Port | The app's own (443, 993 ...) |

## Как это работает (шаги)
1. **Client Hello** — Everything the browser supports
2. **Server Hello** — Choices made, keys computed
3. **Certificate** — Who the server is, proven
4. **Finished** — One round trip, then data
5. **Encrypted data** — Records, tags and tickets
6. **Closing** — close_notify, then TCP

## Связано с
- [TCP](../02-transport-network/tcp.md) — Transmission Control Protocol
- [HTTPS](../01-web/https.md) — HTTP Secure
- [QUIC](../02-transport-network/quic.md) — HTTP/3 over QUIC
- [SMTP](../05-mail-files-remote/smtp.md) — Simple Mail Transfer Protocol
- [IMAP](../05-mail-files-remote/imap.md) — Internet Message Access Protocol
- [POP3](../05-mail-files-remote/pop3.md) — Post Office Protocol, version 3
- [Reverse Proxy](../01-web/reverse-proxy.md) — TLS (SSL) offloading

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
