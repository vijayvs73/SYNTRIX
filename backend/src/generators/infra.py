import random
from datetime import datetime
from typing import Optional
from .base import AttackGenerator
from ..models import LogEntry, LogFormat

# 🔻 INFRASTRUCTURE / RISK

class Smbv1Detected(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"kernel: SMB1 verification failed - deprecated protocol usage"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="kernel", message=msg, level="WARN", format=LogFormat.SYSLOG)

class TelnetAllowed(AttackGenerator):
    # Overlaps slightly with LoginAttempts but this is about the ALLOW rule
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"Firewall: Rule 'LegacyAdmin' ALLOW TCP 23 from 10.0.0.0/16"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="firewall", message=msg, level="WARN", format=LogFormat.SYSLOG)

class OpenManagementInterface(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.1: return None
        target = self.hosts[0]
        msg = f'1.2.3.4 - - [{timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")}] "GET /idrac/login.html HTTP/1.1" 200 400 "-" "-"' # iDRAC exposed
        return LogEntry(timestamp=timestamp, host=target.hostname, service="httpd", message=msg, level="ERROR", format=LogFormat.APACHE_CLF)

class FirewallRuleMod(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.1: return None
        target = self.hosts[0]
        msg = f"auditd: type=CONFIG_CHANGE msg=audit(1679234:1): op=add rule table=filter chain=INPUT target=ACCEPT term=AnyAny"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="auditd", message=msg, level="WARN", format=LogFormat.SYSLOG)

class PolicyBypass(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"SELinux: avc: denied {{ write }} for pid=1234 comm='httpd' name='shadow' dev='sda1' ino=123 scontext=system_u:system_r:httpd_t"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="kernel", message=msg, level="ERROR", format=LogFormat.SYSLOG)

class LoggingDisabled(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.1: return None
        target = self.hosts[0]
        msg = f"rsyslogd: [origin software=\"rsyslogd\" swVersion=\"8.2\"] exiting on signal 15."
        return LogEntry(timestamp=timestamp, host=target.hostname, service="rsyslogd", message=msg, level="CRITICAL", format=LogFormat.SYSLOG)

class IdsSignatureDisabled(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.1: return None
        target = self.hosts[0]
        msg = f"Suricata: Signature 2001219 (ET SCAN) disabled by administrative override."
        return LogEntry(timestamp=timestamp, host=target.hostname, service="suricata", message=msg, format=LogFormat.SYSLOG)

class DefaultCreds(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.2: return None
        target = self.hosts[0]
        msg = f"Accepted password for user 'admin' using default password hash match."
        return LogEntry(timestamp=timestamp, host=target.hostname, service="sshd", message=msg, level="WARN", format=LogFormat.SYSLOG)

class OpenRdpInternet(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.3: return None
        target = self.hosts[0]
        src = "185.200.1.1" # External IP
        msg = f"RDP connection request from {src} to internal host."
        return LogEntry(timestamp=timestamp, host=target.hostname, service="TermService", message=msg, level="ERROR", format=LogFormat.SYSLOG)

class ExpiredCert(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.1: return None
        target = self.hosts[0]
        msg = f"nginx: [warn] ssl_stapling: certificate for example.com has expired on 2025-01-01"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="nginx", message=msg, level="WARN", format=LogFormat.SYSLOG)
