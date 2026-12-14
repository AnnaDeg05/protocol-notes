# WebSocket
*The WebSocket Protocol*

> Раздел: Веб и прокси

## Суть
A WebSocket keeps one connection open between a web page and a server, so either side can send a message at any moment: chat, live scores, games, shared documents. It starts as an ordinary HTTP request asking to upgrade; after that, messages travel in small frames with a header of just a few bytes.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Ports | 80 (ws://), 443 (wss://) |
| Starts as | An HTTP request (Upgrade) |
| Then | Frames both ways, any time |
| Frame header | 2-14 bytes |
| Defined in | RFC 6455 |

## Как это работает (шаги)
1. **TCP connection** — TCP to the server, as for HTTP
2. **Ask to upgrade** — An HTTP request with Upgrade: websocket
3. **Switch protocols** — 101: from now on, WebSocket
4. **Live updates** — Small frames, from either side
5. **Keeping it alive** — Ping and pong
6. **Closing** — A close frame each way

## Связано с
- [HTTP](http.md) — Hypertext Transfer Protocol
- [TCP](../02-transport-network/tcp.md) — Transmission Control Protocol
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
