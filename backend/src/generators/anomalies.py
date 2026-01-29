import random
from datetime import datetime
from typing import Optional
from .base import AttackGenerator
from ..models import LogEntry, LogFormat

class BruteForceAttack(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if not self.hosts or random.random() > (self.intensity / 100.0): return None

        target_host = random.choice(self.hosts)
        attacker_ip = "172.16.0.100" # VPN/External attacker
        user = "root"
        
        msg = f"Failed password for {user} from {attacker_ip} port {random.randint(40000, 65000)} ssh2"
        return LogEntry(
            timestamp=timestamp,
            host=target_host.hostname,
            service="sshd",
            message=msg,
            level="ERROR",
            format=LogFormat.SYSLOG
        )
        
class SQLInjectionAttack(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if not self.hosts or random.random() > (self.intensity / 100.0) * 0.5: return None
        
        # Try to find servers, fall back to any host
        target_hosts = [h for h in self.hosts if str(h.device_type).upper() == "SERVER"]
        target_host = random.choice(target_hosts) if target_hosts else random.choice(self.hosts)
            
        attacker_ip = "203.0.113.45" # Public IP
        payload = random.choice(["' OR 1=1 --", "UNION SELECT 1,2,3", "admin' --"])
        path = f"/login?user={payload}"
        date_str = timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")
        
        msg = f'{attacker_ip} - - [{date_str}] "GET {path} HTTP/1.1" 200 1420 "-" "Mozilla/5.0 (SQLMap/1.4)"'
        
        return LogEntry(
            timestamp=timestamp,
            host=target_host.hostname,
            service="httpd",
            message=msg,
            format=LogFormat.APACHE_CLF
        )

class PortScanAttack(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if not self.hosts or random.random() > (self.intensity / 100.0): return None
        target = random.choice(self.hosts)
        src = "172.16.0.200"
        port = random.randint(1, 1024)
        msg = f"Connection attempt from {src} to port {port} REFUSED"
        return LogEntry(
            timestamp=timestamp,
            host=target.hostname,
            service="kernel",
            message=msg,
            format=LogFormat.SYSLOG
        )

class XSSAttack(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if not self.hosts or random.random() > (self.intensity / 100.0) * 0.4: return None
        host = random.choice(self.hosts)
        payload = "<script>alert('XSS')</script>"
        msg = f'203.0.113.45 - - [{timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")}] "GET /search?q={payload} HTTP/1.1" 200 500 "-" "Mozilla/5.0"'
        return LogEntry(timestamp=timestamp, host=host.hostname, service="httpd", message=msg, format=LogFormat.APACHE_CLF)

class DoSAttack(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if not self.hosts or random.random() > (self.intensity / 100.0) * 0.9: return None 
        host = random.choice(self.hosts)
        src = f"203.0.113.{random.randint(10,200)}"
        msg = f'Connection from {src} to {host.ip_address} port 80 - SYN_RECV'
        return LogEntry(timestamp=timestamp, host=host.hostname, service="kernel", message=msg, format=LogFormat.SYSLOG)

class CommandInjectionAttack(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if not self.hosts or random.random() > (self.intensity / 100.0) * 0.3: return None
        host = random.choice(self.hosts)
        payload = "; cat /etc/passwd"
        msg = f'203.0.113.45 - - [{timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")}] "POST /api/ping HTTP/1.1" 200 1200 "-" "curl/7.64.1" Body: ip=127.0.0.1{payload}'
        return LogEntry(timestamp=timestamp, host=host.hostname, service="httpd", message=msg, format=LogFormat.APACHE_CLF)

class DataExfiltrationAttack(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if not self.hosts or random.random() > (self.intensity / 100.0) * 0.2: return None
        host = random.choice(self.hosts)
        dst = "172.16.50.99" # External suspicious IP
        bytes_sent = random.randint(1000000, 50000000)
        msg = f"Outbound connection to {dst}:443 - Transferred {bytes_sent} bytes - Decorrelated flow"
        return LogEntry(timestamp=timestamp, host=host.hostname, service="firewall", message=msg, format=LogFormat.SYSLOG)

class AccountLockoutAttack(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if not self.hosts or random.random() > (self.intensity / 100.0) * 0.1: return None
        user = "admin"
        host = random.choice(self.hosts)
        return LogEntry(timestamp=timestamp, host=host.hostname, service="sshd", message=f"Account {user} locked out after 5 failures", level="WARN", format=LogFormat.SYSLOG)

class MalwareBeaconingAttack(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if not self.hosts or random.random() > (self.intensity / 100.0) * 0.5: return None
        host = random.choice(self.hosts)
        c2_domain = "update-windows-kernel.com"
        return LogEntry(timestamp=timestamp, host=host.hostname, service="dns", message=f"Query {c2_domain} A 45.33.2.1 - NOERROR", format=LogFormat.SYSLOG)

class PrivilegeEscalationAttack(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if not self.hosts or random.random() > (self.intensity / 100.0) * 0.2: return None
        host = random.choice(self.hosts)
        user = "www-data"
        msg = f"sudo: {user} : TTY=unknown ; PWD=/var/www ; USER=root ; COMMAND=/bin/sh"
        return LogEntry(timestamp=timestamp, host=host.hostname, service="sudo", message=msg, level="ALERT", format=LogFormat.SYSLOG)

