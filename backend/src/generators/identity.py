import random
from datetime import datetime
from typing import Optional
from .base import AttackGenerator
from ..models import LogEntry, LogFormat

# 🟣 IDENTITY & ACCESS

class OffHoursLogin(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        # Simulate login at 3 AM
        msg = f"Accepted password for jsmith from 10.0.50.105 port 54321 ssh2" 
        return LogEntry(timestamp=timestamp, host=target.hostname, service="sshd", message=msg, format=LogFormat.SYSLOG)

class NewCountryLogin(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        src_ip = "103.1.2.3" # Random IP Geolocation would show Vietnam/China etc.
        msg = f"Okta: User 'bob@company.com' login success from IP {src_ip} (Vietnam)"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="Okta", message=msg, level="WARN", format=LogFormat.SYSLOG)

class ImpossibleTravel(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"AzureAD: Risk detected: Impossible travel for user 'alice@company.com'. Login from NY at 10:00, Login from London at 10:30."
        return LogEntry(timestamp=timestamp, host=target.hostname, service="AzureAD", message=msg, level="ERROR", format=LogFormat.SYSLOG)

class PrivilegedAbuse(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        msg = f"sudo: jsmith : TTY=pts/1 ; PWD=/home/jsmith ; USER=root ; COMMAND=/bin/cat /etc/shadow"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="sudo", message=msg, level="ALERT", format=LogFormat.SYSLOG)

class AdminCreated(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.1: return None
        target = self.hosts[0]
        msg = f"useradd[1234]: new user: name=su, UID=0, GID=0, home=/root, shell=/bin/bash"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="useradd", message=msg, level="CRITICAL", format=LogFormat.SYSLOG)

class DisabledLogin(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        msg = f"sshd[1122]: Failed password for invalid user terminated_employee from 10.0.50.50"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="sshd", message=msg, format=LogFormat.SYSLOG)

class MfaBypass(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"Okta: User 'admin' MFA factor 'SMS' failed, allowing fallback to 'Security Question'."
        return LogEntry(timestamp=timestamp, host=target.hostname, service="Okta", message=msg, level="WARN", format=LogFormat.SYSLOG)

class ServiceAccountMisuse(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        msg = f"Interactive logon attempt by service account 'svc_backup' from workstation 'WS-HR-01'"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="Security", message=msg, level="WARN", format=LogFormat.SYSLOG)

class ExcessiveFailedAuth(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.8: return None
        target = self.hosts[0]
        user="random_user"
        msg = f"pam_unix(sshd:auth): authentication failure; logname= uid=0 euid=0 tty=ssh ruser= rhost=10.0.50.5  user={user}"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="sshd", message=msg, format=LogFormat.SYSLOG)

class TokenReuse(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"AuthService: Replay attack detected. Nonce 0x123456 used previously."
        return LogEntry(timestamp=timestamp, host=target.hostname, service="AuthService", message=msg, level="ERROR", format=LogFormat.SYSLOG)
