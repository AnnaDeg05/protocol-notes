# HTTP
*Hypertext Transfer Protocol*

> Раздел: Веб и прокси

## Суть
HTTP is the protocol of the web: a client asks for a resource, such as an HTML page, and the server answers with a status code, headers and usually a body. Every exchange is one request and one response, written as readable text in HTTP/1.1.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Default port | 80 (HTTPS: 443) |
| Transport | TCP |
| Data format | Text (headers + optional body) |
| Common methods | GET, POST, PUT, DELETE, HEAD |
| Defined in | RFC 9110, RFC 9112 |

## Как это работает (шаги)
1. **Client request** — Browser prepares the request
2. **DNS resolution** — Finds the server's IP address
3. **TCP connection** — Establishes a reliable link
4. **HTTP exchange** — Request and response messages
5. **Page rendering** — Browser displays the content

## Связано с
- [DNS](../03-naming-config/dns.md) — Domain Name System
- [TCP](../02-transport-network/tcp.md) — Transmission Control Protocol
- [HTTPS](https.md) — HTTP Secure
- [WebSocket](websocket.md) — The WebSocket Protocol
- [HTTP Proxy](http-proxy.md) — Forward proxy, and CONNECT for HTTPS
- [QUIC](../02-transport-network/quic.md) — HTTP/3 over QUIC

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
