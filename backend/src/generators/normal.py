import random
from typing import Optional
from datetime import datetime
from .base import LogGenerator
from ..models import LogEntry, LogFormat, OSType

class SyslogCronGenerator(LogGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if not self.hosts or random.random() > 0.1: return None
        
        host = random.choice(self.hosts)
        msg = f"CRON[{(random.randint(1000, 9999))}]: (root) CMD (cd / && run-parts --report /etc/cron.hourly)"
        return LogEntry(
            timestamp=timestamp,
            host=host.hostname,
            service="CRON",
            message=msg,
            format=LogFormat.SYSLOG
        )
        
class WebAccessGenerator(LogGenerator):
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        if random.random() > 0.3: return None
        
        # Try to find servers, fall back to any host if no servers
        target_hosts = [h for h in self.hosts if str(h.device_type).upper() == "SERVER"]
        if not target_hosts:
            target_hosts = self.hosts
            
        if not target_hosts: return None
        
        host = random.choice(target_hosts)
        user_agent = self.faker.user_agent()
        path = random.choice(["/index.html", "/contact", "/about", "/api/v1/status", "/login"])
        method = random.choice(["GET", "POST"])
        status = random.choice([200, 200, 200, 301, 404])
        size = random.randint(500, 5000)
        
        # Format date for CLF
        date_str = timestamp.strftime("%d/%b/%Y:%H:%M:%S +0000")
        client_ip = self.faker.ipv4()
        
        msg = f'{client_ip} - - [{date_str}] "{method} {path} HTTP/1.1" {status} {size} "-" "{user_agent}"'
        
        return LogEntry(
            timestamp=timestamp,
            host=host.hostname,
            service="httpd",
            message=msg,
            format=LogFormat.APACHE_CLF
        )

