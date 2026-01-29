import random
from datetime import datetime
from typing import Optional
from .base import AttackGenerator
from ..models import LogEntry, LogFormat

# 🟠 PASSIVE / STEALTH ATTACKS

class SlowPortScan(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.1: return None # Very infrequent
        target = self.hosts[0]
        src = "10.0.50.50"
        msg = f"Connection closed by {src} port {random.randint(30000, 60000)} [preauth]"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="sshd", message=msg, format=LogFormat.SYSLOG)

class CredentialSpraying(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        # Same password, different users
        users = ["jsmith", "bdoe", "amiller", "klee", "rjones"]
        user = random.choice(users)
        msg = f"authentication failure; logname= uid=0 euid=0 tty= ruser= rhost=10.0.50.50  user={user}"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="su", message=msg, format=LogFormat.SYSLOG)

class PasswordGuessingLowFreq(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.1: return None
        target = self.hosts[0]
        msg = f"Failed password for user root from 10.0.50.55 port 44322 ssh2"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="sshd", message=msg, format=LogFormat.SYSLOG)

class NetworkFingerprinting(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        # P0f or Nmap OS detection often triggers weird packets
        msg = f"kernel: ICMP {target.ip_address} echo reply from {target.ip_address}: 117 bytes" # Abnormal ping size often seen with fingerprinting
        return LogEntry(timestamp=timestamp, host=target.hostname, service="kernel", message=msg, format=LogFormat.SYSLOG)

class PassiveOsDetection(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        # Hard to see in logs directly, but maybe an IDS alert log?
        msg = f"ET SCAN Potential Nmap Scan detected (OS detection)"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="suricata", message=msg, level="WARN", format=LogFormat.SYSLOG)

class BannerGrabbing(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        src = "10.0.50.66"
        msg = f'{src} - - [{timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")}] "HEAD / HTTP/1.0" 200 0 "-" "-"'
        return LogEntry(timestamp=timestamp, host=target.hostname, service="httpd", message=msg, format=LogFormat.APACHE_CLF)

class SmbEnumeration(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"smbd[2412]: query_name_request: name_query_request found. name=IPC$"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="smbd", message=msg, format=LogFormat.SYSLOG)

class LdapEnumeration(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"slapd[998]: connection_input: conn=1002 deferring operation: bind: method=128"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="slapd", message=msg, format=LogFormat.SYSLOG)

class DnsZoneWalking(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        src = "10.0.50.50"
        msg = f"client @0x7f.. {src}#4321: view external: query: . IN ANY + (10.0.50.1)"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="named", message=msg, format=LogFormat.SYSLOG)

class ArpSpoofing(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.1: return None
        target = self.hosts[0]
        mac = f"00:11:22:33:44:{random.randint(10,99)}"
        msg = f"arp: {target.ip_address} moved from 55:66:77:88:99:AA to {mac} on eth0"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="kernel", message=msg, level="WARN", format=LogFormat.SYSLOG)
