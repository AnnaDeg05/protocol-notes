# HTTP Proxy
*Forward proxy, and CONNECT for HTTPS*

> Раздел: Веб и прокси

## Суть
A forward proxy fetches web pages on your behalf. Companies and schools use one to filter sites, keep copies of popular pages and log what goes out; the sites you visit see the proxy, not you. Plain HTTP passes through it in the clear. For HTTPS the browser asks the proxy for a tunnel, and the encrypted connection runs through it unread.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Common ports | 8080, 3128 |
| http:// pages | Fetched by the proxy |
| https:// pages | Tunnelled with CONNECT |
| Used for | Filtering, caching, logging |
| Defined in | RFC 9110 (CONNECT: section 9.3.6) |

## Как это работает (шаги)
1. **Proxy settings** — The browser sends everything there
2. **To the proxy** — TCP to port 8080
3. **The whole URL** — GET http://www.example.com/
4. **Proxy fetches it** — Its own connection to the server
5. **Page passed on** — The page, passed on
6. **HTTPS: CONNECT** — CONNECT www.example.com:443
7. **In the tunnel** — The proxy copies, unread

## Связано с
- [HTTP](http.md) — Hypertext Transfer Protocol
- [HTTPS](https.md) — HTTP Secure
- [SOCKS5](../07-security-tunnels/socks5.md) — Socket Secure, version 5
- [Reverse Proxy](reverse-proxy.md) — TLS (SSL) offloading
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
