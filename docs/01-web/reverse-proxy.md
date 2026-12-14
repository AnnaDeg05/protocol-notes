# Reverse Proxy
*TLS (SSL) offloading*

> Раздел: Веб и прокси

## Суть
A reverse proxy stands in front of a website's servers: visitors connect to it, and it passes their requests on to an app server behind it. It can spread the load over many servers, keep copies of pages and turn away attacks. Often it also does the TLS work, decrypting HTTPS at the edge so the servers behind it speak plain HTTP (TLS offloading).

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Visitors reach | The proxy, never the app |
| TLS ends | At the proxy (offloading) |
| Inside | Plain HTTP (or TLS again) |
| Adds | X-Forwarded-For, -Proto |
| Examples | nginx, HAProxy, cloud load balancers |

## Как это работает (шаги)
1. **The front door** — The proxy holds the certificate
2. **TLS ends here** — Offloading: the proxy does the TLS work
3. **In the clear** — Passed on to the app server
4. **The app answers** — In plain HTTP too
5. **Encrypted again** — An ordinary HTTPS answer
6. **Three options** — Offload, re-encrypt or pass through

## Связано с
- [HTTPS](https.md) — HTTP Secure
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security
- [HTTP](http.md) — Hypertext Transfer Protocol
- [HTTP Proxy](http-proxy.md) — Forward proxy, and CONNECT for HTTPS

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
