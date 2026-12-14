# TCP
*Transmission Control Protocol*

> Раздел: Транспорт и сеть

## Суть
TCP turns the internet's best-effort packet delivery into a reliable, ordered stream of bytes. It numbers every byte, acknowledges what arrives, resends what goes missing, and paces the sender so neither the other side nor the network is overwhelmed.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Transport (Layer 4) |
| Connection | Three-way handshake |
| Reliability | Sequence numbers + ACKs |
| Recovery | Retransmission |
| Header | 20-60 bytes |
| Defined in | RFC 9293 |

## Как это работает (шаги)
1. **Open connection** — Three-way handshake
2. **Send data** — Every byte is numbered
3. **Two segments back** — One of them is lost
4. **A gap is noticed** — Duplicate ACK with SACK
5. **Resend the gap** — Only the missing bytes
6. **Close connection** — Each side says goodbye

## Связано с
- [IP](ip.md) — Internet Protocol
- [UDP](udp.md) — User Datagram Protocol
- [QUIC](quic.md) — HTTP/3 over QUIC
- [HTTP](../01-web/http.md) — Hypertext Transfer Protocol
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
