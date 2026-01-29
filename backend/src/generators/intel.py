import random
from datetime import datetime
from typing import Optional
from .base import AttackGenerator
from ..models import LogEntry, LogFormat

# 🧠 THREAT INTEL

class MaliciousIp(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.4: return None
        target = self.hosts[0]
        mal_ip = "45.155.205.233" # Known bad
        msg = f"Firewall: DROP in:eth0 out: src={mal_ip} dst={target.ip_address} proto=TCP spt=443 dpt=54321 [ThreatIntel: CobaltStrike C2]"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="firewall", message=msg, level="ERROR", format=LogFormat.SYSLOG)

class TorExitNode(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.4: return None
        target = self.hosts[0]
        # Example Tor exit IP
        msg = f'185.220.101.5 (Tor Exit) - - [{timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")}] "GET /login HTTP/1.1" 200 400 "-" "-"'
        return LogEntry(timestamp=timestamp, host=target.hostname, service="nginx", message=msg, level="WARN", format=LogFormat.NGINX_ACCESS)

class BulletproofHosting(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"Firewall: Connection from ASN 12345 (Bulletproof Host) - {target.ip_address}"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="firewall", message=msg, format=LogFormat.SYSLOG)

class NewlyRegisteredDomain(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        msg = f"Proxy: ALLOWConnect {target.hostname} -> recently-created-site.xyz (Age: 2 days)"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="BlueCoat", message=msg, level="WARN", format=LogFormat.SYSLOG)

class DgaDomain(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.5: return None
        target = self.hosts[0]
        d = ''.join(random.choices("abcdefghijklmnopqrstuvwxyz", k=15))
        msg = f"named: query: {d}.top IN A 10.0.50.5 (DGA pattern detected)"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="named", message=msg, format=LogFormat.SYSLOG)

class SinkholedDomain(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"DNS: Response 127.0.0.1 (Sinkhole) for query evil.com from 10.0.50.10"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="named", message=msg, level="WARN", format=LogFormat.SYSLOG)

class MalwareHashSeen(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        h = "a1b2c3d4e5f6..."
        msg = f"Symantec: File created {h} matches Trojan.Emotet"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="EPP", message=msg, level="CRITICAL", format=LogFormat.SYSLOG)

class IocMatch(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        msg = f"IDS: Alert rule='APT29 Activity' src=1.2.3.4 dst={target.ip_address}"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="snort", message=msg, level="ALERT", format=LogFormat.SYSLOG)

class IpReputationDrop(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"Firewall: Src 5.6.7.8 reputation score dropped to 10/100 (Spam/Botnet)"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="firewall", message=msg, format=LogFormat.SYSLOG)

class BlockedIntelHits(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.4: return None
        target = self.hosts[0]
        msg = f"Firewall: 50+ drops from ThreatIntel Feed 'AlienVault' in 5 minutes"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="firewall", message=msg, level="WARN", format=LogFormat.SYSLOG)
