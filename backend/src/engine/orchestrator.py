import asyncio
import random
from datetime import datetime, timedelta
from typing import List, Generator, AsyncGenerator
from ..models import Host, User, OSType, DeviceType, LogEntry
from ..config import SimulationConfig
from ..generators.normal import SyslogCronGenerator, WebAccessGenerator
from ..generators.registry import ATTACK_REGISTRY

class Orchestrator:
    def __init__(self, config: SimulationConfig):
        self.config = config
        self.hosts = self._init_hosts()
        self.users = self._init_users()
        self.generators = self._init_generators()
        
    def _init_hosts(self) -> List[Host]:
        hosts = []
        host_ctr = 0

        # Topology Definition
        # We will map generated devices to realistic subnets and naming conventions
        subnets = {
            "SERVERS": "10.0.10.",     # Critical Infrastructure
            "WORKSTATIONS": "10.0.50.", # User Subnets
            "IOT": "10.0.90.",          # IoT/Facilities
            "NETWORK": "10.0.1.",       # Core Network
            "MOBILE": "10.0.60."        # WiFi Guest
        }

        server_roles = ["dc", "web", "db", "app", "mail", "fs"]
        workstation_depts = ["hr", "fin", "dev", "sales", "mkt"]
        iot_types = ["cam", "sensor", "printer", "thermostat", "badge"]

        for device_config in self.config.devices:
            if not device_config.enabled:
                continue
                
            for i in range(device_config.count):
                device_type = device_config.type
                host_ctr += 1
                
                # Default Assignments
                if device_type == DeviceType.SERVER:
                    os_type = OSType.LINUX if random.random() > 0.3 else OSType.WINDOWS
                    role = random.choice(server_roles)
                    hostname = f"{role}-prod-{i+1:02d}"
                    subnet_prefix = subnets["SERVERS"]
                    
                elif device_type == DeviceType.WORKSTATION:
                    os_type = random.choice([OSType.WINDOWS, OSType.MACOS])
                    dept = random.choice(workstation_depts)
                    hostname = f"wkst-{dept}-{i+1:03d}"
                    subnet_prefix = subnets["WORKSTATIONS"]
                    
                elif device_type == DeviceType.IOT_DEVICE:
                    os_type = OSType.IOT
                    role = random.choice(iot_types)
                    hostname = f"{role}-{random.randint(1, 99):02d}"
                    subnet_prefix = subnets["IOT"]
                    
                elif device_type == DeviceType.MOBILE:
                    os_type = random.choice([OSType.LINUX, OSType.IOT])
                    hostname = f"iphone-guest-{i+1:03d}"
                    subnet_prefix = subnets["MOBILE"]

                else: # Network / Firewalls
                    os_type = OSType.LINUX
                    hostname = f"sw-core-{i+1:02d}"
                    subnet_prefix = subnets["NETWORK"]
                
                # IP Generation (Sequential relative to type to maintain density)
                octet = (i % 250) + 10
                ip = f"{subnet_prefix}{octet}"
                
                # Mac Address (OUI based on type for realism)
                # 00:50:56 (VMware), 00:0C:29 (VMware), b8:27:eb (Raspberry Pi)
                if os_type == OSType.IOT:
                    oui = "b8:27:eb" 
                elif device_type == DeviceType.SERVER:
                    oui = "00:50:56"
                else: 
                    oui = f"00:1{random.randint(1,9):01d}:4{random.randint(1,9):01d}"

                mac_addr = f"{oui}:{random.randint(10,99)}:{random.randint(10,99)}:{random.randint(10,99)}"

                hosts.append(Host(
                    hostname=hostname,
                    ip_address=ip,
                    mac_address=mac_addr,
                    os_type=os_type,
                    device_type=device_type
                ))

        # Fallback if no devices configured
        return hosts if hosts else [
            Host(
                hostname="dc-prod-01",
                ip_address="10.0.10.5",
                mac_address="00:50:56:01:02:03",
                os_type=OSType.WINDOWS,
                device_type=DeviceType.SERVER
            )
        ]
        
    def _init_users(self) -> List[User]:
        return [User(username=f"user{i}") for i in range(self.config.user_count)]
        
    def _init_generators(self):
        # Normal Traffic
        gens = [
            SyslogCronGenerator(self.config, self.hosts, self.users),
            WebAccessGenerator(self.config, self.hosts, self.users)
        ]
        
        # Anomalies
        for anomaly in self.config.anomalies:
            if not anomaly.enabled: continue
            
            # Look up class in registry
            generator_class = ATTACK_REGISTRY.get(anomaly.name)
            if generator_class:
                gens.append(generator_class(self.config, self.hosts, self.users, anomaly.intensity))
                
        return gens

    async def generate_stream(self, output_file=None, is_live=True) -> AsyncGenerator[LogEntry, None]:
        """
        Yields logs.
        If is_live=True, runs in real-time (sleeping to match EPS).
        If is_live=False, runs in fast-forward (virtual time) for exports.
        """
        start_time = datetime.now()
        current_virtual_time = start_time
        end_time = start_time + timedelta(seconds=self.config.duration_seconds)
        
        # Calculate time increment per event for virtual time
        target_eps = max(1, self.config.events_per_second)
        time_step = 1.0 / target_eps
        
        event_count = 0
        
        while current_virtual_time < end_time:
            events_generated_in_cycle = 0
            
            # Round-robin through generators
            for gen in self.generators:
                # Generate event with virtual time
                entry = gen.generate_next(current_virtual_time)
                
                if entry:
                    event_count += 1
                    events_generated_in_cycle += 1
                    yield entry
                    
                    # Advance virtual time (1 step per event)
                    current_virtual_time += timedelta(seconds=time_step)
                    
                    # If live mode, we must wait to match wall-clock time
                    if is_live:
                        now = datetime.now()
                        expected_wall_time = start_time + (current_virtual_time - start_time)
                        if expected_wall_time > now:
                            delay = (expected_wall_time - now).total_seconds()
                            if delay > 0.001:
                                await asyncio.sleep(delay)
                    else:
                        # Export mode: Yield occasionally
                        if event_count % 1000 == 0:
                            await asyncio.sleep(0)

            # If no events were generated in this entire cycle, we must advance time 
            # to prevent an infinite loop at the same timestamp.
            if events_generated_in_cycle == 0:
                current_virtual_time += timedelta(milliseconds=10) # Skip 10ms
                await asyncio.sleep(0.001) # Yield to event loop to prevent freeze

            if current_virtual_time >= end_time:
                break
