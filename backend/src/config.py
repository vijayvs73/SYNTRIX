from pydantic import BaseModel, Field
from typing import List, Dict, Optional
from .models import OSType, DeviceType

class AnomalyConfig(BaseModel):
    name: str
    enabled: bool = False
    intensity: int = Field(default=50, ge=0, le=100) # 0-100%

class DeviceConfig(BaseModel):
    type: DeviceType
    count: int = Field(default=1, ge=0, le=50)
    enabled: bool = True

class SimulationConfig(BaseModel):
    duration_seconds: int = 60
    events_per_second: int = 40
    anomalies: List[AnomalyConfig] = []

    
    # Device configuration
    devices: List[DeviceConfig] = [
        DeviceConfig(type=DeviceType.SERVER, count=5),       # DC, DB, Web, App, Mail
        DeviceConfig(type=DeviceType.WORKSTATION, count=15), # HR, Sales, Dev, etc.
        DeviceConfig(type=DeviceType.IOT_DEVICE, count=25),  # Sensors, Cameras
        DeviceConfig(type=DeviceType.MOBILE, count=10),      # Guest Wifi
        DeviceConfig(type=DeviceType.FIREWALL, count=2),     # Core Network
    ]
    
    user_count: int = 10
    infinite_mode: bool = False
    
    # Internal usage
    seed: Optional[int] = None

    
    @property
    def host_count(self) -> int:
        """Calculate total host count from device configs"""
        return sum(d.count for d in self.devices if d.enabled)
