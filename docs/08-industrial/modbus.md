# Modbus
*Modbus/TCP, for industrial control*

> Раздел: Промышленные сети

## Суть
Modbus is one of the oldest and most widely used protocols in industrial control (OT): PLCs, sensors, motor drives and meters in factories, water works and buildings speak it. A client reads and writes numbered registers and coils on a device. Modbus/TCP carries the same small messages over TCP port 502, with no login and no encryption.

## Ключевые параметры
| Параметр | Значение |
|---|---|
| Layer | Application (Layer 7) |
| Port | TCP 502 |
| Since | 1979, by Modicon |
| Data | 16-bit registers, on/off coils |
| Security | None built in |
| Defined in | Modbus.org specifications |

## Как это работает (шаги)
1. **Port 502** — A TCP connection to the PLC
2. **Read registers** — Function 3: four numbers
3. **Write a setpoint** — Function 6: one register
4. **Start a pump** — Function 5: a coil
5. **An exception** — No such register
6. **No security** — Anyone who can reach it

## Связано с
- [TCP](../02-transport-network/tcp.md) — Transmission Control Protocol
- [IP](../02-transport-network/ip.md) — Internet Protocol
- [TLS/SSL](../07-security-tunnels/tls.md) — Transport Layer Security

[← К оглавлению](../../README.md) · [Карта связей](../../relations.md)
