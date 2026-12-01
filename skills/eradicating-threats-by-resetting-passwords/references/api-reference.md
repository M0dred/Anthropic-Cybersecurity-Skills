# API Reference - Eradicating Threats By Resetting Passwords

## Commands

The commands below are the platform-native equivalents for this procedure.

The commands below are the platform-native equivalents for this procedure.

```powershell
# Active Directory: force a password reset at next logon
Set-ADAccountPassword -Identity jdoe -Reset -NewPassword (Read-Host -AsSecureString)
Set-ADUser -Identity jdoe -ChangePasswordAtLogon $true
```

## Script

```bash
python3 scripts/agent.py --help
```
