import random
from datetime import datetime
from typing import Optional
from .base import AttackGenerator
from ..models import LogEntry, LogFormat

# 🟤 INSIDER / POLICY

class RestrictedWebsite(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.4: return None
        target = self.hosts[0]
        site = random.choice(["gambling.com", "y8.com", "piratebay.org"])
        msg = f"Proxy: BLOCK category=Gambling site={site} user=jsmith"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="SquidGuard", message=msg, format=LogFormat.SYSLOG)

class ShadowItUpload(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        msg = f'10.0.50.50 - - [{timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")}] "POST /upload HTTP/1.1" 200 56000 "dropbox.com" "-"'
        return LogEntry(timestamp=timestamp, host=target.hostname, service="proxy", message=msg, format=LogFormat.APACHE_CLF)

class UnauthorizedVpn(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        msg = f"Non-corporate VPN client signature detected: Protocol=OpenVPN Dst=15.1.1.1:1194"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="firewall", message=msg, format=LogFormat.SYSLOG)

class UsbTethering(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"kernel: usb 1-1: new high-speed USB device number 5 using ehci-pci (RNDIS/Ethernet Gadget)"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="kernel", message=msg, format=LogFormat.SYSLOG)

class InternalPortScan(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        src = "10.0.50.10" # Internal IP
        msg = f"IDS: SCAN internal host {src} scanning subnet 10.0.50.0/24 port 445"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="snort", message=msg, level="WARN", format=LogFormat.SYSLOG)

class DatabaseRoleAbuse(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"Postgres: user=analyst db=finance query='DROP TABLE ledger;'"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="postgresql", message=msg, level="ERROR", format=LogFormat.SYSLOG)

class FileServerSpike(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        msg = f"SmbServer: User 'bob' accessed 500 files in 1 minute."
        return LogEntry(timestamp=timestamp, host=target.hostname, service="auditd", message=msg, level="WARN", format=LogFormat.SYSLOG)

class RepoDownload(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f'10.0.50.50 - - [{timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")}] "GET /gitlab/project/archive.zip HTTP/1.1" 200 8000000 "-" "-"'
        return LogEntry(timestamp=timestamp, host=target.hostname, service="nginx", message=msg, format=LogFormat.NGINX_ACCESS)

class BackupAccess(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"S3: AccessDenied for user 'temp_contractor' on bucket 'company-backups-PII'"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="cloudtrail", message=msg, level="WARN", format=LogFormat.SYSLOG)

class SecurityToolTamper(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"Service Control Manager: The CrowdStrike Falcon Sensor service was unexpectedly terminated."
        return LogEntry(timestamp=timestamp, host=target.hostname, service="System", message=msg, level="CRITICAL", format=LogFormat.SYSLOG)
