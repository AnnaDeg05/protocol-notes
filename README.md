# Protocol Notes — конспект по сетевым протоколам

Структурированный конспект по материалам интерактивного учебника [Protocol Explorer](https://protocol-explorer-alpha.vercel.app/) (автор: Dilum Sanjaya). Все 39 протоколов разбиты на тематические разделы; в каждой заметке — суть, ключевые параметры, шаги обмена и ссылки на связанные протоколы.

## Как пользоваться
- Читайте на GitHub: ссылки между заметками кликабельны.
- [Карта связей](relations.md) — схема и таблица зависимостей.
- [Модель OSI](docs/00-osi-model.md) — где какой протокол живёт.
- [Глоссарий](glossary.md) — основные термины.
- Сайт: `pip install mkdocs-material && mkdocs serve`.

## Оглавление

### Веб и прокси
- [HTTP](docs/01-web/http.md) — Hypertext Transfer Protocol
- [HTTPS](docs/01-web/https.md) — HTTP Secure
- [WebSocket](docs/01-web/websocket.md) — The WebSocket Protocol
- [HTTP Proxy](docs/01-web/http-proxy.md) — Forward proxy, and CONNECT for HTTPS
- [Reverse Proxy](docs/01-web/reverse-proxy.md) — TLS (SSL) offloading

### Транспорт и сеть
- [QUIC](docs/02-transport-network/quic.md) — HTTP/3 over QUIC
- [TCP](docs/02-transport-network/tcp.md) — Transmission Control Protocol
- [UDP](docs/02-transport-network/udp.md) — User Datagram Protocol
- [IP](docs/02-transport-network/ip.md) — Internet Protocol
- [BGP](docs/02-transport-network/bgp.md) — Border Gateway Protocol
- [IPv6](docs/02-transport-network/ipv6.md) — IPv6: SLAAC and neighbour discovery
- [ICMP](docs/02-transport-network/icmp.md) — Internet Control Message Protocol
- [IGMP](docs/02-transport-network/igmp.md) — Internet Group Management Protocol

### Имена, адреса, время
- [DNS](docs/03-naming-config/dns.md) — Domain Name System
- [DNS over HTTPS](docs/03-naming-config/doh.md) — DNS queries inside HTTPS
- [DNSSEC](docs/03-naming-config/dnssec.md) — DNS Security Extensions
- [DHCP](docs/03-naming-config/dhcp.md) — Dynamic Host Configuration Protocol
- [NTP](docs/03-naming-config/ntp.md) — Network Time Protocol

### Канальный уровень и Wi-Fi
- [Ethernet](docs/04-link-wifi/ethernet.md) — Ethernet and Switches
- [PPPoE](docs/04-link-wifi/pppoe.md) — Point-to-Point Protocol over Ethernet
- [Wi-Fi](docs/04-link-wifi/wifi.md) — Wi-Fi (802.11) with WPA2
- [WPA3](docs/04-link-wifi/wpa3.md) — Wi-Fi Protected Access 3
- [RADIUS](docs/04-link-wifi/radius.md) — RADIUS and 802.1X (Enterprise Wi-Fi)
- [Captive Portal](docs/04-link-wifi/captive-portal.md) — Wi-Fi login pages

### Почта, файлы, удалённый доступ
- [SMTP](docs/05-mail-files-remote/smtp.md) — Simple Mail Transfer Protocol
- [POP3](docs/05-mail-files-remote/pop3.md) — Post Office Protocol, version 3
- [IMAP](docs/05-mail-files-remote/imap.md) — Internet Message Access Protocol
- [FTP](docs/05-mail-files-remote/ftp.md) — File Transfer Protocol
- [SMB](docs/05-mail-files-remote/smb.md) — Server Message Block (SMB 3)
- [SSH](docs/05-mail-files-remote/ssh.md) — Secure Shell

### Звонки и видео
- [WebRTC](docs/06-realtime-media/webrtc.md) — Web Real-Time Communication
- [SIP](docs/06-realtime-media/sip.md) — Session Initiation Protocol
- [RTSP](docs/06-realtime-media/rtsp.md) — Real Time Streaming Protocol
- [RTMP](docs/06-realtime-media/rtmp.md) — Real-Time Messaging Protocol

### Шифрование и туннели
- [TLS/SSL](docs/07-security-tunnels/tls.md) — Transport Layer Security
- [SOCKS5](docs/07-security-tunnels/socks5.md) — Socket Secure, version 5
- [WireGuard](docs/07-security-tunnels/wireguard.md) — A modern VPN
- [IPsec](docs/07-security-tunnels/ipsec.md) — IP Security

### Промышленные сети
- [Modbus](docs/08-industrial/modbus.md) — Modbus/TCP, for industrial control
