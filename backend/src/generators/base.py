from abc import ABC, abstractmethod
from typing import List, Optional
from datetime import datetime, timedelta
from faker import Faker
import random
from ..models import Host, User, LogEntry, LogFormat

fake = Faker()

class LogGenerator(ABC):
    def __init__(self, config: 'SimulationConfig', hosts: List[Host], users: List[User]):
        self.config = config
        self.hosts = hosts
        self.users = users
        self.faker = fake

    @abstractmethod
    def generate_next(self, timestamp: datetime) -> Optional[LogEntry]:
        """Produce the next log entry for the given timestamp."""
        pass

class NormalActivity(LogGenerator):
    """Generates background noise/normal traffic."""
    pass

class AttackGenerator(LogGenerator):
    """Base class for specific attacks."""
    def __init__(self, config, hosts, users, intensity: int):
        super().__init__(config, hosts, users)
        self.intensity = intensity # 0-100 scaling factor
