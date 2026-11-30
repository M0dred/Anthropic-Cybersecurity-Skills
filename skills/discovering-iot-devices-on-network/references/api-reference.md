# API Reference - Discovering Iot Devices On Network

## Passive discovery

```bash
# DHCP leases
cat /var/lib/dhcp/dhcpd.leases | grep -E 'lease|hardware ethernet|hostname'

# ARP table
ip neigh show

# mDNS / SSDP
avahi-browse -a -t
nmap -sU -p 1900 --script broadcast-igmp-discovery 192.168.1.0/24
```

## Active discovery

```bash
# Fast host discovery
nmap -sn 192.168.1.0/24 -oG hosts.gnmap

# Service fingerprint for IoT protocols
nmap -sV -p 23,80,443,554,1883,8883,5683 192.168.1.0/24
```

## Classification

```bash
# MAC OUI lookup
curl -sS "https://api.macvendors.com/$(echo $MAC | tr -d ':')"
```
