# Protocol Notes — конспект по сетевым протоколам

Структурированный конспект по материалам интерактивного учебника [Protocol Explorer](https://protocol-explorer-alpha.vercel.app/) (автор сайта: Dilum Sanjaya). Все 39 протоколов разбиты на тематические разделы. В каждой заметке есть суть, таблица ключевых параметров, шаги обмена и ссылки на связанные протоколы.

## Как пользоваться
- Читайте прямо на GitHub: ссылки между заметками кликабельны.
- [Карта связей](relations.md) — схема и таблица зависимостей между протоколами.
- [Модель OSI](docs/00-osi-model.md) — на каком уровне работает каждый протокол.
- [Глоссарий](glossary.md) — основные термины.

## Оглавление

### Веб и прокси
- [HTTP](docs/01-web/http.md) — Протокол передачи гипертекста (Hypertext Transfer Protocol)
- [HTTPS](docs/01-web/https.md) — Защищённый HTTP (HTTP Secure)
- [WebSocket](docs/01-web/websocket.md) — Протокол WebSocket
- [HTTP-прокси](docs/01-web/http-proxy.md) — Прямой прокси и CONNECT для HTTPS
- [Обратный прокси](docs/01-web/reverse-proxy.md) — Разгрузка TLS (SSL offloading)

### Транспорт и сеть
- [QUIC](docs/02-transport-network/quic.md) — HTTP/3 поверх QUIC
- [TCP](docs/02-transport-network/tcp.md) — Протокол управления передачей (Transmission Control Protocol)
- [UDP](docs/02-transport-network/udp.md) — Протокол пользовательских датаграмм (User Datagram Protocol)
- [IP](docs/02-transport-network/ip.md) — Интернет-протокол (Internet Protocol)
- [BGP](docs/02-transport-network/bgp.md) — Протокол граничного шлюза (Border Gateway Protocol)
- [IPv6](docs/02-transport-network/ipv6.md) — IPv6: SLAAC и обнаружение соседей
- [ICMP](docs/02-transport-network/icmp.md) — Протокол контрольных сообщений (Internet Control Message Protocol)
- [IGMP](docs/02-transport-network/igmp.md) — Протокол управления группами (Internet Group Management Protocol)

### Имена, адреса, время
- [DNS](docs/03-naming-config/dns.md) — Система доменных имён (Domain Name System)
- [DNS over HTTPS](docs/03-naming-config/doh.md) — DNS-запросы внутри HTTPS
- [DNSSEC](docs/03-naming-config/dnssec.md) — Расширения безопасности DNS (DNS Security Extensions)
- [DHCP](docs/03-naming-config/dhcp.md) — Протокол динамической настройки узла (Dynamic Host Configuration Protocol)
- [NTP](docs/03-naming-config/ntp.md) — Протокол сетевого времени (Network Time Protocol)

### Канальный уровень и Wi-Fi
- [Ethernet](docs/04-link-wifi/ethernet.md) — Ethernet и коммутаторы
- [PPPoE](docs/04-link-wifi/pppoe.md) — Протокол «точка-точка» поверх Ethernet (Point-to-Point Protocol over Ethernet)
- [Wi-Fi](docs/04-link-wifi/wifi.md) — Wi-Fi (802.11) с WPA2
- [WPA3](docs/04-link-wifi/wpa3.md) — Защищённый доступ Wi-Fi 3 (Wi-Fi Protected Access 3)
- [RADIUS](docs/04-link-wifi/radius.md) — RADIUS и 802.1X (корпоративный Wi-Fi)
- [Captive Portal](docs/04-link-wifi/captive-portal.md) — Страницы входа в Wi-Fi

### Почта, файлы, удалённый доступ
- [SMTP](docs/05-mail-files-remote/smtp.md) — Простой протокол передачи почты (Simple Mail Transfer Protocol)
- [POP3](docs/05-mail-files-remote/pop3.md) — Почтовый протокол, версия 3 (Post Office Protocol 3)
- [IMAP](docs/05-mail-files-remote/imap.md) — Протокол доступа к сообщениям (Internet Message Access Protocol)
- [FTP](docs/05-mail-files-remote/ftp.md) — Протокол передачи файлов (File Transfer Protocol)
- [SMB](docs/05-mail-files-remote/smb.md) — Блок серверных сообщений (Server Message Block, SMB 3)
- [SSH](docs/05-mail-files-remote/ssh.md) — Защищённая оболочка (Secure Shell)

### Звонки и видео
- [WebRTC](docs/06-realtime-media/webrtc.md) — Связь в реальном времени для браузеров (Web Real-Time Communication)
- [SIP](docs/06-realtime-media/sip.md) — Протокол инициирования сеансов (Session Initiation Protocol)
- [RTSP](docs/06-realtime-media/rtsp.md) — Потоковый протокол реального времени (Real Time Streaming Protocol)
- [RTMP](docs/06-realtime-media/rtmp.md) — Протокол обмена сообщениями в реальном времени (Real-Time Messaging Protocol)

### Шифрование и туннели
- [TLS/SSL](docs/07-security-tunnels/tls.md) — Защита транспортного уровня (Transport Layer Security)
- [SOCKS5](docs/07-security-tunnels/socks5.md) — Socket Secure, версия 5
- [WireGuard](docs/07-security-tunnels/wireguard.md) — Современный VPN
- [IPsec](docs/07-security-tunnels/ipsec.md) — Защита IP (IP Security)

### Промышленные сети
- [Modbus](docs/08-industrial/modbus.md) — Modbus/TCP для промышленного управления
