# API Reference - Detecting Iot Botnet Activity

## Discover IoT devices

```bash
# Passive: DHCP and ARP
arp -a | grep -iE 'xiaomi|tplink|dlink|hikvision|dahua|espressif'
nmap -sn 192.168.1.0/24

# Active fingerprint
nmap -sV -p 23,80,443,554,1883,8883 192.168.1.0/24
```

## Detect botnet patterns

```bash
# Outbound scanning from IoT VLAN
tshark -r iot.pcap -Y 'tcp.flags.syn==1 && tcp.flags.ack==0'   -T fields -e ip.src | sort | uniq -c | sort -rn | head

# DNS DGA
zeek -r iot.pcap dns.log
awk '{print $9}' dns.log | awk -F. '{print $(NF-1)"."$NF}' | sort | uniq -c | sort -rn | head
```

## Contain

```bash
iptables -A FORWARD -s 192.168.1.50 -j DROP
echo 'local-zone: "c2.example." always_nxdomain' >> /etc/unbound/unbound.conf
unbound-control reload
```
