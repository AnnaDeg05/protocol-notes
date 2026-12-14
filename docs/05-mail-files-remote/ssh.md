# SSH
*Secure Shell*

> Раздел: Почта, файлы, удалённый доступ

## Суть
SSH gives you an encrypted, authenticated connection to another computer, to run commands on it, copy files (SFTP, scp) or carry other connections. The server proves who it is with a host key; you prove who you are with a key pair or a password.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Port | 22 |
| Transport | TCP |
| Server proves | Host key (known_hosts) |
| You prove | Key pair or password |
| Defined in | RFC 4251-4254 |

## Как это работает (шаги)
1. **Say hello** — Versions, in plain text
2. **Agree on algorithms** — KEXINIT lists, first match wins
3. **Key exchange** — Shared keys, and a host key check
4. **Log in with a key** — Sign, don't send a secret
5. **Open a session** — Channels inside one connection
6. **Type a command** — Every key is a packet

## Связано с
- [TCP](../02-transport-network/tcp.md) — Transmission Control Protocol
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security
- [FTP](ftp.md) — File Transfer Protocol
- [SOCKS5](../07-security-tunnels/socks5.md) — Socket Secure, version 5

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
