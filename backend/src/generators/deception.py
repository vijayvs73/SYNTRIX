import random
from datetime import datetime
from typing import Optional
from .base import AttackGenerator
from ..models import LogEntry, LogFormat

# 🟢 DECEPTION / HONEY EVENTS

class HoneytokenFileAccess(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        # This filename is known to be a honeytoken
        msg = f"File Server: READ access to 'passwords.xls' (Honeytoken) by user 'jsmith'"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="windows-share", message=msg, level="ALERT", format=LogFormat.SYSLOG)

class HoneypotSshLogin(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"HoneyPot-SSH: Interact session started from 172.16.0.55 on port 2222"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="cowrie", message=msg, level="WARN", format=LogFormat.SYSLOG)

class FakeAdminLogin(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.1: return None
        target = self.hosts[0]
        msg = f"Honeypot: Successful login to fake admin panel by ip 172.16.0.99"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="web-honey", message=msg, level="CRITICAL", format=LogFormat.SYSLOG)

class CanaryDns(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        token = "x8v92.canarytokens.com"
        msg = f"named: query: {token} IN A + (Canary Token Triggered)"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="named", message=msg, level="ALERT", format=LogFormat.SYSLOG)

class FakeApiKeyUsed(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"AWS CloudTrail: API Call GetBuckets using revoked/honey key AKIAFAKEKEY123 by IP 203.0.113.123"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="cloudtrail", message=msg, level="ALERT", format=LogFormat.SYSLOG)

class DecoyServerAccess(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        # Access to a VLAN that typically has real servers but this specific IP is a decoy
        msg = f"Firewall: Connection to Decoy Host 10.0.99.99 from internal 10.0.50.5"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="firewall", message=msg, level="WARN", format=LogFormat.SYSLOG)

class CredentialTrap(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"WebHoney: POST /login with username='admin' from 172.16.0.50 (Credential Trap)"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="httpd", message=msg, format=LogFormat.APACHE_CLF)

class HiddenShareAccess(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"SmbServer: User 'guest' attempted to mount hidden share \\\\SERVER\\CONFIDENTIAL$"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="smbd", message=msg, level="WARN", format=LogFormat.SYSLOG)

class FakeBackupAccess(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"FTP: RETR full_backup.tar.gz (Fake File) - Transfer complete to 203.0.113.123"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="vsftpd", message=msg, level="ALERT", format=LogFormat.SYSLOG)

class SandboxEvasion(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        msg = f"Cuckoo: Analysis #1234: Malware slept for 600 seconds (Evasion detected)"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="sandbox", message=msg, format=LogFormat.SYSLOG)
