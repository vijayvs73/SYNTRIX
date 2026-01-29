from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum
from datetime import datetime

class OSType(str, Enum):
    LINUX = "linux"
    WINDOWS = "windows"
    MACOS = "macos"
    IOT = "iot"

class DeviceType(str, Enum):
    SERVER = "SERVER"
    WORKSTATION = "WORKSTATION"
    IOT_DEVICE = "IOT_DEVICE"
    FIREWALL = "FIREWALL"
    ROUTER = "ROUTER"
    MOBILE = "MOBILE"


class Host(BaseModel):
    hostname: str
    ip_address: str
    mac_address: str
    os_type: OSType
    device_type: DeviceType

class User(BaseModel):
    username: str
    role: str = "user"  # user, admin, service_account

class LogFormat(str, Enum):
    SYSLOG = "syslog"
    APACHE_CLF = "apache_clf"
    NGINX_ACCESS = "nginx_access"
    JSON = "json"

class LogEntry(BaseModel):
    timestamp: datetime
    host: str
    service: str
    message: str
    level: str = "INFO"
    format: LogFormat = LogFormat.SYSLOG
    
    def to_string(self) -> str:
        return self.message
