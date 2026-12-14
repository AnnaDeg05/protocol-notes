# NTP
*Network Time Protocol*

> Раздел: Имена, адреса, время

## Суть
Computer clocks drift by seconds a week, and a lot depends on them: certificates have dates, logins and payments expire, logs from different machines must line up. NTP sets a clock from a time server. One small request and answer carry four timestamps, enough to work out how far off the clock is and how long the network took.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Port | UDP 123 |
| Message | 48 bytes |
| Timestamps | 4: T1 to T4 |
| Accuracy | A few milliseconds online |
| Defined in | RFC 5905 |

## Как это работает (шаги)
1. **Clocks drift** — The laptop's clock is a little slow
2. **Ask for the time** — T1: when the request leaves
3. **The answer** — T2 and T3 from the server, T4 on arrival
4. **The offset** — Four times, two answers
5. **Ease it in** — No jumps backwards

## Связано с
- [UDP](../02-transport-network/udp.md) — User Datagram Protocol
- [IP](../02-transport-network/ip.md) — Internet Protocol
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
