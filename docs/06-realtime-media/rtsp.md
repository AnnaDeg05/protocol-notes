# RTSP
*Real Time Streaming Protocol*

> Раздел: Звонки и видео

## Суть
RTSP is how video players, recorders and security apps get live video from IP cameras. It works like a remote control: the player asks what the camera offers, sets up a stream, and says PLAY and later TEARDOWN, in text messages much like HTTP. The video itself flows separately as RTP.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Port | TCP 554 |
| Controls | SETUP, PLAY, TEARDOWN |
| Video | RTP, described by SDP |
| Codec in example | H.264 |
| Defined in | RFC 2326 (2.0: RFC 7826) |

## Как это работает (шаги)
1. **What can you do?** — OPTIONS over a TCP connection
2. **Describe the stream** — SDP says what the video is
3. **Set up** — Agree on ports for the video
4. **Play** — The remote control's PLAY button
5. **Video arrives** — A key frame in RTP packets
6. **Stop** — TEARDOWN ends the session

## Связано с
- [TCP](../02-transport-network/tcp.md) — Transmission Control Protocol
- [UDP](../02-transport-network/udp.md) — User Datagram Protocol
- [HTTP](../01-web/http.md) — Hypertext Transfer Protocol
- [SIP](sip.md) — Session Initiation Protocol

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
