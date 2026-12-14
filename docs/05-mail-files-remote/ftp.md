# FTP
*File Transfer Protocol*

> Раздел: Почта, файлы, удалённый доступ

## Суть
FTP moves files between a client and a server. It is unusual in using two TCP connections: one for commands and replies, and a fresh one for each file or listing. It dates from the early 1970s and sends everything, passwords included, as plain text.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Ports | 21 control, data varies |
| Connections | Control + one per transfer |
| Encryption | None (plain text) |
| Safer options | SFTP, or FTPS (FTP + TLS) |
| Defined in | RFC 959 |

## Как это работает (шаги)
1. **Control connection** — Port 21, plain text
2. **Log in** — USER and PASS, readable by anyone
3. **Passive mode** — The server names a data port
4. **Data connection** — A second TCP connection
5. **The file arrives** — Closing the connection ends it
6. **Quit** — Close the control connection

## Связано с
- [TCP](../02-transport-network/tcp.md) — Transmission Control Protocol
- [SSH](ssh.md) — Secure Shell
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security
- [SMB](smb.md) — Server Message Block (SMB 3)

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
