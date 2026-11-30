# API Reference - Analyzing Mqtt Protocol Security

## Discover brokers

```bash
nmap -p 1883,8883 --open 10.0.0.0/24
nmap -p 1883 --script mqtt-subscribe 10.0.0.10
```

## Test authentication

```bash
# Anonymous connect test
mosquitto_sub -h broker.example.com -t '#' -v -C 5

# Authenticated connect
mosquitto_sub -h broker.example.com -p 8883 --cafile ca.pem -u user -P pass -t '#' -v
```

## Capture and inspect

```bash
tshark -i eth0 -f 'tcp port 1883' -Y mqtt -T fields -e mqtt.topic -e mqtt.msg
```
