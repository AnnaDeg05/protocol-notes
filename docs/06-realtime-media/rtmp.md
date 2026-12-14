# RTMP
*Real-Time Messaging Protocol*

> Раздел: Звонки и видео

## Суть
RTMP is how most streamers send live video to a platform: OBS and other apps push it to an ingest server, which turns it into streams for viewers. Made for Flash, it outlived Flash as the way to upload. Everything shares one TCP connection: commands, audio and video, cut into chunks.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Port | TCP 1935 |
| Carries | H.264 video, AAC audio |
| Commands | Encoded in AMF0 |
| Secure version | RTMPS, over TLS |
| Defined in | Adobe specification (2012) |

## Как это работает (шаги)
1. **Handshake** — TCP, then RTMP's own
2. **Connect** — To the server's live app
3. **Make a stream** — createStream returns stream 1
4. **Publish** — The stream key goes live
5. **Video and sound** — Metadata, settings, then frames
6. **Stop streaming** — FCUnpublish and deleteStream

## Связано с
- [TCP](../02-transport-network/tcp.md) — Transmission Control Protocol
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security
- [RTSP](rtsp.md) — Real Time Streaming Protocol

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
