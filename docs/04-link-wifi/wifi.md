# Wi-Fi
*Wi-Fi (802.11) with WPA2*

> Раздел: Канальный уровень и Wi-Fi

## Суть
Wi-Fi carries a network over radio. Before a device can send anything, it has to find the network, join it and prove it knows the password. With WPA2-Personal that proof is the 4-way handshake: four short messages that turn the password into fresh encryption keys, without the password ever going over the air.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Data Link (Layer 2) |
| Standard | IEEE 802.11 |
| Security | WPA2: CCMP (AES) |
| Joining | Probe, authenticate, associate |
| Keys from | The 4-way handshake |
| Defined in | IEEE 802.11-2020 |

## Как это работает (шаги)
1. **Find the network** — A beacon, then a probe
2. **Join the network** — Two formalities: hello, then join
3. **Messages 1 and 2** — The 4-way handshake: nonces
4. **Messages 3 and 4** — The 4-way handshake: keys
5. **Encrypted now** — And what a listener could still do

## Связано с
- [WPA3](wpa3.md) — Wi-Fi Protected Access 3
- [RADIUS](radius.md) — RADIUS and 802.1X (Enterprise Wi-Fi)
- [Ethernet](ethernet.md) — Ethernet and Switches
- [Captive Portal](captive-portal.md) — Wi-Fi login pages
- [DHCP](../03-naming-config/dhcp.md) — Dynamic Host Configuration Protocol

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
