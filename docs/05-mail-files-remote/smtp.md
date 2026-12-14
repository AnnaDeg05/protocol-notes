# SMTP
*Simple Mail Transfer Protocol*

> Раздел: Почта, файлы, удалённый доступ

## Суть
SMTP moves email: from your mail app to your provider's server, and from that server to the recipient's. It is a conversation of short text commands, each answered with a three-digit reply code. Reading mail is a different job, done with IMAP or POP3.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Ports | 465/587 submit, 25 relay |
| Transport | TCP, usually with TLS |
| Commands | EHLO, MAIL, RCPT, DATA |
| Replies | 2xx ok, 3xx go on, 4/5xx error |
| Defined in | RFC 5321, RFC 6409 |

## Как это работает (шаги)
1. **Connect securely** — Port 465, TLS from the start
2. **Greeting & login** — EHLO, then AUTH
3. **Send the message** — Envelope, then content
4. **Find Bob's server** — An MX lookup in DNS
5. **Server to server** — Port 25, upgraded with STARTTLS
6. **Deliver** — The same transaction again

## Связано с
- [TCP](../02-transport-network/tcp.md) — Transmission Control Protocol
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security
- [DNS](../03-naming-config/dns.md) — Domain Name System
- [IMAP](imap.md) — Internet Message Access Protocol
- [POP3](pop3.md) — Post Office Protocol, version 3

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
