# POP3
*Post Office Protocol, version 3*

> Раздел: Почта, файлы, удалённый доступ

## Суть
POP3 lets a mail app download messages from a mailbox on a server. It was designed for one device that fetches mail and then removes it from the server. Commands are short words, and every reply starts with +OK or -ERR.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Ports | 995 (TLS), 110 (STLS) |
| Transport | TCP |
| Model | Download, then delete |
| Replies | +OK or -ERR |
| Defined in | RFC 1939 |

## Как это работает (шаги)
1. **Connect securely** — Port 995, TLS from the start
2. **Log in** — USER, then PASS
3. **Check the mailbox** — STAT and LIST
4. **Download** — RETR 1
5. **Delete & quit** — Deleted only at QUIT

## Связано с
- [TCP](../02-transport-network/tcp.md) — Transmission Control Protocol
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security
- [IMAP](imap.md) — Internet Message Access Protocol
- [SMTP](smtp.md) — Simple Mail Transfer Protocol

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
