# SOCKS5
*Socket Secure, version 5*

> Раздел: Шифрование и туннели

## Суть
SOCKS is a general-purpose proxy. Where an HTTP proxy understands web requests, a SOCKS proxy simply opens a connection on your behalf and copies the bytes, whatever the protocol: web, email, games, SSH. Apps use it to reach a network through one gateway, or to hide their own address; ssh -D and Tor both offer one.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Session (Layer 5) |
| Port | 1080 |
| Carries | Any TCP, and UDP |
| Logins | None, or user and password |
| Offered by | ssh -D, Tor, proxy servers |
| Defined in | RFC 1928, RFC 1929 |

## Как это работает (шаги)
1. **To the proxy** — TCP to port 1080
2. **Greeting** — Version 5, and how to log in
3. **Where to?** — Connect to www.example.com:443
4. **In the tunnel** — Copied both ways, unread

## Связано с
- [HTTP Proxy](../01-web/http-proxy.md) — Forward proxy, and CONNECT for HTTPS
- [SSH](../05-mail-files-remote/ssh.md) — Secure Shell
- [TCP](../02-transport-network/tcp.md) — Transmission Control Protocol
- [WireGuard](wireguard.md) — A modern VPN

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
