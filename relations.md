# Карта связей

## Схема
```mermaid
graph LR
  http["HTTP"] --- dns["DNS"]
  http["HTTP"] --- tcp["TCP"]
  http["HTTP"] --- https["HTTPS"]
  http["HTTP"] --- websocket["WebSocket"]
  http["HTTP"] --- http_proxy["HTTP-прокси"]
  http["HTTP"] --- quic["QUIC"]
  https["HTTPS"] --- tls["TLS/SSL"]
  https["HTTPS"] --- tcp["TCP"]
  https["HTTPS"] --- dns["DNS"]
  https["HTTPS"] --- doh["DNS over HTTPS"]
  websocket["WebSocket"] --- tcp["TCP"]
  websocket["WebSocket"] --- tls["TLS/SSL"]
  webrtc["WebRTC"] --- udp["UDP"]
  webrtc["WebRTC"] --- sip["SIP"]
  webrtc["WebRTC"] --- tls["TLS/SSL"]
  webrtc["WebRTC"] --- websocket["WebSocket"]
  sip["SIP"] --- udp["UDP"]
  sip["SIP"] --- tcp["TCP"]
  sip["SIP"] --- http["HTTP"]
  rtsp["RTSP"] --- tcp["TCP"]
  rtsp["RTSP"] --- udp["UDP"]
  rtsp["RTSP"] --- http["HTTP"]
  rtsp["RTSP"] --- sip["SIP"]
  rtmp["RTMP"] --- tcp["TCP"]
  rtmp["RTMP"] --- tls["TLS/SSL"]
  rtmp["RTMP"] --- rtsp["RTSP"]
  quic["QUIC"] --- udp["UDP"]
  quic["QUIC"] --- tcp["TCP"]
  quic["QUIC"] --- tls["TLS/SSL"]
  quic["QUIC"] --- https["HTTPS"]
  tcp["TCP"] --- ip["IP"]
  tcp["TCP"] --- udp["UDP"]
  tcp["TCP"] --- tls["TLS/SSL"]
  udp["UDP"] --- ip["IP"]
  udp["UDP"] --- dns["DNS"]
  ip["IP"] --- ipv6["IPv6"]
  ip["IP"] --- icmp["ICMP"]
  ip["IP"] --- bgp["BGP"]
  ip["IP"] --- ethernet["Ethernet"]
  ip["IP"] --- dhcp["DHCP"]
  bgp["BGP"] --- tcp["TCP"]
  bgp["BGP"] --- ipv6["IPv6"]
  ipv6["IPv6"] --- icmp["ICMP"]
  ipv6["IPv6"] --- dhcp["DHCP"]
  ipv6["IPv6"] --- ethernet["Ethernet"]
  dns["DNS"] --- doh["DNS over HTTPS"]
  dns["DNS"] --- dnssec["DNSSEC"]
  dns["DNS"] --- dhcp["DHCP"]
  dns["DNS"] --- smtp["SMTP"]
  doh["DNS over HTTPS"] --- tls["TLS/SSL"]
  doh["DNS over HTTPS"] --- dnssec["DNSSEC"]
  dnssec["DNSSEC"] --- tls["TLS/SSL"]
  dhcp["DHCP"] --- udp["UDP"]
  dhcp["DHCP"] --- captive_portal["Captive Portal"]
  dhcp["DHCP"] --- ethernet["Ethernet"]
  ntp["NTP"] --- udp["UDP"]
  ntp["NTP"] --- ip["IP"]
  ntp["NTP"] --- tls["TLS/SSL"]
  icmp["ICMP"] --- udp["UDP"]
  igmp["IGMP"] --- ip["IP"]
  igmp["IGMP"] --- ethernet["Ethernet"]
  igmp["IGMP"] --- udp["UDP"]
  ethernet["Ethernet"] --- wifi["Wi-Fi"]
  ethernet["Ethernet"] --- pppoe["PPPoE"]
  pppoe["PPPoE"] --- ip["IP"]
  pppoe["PPPoE"] --- dhcp["DHCP"]
  wifi["Wi-Fi"] --- wpa3["WPA3"]
  wifi["Wi-Fi"] --- radius["RADIUS"]
  wifi["Wi-Fi"] --- captive_portal["Captive Portal"]
  wifi["Wi-Fi"] --- dhcp["DHCP"]
  wpa3["WPA3"] --- radius["RADIUS"]
  radius["RADIUS"] --- tls["TLS/SSL"]
  radius["RADIUS"] --- udp["UDP"]
  captive_portal["Captive Portal"] --- http["HTTP"]
  captive_portal["Captive Portal"] --- dns["DNS"]
  smtp["SMTP"] --- tcp["TCP"]
  smtp["SMTP"] --- tls["TLS/SSL"]
  smtp["SMTP"] --- imap["IMAP"]
  smtp["SMTP"] --- pop3["POP3"]
  pop3["POP3"] --- tcp["TCP"]
  pop3["POP3"] --- tls["TLS/SSL"]
  pop3["POP3"] --- imap["IMAP"]
  imap["IMAP"] --- tcp["TCP"]
  imap["IMAP"] --- tls["TLS/SSL"]
  ftp["FTP"] --- tcp["TCP"]
  ftp["FTP"] --- ssh["SSH"]
  ftp["FTP"] --- tls["TLS/SSL"]
  ftp["FTP"] --- smb["SMB"]
  smb["SMB"] --- tcp["TCP"]
  smb["SMB"] --- tls["TLS/SSL"]
  ssh["SSH"] --- tcp["TCP"]
  ssh["SSH"] --- tls["TLS/SSL"]
  ssh["SSH"] --- socks5["SOCKS5"]
  tls["TLS/SSL"] --- reverse_proxy["Обратный прокси"]
  http_proxy["HTTP-прокси"] --- https["HTTPS"]
  http_proxy["HTTP-прокси"] --- socks5["SOCKS5"]
  http_proxy["HTTP-прокси"] --- reverse_proxy["Обратный прокси"]
  http_proxy["HTTP-прокси"] --- tls["TLS/SSL"]
  socks5["SOCKS5"] --- tcp["TCP"]
  socks5["SOCKS5"] --- wireguard["WireGuard"]
  reverse_proxy["Обратный прокси"] --- https["HTTPS"]
  reverse_proxy["Обратный прокси"] --- http["HTTP"]
  wireguard["WireGuard"] --- udp["UDP"]
  wireguard["WireGuard"] --- ip["IP"]
  wireguard["WireGuard"] --- ipsec["IPsec"]
  wireguard["WireGuard"] --- ssh["SSH"]
  ipsec["IPsec"] --- ip["IP"]
  ipsec["IPsec"] --- udp["UDP"]
  ipsec["IPsec"] --- tls["TLS/SSL"]
  modbus["Modbus"] --- tcp["TCP"]
  modbus["Modbus"] --- ip["IP"]
  modbus["Modbus"] --- tls["TLS/SSL"]
```

