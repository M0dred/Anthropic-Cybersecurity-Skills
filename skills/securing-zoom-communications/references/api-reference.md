# API Reference - Securing Zoom Communications

## Meeting security

```bash
curl -sS "https://api.zoom.us/v2/users/me/settings"   -H "Authorization: Bearer $ZOOM_TOKEN" | jq '{waiting_room, require_password_for_scheduling_new_meetings, embed_password_in_join_link}'
```

## Recordings

```bash
curl -sS "https://api.zoom.us/v2/users/me/recordings?from=2026-08-01&to=2026-08-31"   -H "Authorization: Bearer $ZOOM_TOKEN"
```
