import random
from datetime import datetime
from typing import Optional
from .base import AttackGenerator
from ..models import LogEntry, LogFormat

# 🔵 DATA EXFILTRATION

class DnsTunneling(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.8: return None
        target = self.hosts[0]
        # Massive amount of data in subdomain
        data = ''.join(random.choices("abcdef0123456789", k=50))
        msg = f"QUERY {data}.tunnel.com A 10.0.50.1" # High volume expected
        return LogEntry(timestamp=timestamp, host=target.hostname, service="named", message=msg, format=LogFormat.SYSLOG)

class IcmpTunneling(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.7: return None
        target = self.hosts[0]
        msg = f"ICMP echo request from 10.0.50.10 to 8.8.8.8 payload_len=1024" # Large payload
        return LogEntry(timestamp=timestamp, host=target.hostname, service="kernel", message=msg, format=LogFormat.SYSLOG)

class HttpPostExfil(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.5: return None
        target = self.hosts[0]
        msg = f'10.0.50.10 - - [{timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")}] "POST /upload.php HTTP/1.1" 200 5000000 "-" "-"' # 5MB Upload
        return LogEntry(timestamp=timestamp, host=target.hostname, service="nginx", message=msg, format=LogFormat.NGINX_ACCESS)

class FtpDataDump(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        msg = f"STOR database_dump.sql (1048576000 bytes) sent to 1.2.3.4"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="vsftpd", message=msg, format=LogFormat.SYSLOG)

class CloudStorageExfil(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.4: return None
        target = self.hosts[0]
        msg = f'10.0.50.10 - - [{timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")}] "PUT https://s3.amazonaws.com/my-bucket/passwords.txt HTTP/1.1" 200 1024 "-" "aws-cli/2.0"'
        return LogEntry(timestamp=timestamp, host=target.hostname, service="proxy", message=msg, format=LogFormat.APACHE_CLF)

class LargeOutboundSpike(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        msg = f"NetFlow: Src: 10.0.50.10 Dst: 45.33.22.11 Bytes: 5368709120 Protocol: TCP/443" # 5GB
        return LogEntry(timestamp=timestamp, host=target.hostname, service="netflow", message=msg, format=LogFormat.SYSLOG)

class SlowDataDrip(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.9: return None # Constant low volume
        target = self.hosts[0]
        msg = f"NetFlow: Src: 10.0.50.10 Dst: 45.33.22.11 Bytes: 512 Protocol: TCP/443"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="netflow", message=msg, format=LogFormat.SYSLOG)

class ExfilEmail(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"postfix/smtp[123]: to=<attacker@evil.com>, size=25000000, status=sent" # 25MB attachment
        return LogEntry(timestamp=timestamp, host=target.hostname, service="postfix", message=msg, format=LogFormat.SYSLOG)

class Base64Transfer(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        b64_str = "UEsDBBQACAAIA..." # Fake zip header
        msg = f'10.0.50.10 - - [{timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")}] "GET /index.php?data={b64_str} HTTP/1.1" 200 200 "-" "-"'
        return LogEntry(timestamp=timestamp, host=target.hostname, service="httpd", message=msg, format=LogFormat.APACHE_CLF)

class CompressedExfil(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        msg = f"Process Create: 7zip.exe a -t7z secret_data.7z C:\\Users\\Admin\\Documents\\*"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="Sysmon", message=msg, format=LogFormat.SYSLOG)