## Таблица связей
| Протокол | Связан с |
|---|---|
| [HTTP](docs/01-web/http.md) | [DNS](docs/03-naming-config/dns.md), [TCP](docs/02-transport-network/tcp.md), [HTTPS](docs/01-web/https.md), [WebSocket](docs/01-web/websocket.md), [HTTP-прокси](docs/01-web/http-proxy.md), [QUIC](docs/02-transport-network/quic.md) |
| [HTTPS](docs/01-web/https.md) | [HTTP](docs/01-web/http.md), [TLS/SSL](docs/07-security-tunnels/tls.md), [TCP](docs/02-transport-network/tcp.md), [DNS](docs/03-naming-config/dns.md), [DNS over HTTPS](docs/03-naming-config/doh.md) |
| [WebSocket](docs/01-web/websocket.md) | [HTTP](docs/01-web/http.md), [TCP](docs/02-transport-network/tcp.md), [TLS/SSL](docs/07-security-tunnels/tls.md) |
| [WebRTC](docs/06-realtime-media/webrtc.md) | [UDP](docs/02-transport-network/udp.md), [SIP](docs/06-realtime-media/sip.md), [TLS/SSL](docs/07-security-tunnels/tls.md), [WebSocket](docs/01-web/websocket.md) |
| [SIP](docs/06-realtime-media/sip.md) | [UDP](docs/02-transport-network/udp.md), [TCP](docs/02-transport-network/tcp.md), [WebRTC](docs/06-realtime-media/webrtc.md), [HTTP](docs/01-web/http.md) |
| [RTSP](docs/06-realtime-media/rtsp.md) | [TCP](docs/02-transport-network/tcp.md), [UDP](docs/02-transport-network/udp.md), [HTTP](docs/01-web/http.md), [SIP](docs/06-realtime-media/sip.md) |
| [RTMP](docs/06-realtime-media/rtmp.md) | [TCP](docs/02-transport-network/tcp.md), [TLS/SSL](docs/07-security-tunnels/tls.md), [RTSP](docs/06-realtime-media/rtsp.md) |
| [QUIC](docs/02-transport-network/quic.md) | [UDP](docs/02-transport-network/udp.md), [TCP](docs/02-transport-network/tcp.md), [TLS/SSL](docs/07-security-tunnels/tls.md), [HTTP](docs/01-web/http.md), [HTTPS](docs/01-web/https.md) |
| [TCP](docs/02-transport-network/tcp.md) | [IP](docs/02-transport-network/ip.md), [UDP](docs/02-transport-network/udp.md), [QUIC](docs/02-transport-network/quic.md), [HTTP](docs/01-web/http.md), [TLS/SSL](docs/07-security-tunnels/tls.md) |
| [UDP](docs/02-transport-network/udp.md) | [IP](docs/02-transport-network/ip.md), [TCP](docs/02-transport-network/tcp.md), [QUIC](docs/02-transport-network/quic.md), [DNS](docs/03-naming-config/dns.md), [SIP](docs/06-realtime-media/sip.md), [WebRTC](docs/06-realtime-media/webrtc.md) |
| [IP](docs/02-transport-network/ip.md) | [IPv6](docs/02-transport-network/ipv6.md), [ICMP](docs/02-transport-network/icmp.md), [BGP](docs/02-transport-network/bgp.md), [TCP](docs/02-transport-network/tcp.md), [UDP](docs/02-transport-network/udp.md), [Ethernet](docs/04-link-wifi/ethernet.md), [DHCP](docs/03-naming-config/dhcp.md) |
| [BGP](docs/02-transport-network/bgp.md) | [IP](docs/02-transport-network/ip.md), [TCP](docs/02-transport-network/tcp.md), [IPv6](docs/02-transport-network/ipv6.md) |
| [IPv6](docs/02-transport-network/ipv6.md) | [IP](docs/02-transport-network/ip.md), [ICMP](docs/02-transport-network/icmp.md), [DHCP](docs/03-naming-config/dhcp.md), [Ethernet](docs/04-link-wifi/ethernet.md) |
| [DNS](docs/03-naming-config/dns.md) | [UDP](docs/02-transport-network/udp.md), [DNS over HTTPS](docs/03-naming-config/doh.md), [DNSSEC](docs/03-naming-config/dnssec.md), [DHCP](docs/03-naming-config/dhcp.md), [HTTP](docs/01-web/http.md), [SMTP](docs/05-mail-files-remote/smtp.md) |
| [DNS over HTTPS](docs/03-naming-config/doh.md) | [DNS](docs/03-naming-config/dns.md), [HTTPS](docs/01-web/https.md), [TLS/SSL](docs/07-security-tunnels/tls.md), [DNSSEC](docs/03-naming-config/dnssec.md) |
| [DNSSEC](docs/03-naming-config/dnssec.md) | [DNS](docs/03-naming-config/dns.md), [DNS over HTTPS](docs/03-naming-config/doh.md), [TLS/SSL](docs/07-security-tunnels/tls.md) |
| [DHCP](docs/03-naming-config/dhcp.md) | [UDP](docs/02-transport-network/udp.md), [IP](docs/02-transport-network/ip.md), [DNS](docs/03-naming-config/dns.md), [IPv6](docs/02-transport-network/ipv6.md), [Captive Portal](docs/04-link-wifi/captive-portal.md), [Ethernet](docs/04-link-wifi/ethernet.md) |
| [NTP](docs/03-naming-config/ntp.md) | [UDP](docs/02-transport-network/udp.md), [IP](docs/02-transport-network/ip.md), [TLS/SSL](docs/07-security-tunnels/tls.md) |
| [ICMP](docs/02-transport-network/icmp.md) | [IP](docs/02-transport-network/ip.md), [IPv6](docs/02-transport-network/ipv6.md), [UDP](docs/02-transport-network/udp.md) |
| [IGMP](docs/02-transport-network/igmp.md) | [IP](docs/02-transport-network/ip.md), [Ethernet](docs/04-link-wifi/ethernet.md), [UDP](docs/02-transport-network/udp.md) |
| [Ethernet](docs/04-link-wifi/ethernet.md) | [IP](docs/02-transport-network/ip.md), [Wi-Fi](docs/04-link-wifi/wifi.md), [PPPoE](docs/04-link-wifi/pppoe.md), [IGMP](docs/02-transport-network/igmp.md), [DHCP](docs/03-naming-config/dhcp.md) |
| [PPPoE](docs/04-link-wifi/pppoe.md) | [Ethernet](docs/04-link-wifi/ethernet.md), [IP](docs/02-transport-network/ip.md), [DHCP](docs/03-naming-config/dhcp.md) |
| [Wi-Fi](docs/04-link-wifi/wifi.md) | [WPA3](docs/04-link-wifi/wpa3.md), [RADIUS](docs/04-link-wifi/radius.md), [Ethernet](docs/04-link-wifi/ethernet.md), [Captive Portal](docs/04-link-wifi/captive-portal.md), [DHCP](docs/03-naming-config/dhcp.md) |
| [WPA3](docs/04-link-wifi/wpa3.md) | [Wi-Fi](docs/04-link-wifi/wifi.md), [RADIUS](docs/04-link-wifi/radius.md) |
| [RADIUS](docs/04-link-wifi/radius.md) | [Wi-Fi](docs/04-link-wifi/wifi.md), [WPA3](docs/04-link-wifi/wpa3.md), [TLS/SSL](docs/07-security-tunnels/tls.md), [UDP](docs/02-transport-network/udp.md) |
| [Captive Portal](docs/04-link-wifi/captive-portal.md) | [HTTP](docs/01-web/http.md), [DHCP](docs/03-naming-config/dhcp.md), [Wi-Fi](docs/04-link-wifi/wifi.md), [DNS](docs/03-naming-config/dns.md) |
| [SMTP](docs/05-mail-files-remote/smtp.md) | [TCP](docs/02-transport-network/tcp.md), [TLS/SSL](docs/07-security-tunnels/tls.md), [DNS](docs/03-naming-config/dns.md), [IMAP](docs/05-mail-files-remote/imap.md), [POP3](docs/05-mail-files-remote/pop3.md) |
| [POP3](docs/05-mail-files-remote/pop3.md) | [TCP](docs/02-transport-network/tcp.md), [TLS/SSL](docs/07-security-tunnels/tls.md), [IMAP](docs/05-mail-files-remote/imap.md), [SMTP](docs/05-mail-files-remote/smtp.md) |
| [IMAP](docs/05-mail-files-remote/imap.md) | [TCP](docs/02-transport-network/tcp.md), [TLS/SSL](docs/07-security-tunnels/tls.md), [POP3](docs/05-mail-files-remote/pop3.md), [SMTP](docs/05-mail-files-remote/smtp.md) |
| [FTP](docs/05-mail-files-remote/ftp.md) | [TCP](docs/02-transport-network/tcp.md), [SSH](docs/05-mail-files-remote/ssh.md), [TLS/SSL](docs/07-security-tunnels/tls.md), [SMB](docs/05-mail-files-remote/smb.md) |
| [SMB](docs/05-mail-files-remote/smb.md) | [TCP](docs/02-transport-network/tcp.md), [FTP](docs/05-mail-files-remote/ftp.md), [TLS/SSL](docs/07-security-tunnels/tls.md) |
| [SSH](docs/05-mail-files-remote/ssh.md) | [TCP](docs/02-transport-network/tcp.md), [TLS/SSL](docs/07-security-tunnels/tls.md), [FTP](docs/05-mail-files-remote/ftp.md), [SOCKS5](docs/07-security-tunnels/socks5.md) |
| [TLS/SSL](docs/07-security-tunnels/tls.md) | [TCP](docs/02-transport-network/tcp.md), [HTTPS](docs/01-web/https.md), [QUIC](docs/02-transport-network/quic.md), [SMTP](docs/05-mail-files-remote/smtp.md), [IMAP](docs/05-mail-files-remote/imap.md), [POP3](docs/05-mail-files-remote/pop3.md), [Обратный прокси](docs/01-web/reverse-proxy.md) |
| [HTTP-прокси](docs/01-web/http-proxy.md) | [HTTP](docs/01-web/http.md), [HTTPS](docs/01-web/https.md), [SOCKS5](docs/07-security-tunnels/socks5.md), [Обратный прокси](docs/01-web/reverse-proxy.md), [TLS/SSL](docs/07-security-tunnels/tls.md) |
| [SOCKS5](docs/07-security-tunnels/socks5.md) | [HTTP-прокси](docs/01-web/http-proxy.md), [SSH](docs/05-mail-files-remote/ssh.md), [TCP](docs/02-transport-network/tcp.md), [WireGuard](docs/07-security-tunnels/wireguard.md) |
| [Обратный прокси](docs/01-web/reverse-proxy.md) | [HTTPS](docs/01-web/https.md), [TLS/SSL](docs/07-security-tunnels/tls.md), [HTTP](docs/01-web/http.md), [HTTP-прокси](docs/01-web/http-proxy.md) |
| [WireGuard](docs/07-security-tunnels/wireguard.md) | [UDP](docs/02-transport-network/udp.md), [IP](docs/02-transport-network/ip.md), [IPsec](docs/07-security-tunnels/ipsec.md), [SSH](docs/05-mail-files-remote/ssh.md), [SOCKS5](docs/07-security-tunnels/socks5.md) |
| [IPsec](docs/07-security-tunnels/ipsec.md) | [IP](docs/02-transport-network/ip.md), [UDP](docs/02-transport-network/udp.md), [WireGuard](docs/07-security-tunnels/wireguard.md), [TLS/SSL](docs/07-security-tunnels/tls.md) |
| [Modbus](docs/08-industrial/modbus.md) | [TCP](docs/02-transport-network/tcp.md), [IP](docs/02-transport-network/ip.md), [TLS/SSL](docs/07-security-tunnels/tls.md) |

