# SMB
*Server Message Block (SMB 3)*

> Раздел: Почта, файлы, удалённый доступ

## Суть
SMB is how Windows shares files and printers: a mapped network drive, a NAS at home. macOS and Linux speak it too. Over one TCP connection to port 445 the client agrees on a version, logs in and connects to a share, then opens, reads, writes and closes files with numbered requests.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Port | TCP 445 |
| Version | SMB 3.1.1 |
| Login | NTLM or Kerberos |
| Protection | Signing, optional encryption |
| Defined in | MS-SMB2 (Microsoft) |

## Как это работает (шаги)
1. **Port 445** — A TCP connection to the NAS
2. **Negotiate** — Agree on a version
3. **NTLM challenge** — The NAS sends a random number
4. **NTLM response** — Proof, not the password
5. **Connect a share** — The Documents share
6. **Open the file** — With CREATE
7. **Read it** — The whole file in one request
8. **Close the file** — And keep 445 at home

## Связано с
- [TCP](../02-transport-network/tcp.md) — Transmission Control Protocol
- [FTP](ftp.md) — File Transfer Protocol
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
