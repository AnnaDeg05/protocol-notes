# IPsec
*IP Security*

> Раздел: Шифрование и туннели

## Суть
IPsec protects IP packets themselves. IKEv2 sets things up: the two sides agree on algorithms, make keys and prove who they are with certificates or other credentials. Then ESP carries each packet encrypted inside another. IPsec links offices together and brings laptops into company networks, and it is built into most operating systems and firewalls.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Network (Layer 3) |
| Setup | IKEv2, UDP 500 |
| Behind NAT | UDP 4500 |
| Data | ESP (IP protocol 50) |
| Identity | Certificates, EAP, keys |
| Defined in | RFC 7296, RFC 4303 |

## Как это работает (шаги)
1. **IKE_SA_INIT** — Agree on algorithms, swap keys
2. **A NAT in the way** — So everything moves to port 4500
3. **IKE_AUTH** — Prove who you are, encrypted
4. **Into the tunnel** — The whole packet, encrypted
5. **Out and back** — Through the gateway and home again
6. **Which VPN?** — IPsec or WireGuard

## Связано с
- [IP](../02-transport-network/ip.md) — Internet Protocol
- [UDP](../02-transport-network/udp.md) — User Datagram Protocol
- [WireGuard](wireguard.md) — A modern VPN
- [TLS/SSL](tls.md) — Transport Layer Security

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
