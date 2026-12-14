# WireGuard
*A modern VPN*

> Раздел: Шифрование и туннели

## Суть
A VPN carries your traffic inside an encrypted tunnel to a VPN server, which sends it on to the internet. On a cafe's Wi-Fi, others see only encrypted packets going to the VPN server; websites see the VPN server's address instead of yours. WireGuard is a modern VPN: a small amount of code, one fixed set of modern algorithms and a handshake of two messages.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Network (Layer 3) |
| Transport | UDP (51820 by default) |
| Handshake | 2 messages, 1 round trip |
| Crypto | Curve25519, ChaCha20-Poly1305 |
| Identity | Public keys, like SSH |
| Defined in | The WireGuard whitepaper |

## Как это работает (шаги)
1. **Set up once** — Keys, not passwords
2. **Handshake** — Two messages, one round trip
3. **Into the tunnel** — A packet inside a packet
4. **Out to the web** — Decrypted, then sent on
5. **The way back** — Sealed again, for the laptop
6. **Keeping it open** — A keepalive, and new keys

## Связано с
- [UDP](../02-transport-network/udp.md) — User Datagram Protocol
- [IP](../02-transport-network/ip.md) — Internet Protocol
- [IPsec](ipsec.md) — IP Security
- [SSH](../05-mail-files-remote/ssh.md) — Secure Shell
- [SOCKS5](socks5.md) — Socket Secure, version 5

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
