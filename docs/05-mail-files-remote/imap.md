# IMAP
*Internet Message Access Protocol*

> Раздел: Почта, файлы, удалённый доступ

## Суть
IMAP lets mail apps work with a mailbox that stays on the server. Folders, read and flagged marks and deletions are kept there, so a phone, a laptop and webmail all see the same mailbox. The server can also tell an app about new mail as it arrives.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Ports | 993 (TLS), 143 (STARTTLS) |
| Transport | TCP |
| Model | Mail stays on the server |
| Syncs | Folders and flags |
| Defined in | RFC 9051, RFC 3501 |

## Как это работает (шаги)
1. **Connect securely** — Port 993, TLS from the start
2. **Log in** — Commands carry tags
3. **Open the inbox** — SELECT a folder
4. **Read a message** — FETCH, and the \\Seen flag
5. **Wait for new mail** — IDLE: the server pushes

## Связано с
- [TCP](../02-transport-network/tcp.md) — Transmission Control Protocol
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security
- [POP3](pop3.md) — Post Office Protocol, version 3
- [SMTP](smtp.md) — Simple Mail Transfer Protocol

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
