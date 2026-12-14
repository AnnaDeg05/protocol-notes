# WebRTC
*Web Real-Time Communication*

> Раздел: Звонки и видео

## Суть
WebRTC lets two browsers call each other, with audio, video and data going straight between them, not through a server. A server only introduces them (signalling); they find a way through both home routers with ICE and STUN, encrypt with DTLS, and send the media over UDP as SRTP.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Media over | UDP (SRTP) |
| Setup | SDP, ICE, STUN, DTLS |
| Encryption | Always on |
| Works in | Every major browser |
| Defined in | W3C, RFC 8825 and others |

## Как это работает (шаги)
1. **Join the call** — Through a signalling server
2. **Public address?** — Ask a STUN server
3. **The offer** — An SDP description, via the server
4. **The answer** — The other browser replies
5. **Punch through** — Checks straight to each other
6. **DTLS handshake** — Keys for the media
7. **Media flows** — Audio and video, direct
8. **Peer to peer** — And when it can't be

## Связано с
- [UDP](../02-transport-network/udp.md) — User Datagram Protocol
- [SIP](sip.md) — Session Initiation Protocol
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security
- [WebSocket](../01-web/websocket.md) — The WebSocket Protocol

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
