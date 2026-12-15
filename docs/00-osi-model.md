# Модель OSI и протоколы

Протоколы сгруппированы по уровню, указанному на сайте-источнике.

## Физический (1)
Протоколов этого набора здесь нет: источник относит Ethernet и Wi-Fi к канальному уровню, а кабели и радиосигнал в набор не входят.

## Канальный (2)
- [Ethernet](../docs/04-link-wifi/ethernet.md)
- [PPPoE](../docs/04-link-wifi/pppoe.md)
- [Wi-Fi](../docs/04-link-wifi/wifi.md)
- [WPA3](../docs/04-link-wifi/wpa3.md)
- [RADIUS](../docs/04-link-wifi/radius.md)

## Сетевой (3)
- [IP](../docs/02-transport-network/ip.md)
- [IPv6](../docs/02-transport-network/ipv6.md)
- [ICMP](../docs/02-transport-network/icmp.md)
- [IGMP](../docs/02-transport-network/igmp.md)
- [WireGuard](../docs/07-security-tunnels/wireguard.md)
- [IPsec](../docs/07-security-tunnels/ipsec.md)

## Транспортный (4)
- [QUIC](../docs/02-transport-network/quic.md)
- [TCP](../docs/02-transport-network/tcp.md)
- [UDP](../docs/02-transport-network/udp.md)

## Сеансовый (5)
- [SOCKS5](../docs/07-security-tunnels/socks5.md)

## Представительский (6)
Уровень указан как «часто относят к 6»: TLS работает между TCP и приложением.

- [TLS/SSL](../docs/07-security-tunnels/tls.md)

## Прикладной (7)
- [HTTP](../docs/01-web/http.md)
- [WebSocket](../docs/01-web/websocket.md)
- [WebRTC](../docs/06-realtime-media/webrtc.md)
- [SIP](../docs/06-realtime-media/sip.md)
- [RTSP](../docs/06-realtime-media/rtsp.md)
- [RTMP](../docs/06-realtime-media/rtmp.md)
- [BGP](../docs/02-transport-network/bgp.md)
- [DNS](../docs/03-naming-config/dns.md)
- [DNS over HTTPS](../docs/03-naming-config/doh.md)
- [DNSSEC](../docs/03-naming-config/dnssec.md)
- [DHCP](../docs/03-naming-config/dhcp.md)
- [NTP](../docs/03-naming-config/ntp.md)
- [SMTP](../docs/05-mail-files-remote/smtp.md)
- [POP3](../docs/05-mail-files-remote/pop3.md)
- [IMAP](../docs/05-mail-files-remote/imap.md)
- [FTP](../docs/05-mail-files-remote/ftp.md)
- [SMB](../docs/05-mail-files-remote/smb.md)
- [SSH](../docs/05-mail-files-remote/ssh.md)
- [HTTP-прокси](../docs/01-web/http-proxy.md)
- [Обратный прокси](../docs/01-web/reverse-proxy.md)
- [Modbus](../docs/08-industrial/modbus.md)

## Прикладной (HTTP поверх TLS)
- [HTTPS](../docs/01-web/https.md)

## Уровень не указан
В источнике уровень для Captive Portal не назван. Причина в том, что это не отдельный протокол, а поведение сети: она перехватывает открытые HTTP-запросы (прикладной уровень), опирается на DHCP и DNS и работает в сетях Wi-Fi. Поэтому одного уровня у него нет (пояснение добавлено в конспекте, не из источника).

- [Captive Portal](../docs/04-link-wifi/captive-portal.md)

