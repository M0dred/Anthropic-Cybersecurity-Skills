# API Reference - Testing Ota Update Mechanism

## Intercept the update

```bash
# Proxy the device traffic through mitmproxy
mitmproxy --mode transparent --showhost

# Capture the update URL and signature
tshark -i eth0 -Y 'http.request or tls.handshake' -T fields -e http.host -e http.request.uri
```

## Verify signature enforcement

```text
1. Download the firmware update.
2. Tamper one byte.
3. Re-sign with an untrusted key or remove the signature.
4. Attempt the update; the device must reject it.
```

## Check rollback protection

```text
1. Install a newer version.
2. Attempt to install an older signed version.
3. The device must reject the downgrade.
```
