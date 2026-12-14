# SIP
*Session Initiation Protocol*

> Раздел: Звонки и видео

## Суть
SIP sets up phone calls over the internet. A phone signs in with its provider's SIP server. To call someone it sends an INVITE; the other phone rings and answers, and the two agree on how to send the voice, which then flows as RTP. The messages are plain text, a lot like HTTP.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Port | UDP or TCP 5060 |
| Call setup | INVITE, 180, 200, ACK |
| Voice | RTP, described by SDP |
| Codec in example | G.711, 64 kbit/s |
| Defined in | RFC 3261 |

## Как это работает (шаги)
1. **Sign in** — The phone tells the server where it is
2. **Call Bob** — An INVITE, passed on by the server
3. **Ringing** — The answer retraces the route
4. **Answered** — 200 OK, then ACK
5. **Talking** — Voice flows as RTP
6. **Hang up** — BYE, and 200 OK

## Связано с
- [UDP](../02-transport-network/udp.md) — User Datagram Protocol
- [TCP](../02-transport-network/tcp.md) — Transmission Control Protocol
- [WebRTC](webrtc.md) — Web Real-Time Communication
- [HTTP](../01-web/http.md) — Hypertext Transfer Protocol

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
