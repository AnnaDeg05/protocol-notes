# UDP
*User Datagram Protocol*

> Раздел: Транспорт и сеть

## Суть
UDP sends data in independent packets called datagrams, with no connection, no acknowledgements and no resends. That keeps it fast and light: right for voice, video, games and DNS, where a late answer is worse than a missing one.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Transport (Layer 4) |
| Connection | None |
| Reliability | None (no ACKs, no resends) |
| Ordering | Not guaranteed |
| Header | 8 bytes |
| Defined in | RFC 768 |

## Как это работает (шаги)
1. **Send right away** — No handshake, data goes first
2. **A stream of datagrams** — One every 20 ms, each on its own
3. **Lost on the way** — Nobody resends it
4. **Replies come back** — The other voice comes back
5. **The app decides** — Reliability is up to the app

## Связано с
- [IP](ip.md) — Internet Protocol
- [TCP](tcp.md) — Transmission Control Protocol
- [QUIC](quic.md) — HTTP/3 over QUIC
- [DNS](../03-naming-config/dns.md) — Domain Name System
- [SIP](../06-realtime-media/sip.md) — Session Initiation Protocol
- [WebRTC](../06-realtime-media/webrtc.md) — Web Real-Time Communication

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
