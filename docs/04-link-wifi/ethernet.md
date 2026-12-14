# Ethernet
*Ethernet and Switches*

> Раздел: Канальный уровень и Wi-Fi

## Суть
Ethernet carries almost every wired network, and Wi-Fi access points pass their traffic on to it. Every network card has a 48-bit MAC address. A frame says which card it is for and which card sent it, and a switch delivers it: it learns which port each address is behind from the frames it sees, and sends each frame only where it needs to go.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Data Link (Layer 2) |
| Address | 48-bit MAC |
| Header | 14 bytes, plus a 4-byte FCS |
| Frame size | 64 to 1,518 bytes |
| Speeds | 10 Mb/s to 800 Gb/s |
| Defined in | IEEE 802.3 |

## Как это работает (шаги)
1. **Who has the NAS?** — A broadcast asks for a MAC address
2. **Learn, then flood** — The switch notes where the laptop is
3. **Only the NAS answers** — The reply goes to one port
4. **Port to port** — Frames go only where they must
5. **Off the network** — A frame for the router
6. **A new frame** — Every hop rewraps the packet

## Связано с
- [IP](../02-transport-network/ip.md) — Internet Protocol
- [Wi-Fi](wifi.md) — Wi-Fi (802.11) with WPA2
- [PPPoE](pppoe.md) — Point-to-Point Protocol over Ethernet
- [IGMP](../02-transport-network/igmp.md) — Internet Group Management Protocol
- [DHCP](../03-naming-config/dhcp.md) — Dynamic Host Configuration Protocol

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
