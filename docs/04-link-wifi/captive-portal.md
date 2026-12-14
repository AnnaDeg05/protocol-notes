# Captive Portal
*Wi-Fi login pages*

> Раздел: Канальный уровень и Wi-Fi

## Суть
Hotels, cafes, airports and trains often put a login page in front of their Wi-Fi. Until you accept the terms (or pay), the router lets nothing out to the internet. It catches your device's first plain HTTP request and answers it with a redirect to its own page; your device notices because a test page it knows comes back wrong.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Where | Hotels, cafes, airports |
| How | Catches plain HTTP requests |
| Noticed by | Your system's test page |
| Logging in | Lets your MAC address through |
| Newer way | DHCP option 114 (RFC 8910) |
| Described in | RFC 8952 |

## Как это работает (шаги)
1. **Joined, offline** — An address, but no way out
2. **Internet check** — Windows checks a test page
3. **Redirected** — The wrong answer gives it away
4. **The login page** — Served by the router itself
5. **Accept the terms** — The router lets the laptop out
6. **Online** — The same check, now real

## Связано с
- [HTTP](../01-web/http.md) — Hypertext Transfer Protocol
- [DHCP](../03-naming-config/dhcp.md) — Dynamic Host Configuration Protocol
- [Wi-Fi](wifi.md) — Wi-Fi (802.11) with WPA2
- [DNS](../03-naming-config/dns.md) — Domain Name System

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
