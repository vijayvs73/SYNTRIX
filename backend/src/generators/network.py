import random
from datetime import datetime
from typing import Optional
from .base import AttackGenerator
from ..models import LogEntry, LogFormat

# ⚫ NETWORK ANOMALIES

class BeaconingFixedInterval(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.6: return None
        target = self.hosts[0]
        msg = f"Firewall: Allow TCP 10.0.50.100:54321 -> 1.2.3.4:443 (exact 300s interval detected)"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="paloalto", message=msg, format=LogFormat.SYSLOG)

class UnusualProtocol(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        msg = f"Firewall: Allow IP Protocol 47 (GRE) from 10.0.50.50 - policy mismatch"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="firewall", message=msg, format=LogFormat.SYSLOG)

class UncommonPorts(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.4: return None
        target = self.hosts[0]
        port = random.choice([6667, 1337, 31337])
        msg = f"Firewall: Connection to 10.0.10.1 on non-standard port {port}"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="firewall", message=msg, format=LogFormat.SYSLOG)

class AbnormalSessionDuration(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"NetFlow: Flow Duration 86400s (24hr) Src: 10.0.50.10 Dst: 8.8.8.8"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="netflow", message=msg, format=LogFormat.SYSLOG)

class AbnormalPacketSize(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        msg = f"ICMP: Large packet echo request (65500 bytes) from 10.0.50.5"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="kernel", message=msg, level="WARN", format=LogFormat.SYSLOG)

class BandwidthSpike(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"Interface eth0: Bandwidth utilization exceeded 95% threshold (980 Mbps)"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="snmpd", message=msg, level="ERROR", format=LogFormat.SYSLOG)

class LongLivedTcp(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        # Similar to session duration but from TCP perspective
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"Firewall: TCP connection 10.0.50.5:49152 -> 1.2.3.4:443 UP 48h"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="firewall", message=msg, format=LogFormat.SYSLOG)

class AbnormalDnsLen(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        q = "a" * 200
        msg = f"named: client 10.0.50.5 query: {q}.com IN A + (oversized)"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="named", message=msg, format=LogFormat.SYSLOG)

class RepeatedNxdomain(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.8: return None
        target = self.hosts[0]
        d = ''.join(random.choices("abcdef", k=10))
        msg = f"named: client 10.0.50.5 query: {d}.local IN A + DENIED (NXDOMAIN)"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="named", message=msg, format=LogFormat.SYSLOG)

class AsymmetricTraffic(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"Suricata: Stream mismatch - only saw server response packets, missing client request (Possible spoofing or tap)"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="suricata", message=msg, format=LogFormat.SYSLOG)
