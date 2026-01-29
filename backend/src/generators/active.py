import random
from datetime import datetime
from typing import Optional
from .base import AttackGenerator
from ..models import LogEntry, LogFormat

# 🔴 ACTIVE NETWORK ATTACKS

class TcpSynScan(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.8: return None
        target = self.hosts[0]
        src = f"172.16.0.{random.randint(200, 210)}"
        port = random.randint(1, 65535)
        # Syslog format for kernel/firewall log
        msg = f"Shorewall:net2fw:DROP:IN=eth0 OUT= MAC=00:.. SRC={src} DST={target.ip_address} LEN=60 TOS=0x00 PREC=0x00 TTL=64 ID={random.randint(1000,9999)} DF PROTO=TCP SPT={random.randint(30000, 60000)} DPT={port} WINDOW=14600 RES=0x00 SYN URGP=0"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="kernel", message=msg, format=LogFormat.SYSLOG)

class FullTcpConnectScan(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.5: return None
        target = self.hosts[0]
        src = f"172.16.0.{random.randint(200, 210)}"
        port = random.randint(1, 1024)
        msg = f"Connection from {src}:{random.randint(40000,50000)} to {target.ip_address}:{port} (tcp_wrappers) REFUSED"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="xinetd", message=msg, format=LogFormat.SYSLOG)

class UdpPortScan(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.6: return None
        target = self.hosts[0]
        src = f"172.16.0.{random.randint(200, 210)}"
        msg = f"ICMP {target.ip_address} udp port {random.randint(1, 65535)} unreachable from {src}"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="kernel", message=msg, format=LogFormat.SYSLOG)

class SshBruteForce(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0): return None
        target = self.hosts[0]
        user = random.choice(["root", "admin", "user", "test"])
        src = "203.0.113.88"
        msg = f"Failed password for {user} from {src} port {random.randint(30000,60000)} ssh2"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="sshd", message=msg, level="ERROR", format=LogFormat.SYSLOG)

class FtpBruteForce(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.9: return None
        target = self.hosts[0]
        user = random.choice(["ftp", "admin", "anonymous"])
        msg = f"FTP login failed for user {user} from 203.0.113.88"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="vsftpd", message=msg, format=LogFormat.SYSLOG)

class RdpBruteForce(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.8: return None
        target = self.hosts[0]
        # Event ID 4625 for Windows
        msg = f"EventID=4625 SuccessAudit=0 LogonType=10 User='Administrator' Domain='WORKGROUP' Workstation='{target.hostname}' Status='0xC000006A'"
        return LogEntry(timestamp=timestamp, host=target.hostname, service="Security", message=msg, format=LogFormat.SYSLOG)

class TelnetLoginAttempts(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.5: return None
        target = self.hosts[0]
        msg = f"telnetd: ttloop: peer died: EOF" # Often seen in telnet brute force scripts
        return LogEntry(timestamp=timestamp, host=target.hostname, service="telnetd", message=msg, format=LogFormat.SYSLOG)

class WebLoginBruteForce(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0): return None
        target = self.hosts[0]
        src = "203.0.113.99"
        user_list = ["admin", "administrator", "root", "webmaster"]
        path = "/admin/login.php"
        msg = f'{src} - - [{timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")}] "POST {path} HTTP/1.1" 401 532 "-" "Mozilla/5.0" [User: {random.choice(user_list)}]'
        return LogEntry(timestamp=timestamp, host=target.hostname, service="nginx", message=msg, format=LogFormat.NGINX_ACCESS)

class IcmpFlood(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0) * 0.9: return None
        target = self.hosts[0]
        src = f"203.0.113.{random.randint(10,200)}"
        msg = f"kernel: possible SYN flooding on port 80. Sending cookies." # Often correlated with flood protections
        return LogEntry(timestamp=timestamp, host=target.hostname, service="kernel", message=msg, level="WARN", format=LogFormat.SYSLOG)

class HttpFloodDoS(AttackGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > (self.intensity / 100.0): return None
        target = self.hosts[0]
        src = f"198.51.100.{random.randint(10,250)}"
        ua = random.choice(["ApacheBench/2.3", "Python-urllib/3.8", "Go-http-client/1.1"])
        msg = f'{src} - - [{timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")}] "GET / HTTP/1.1" 200 1024 "-" "{ua}"'
        return LogEntry(timestamp=timestamp, host=target.hostname, service="httpd", message=msg, format=LogFormat.APACHE_CLF)
