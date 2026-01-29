from ..generators.active import *
from ..generators.passive import *
from ..generators.malware import *
from ..generators.exfil import *
from ..generators.identity import *
from ..generators.insider import *
from ..generators.network import *
from ..generators.infra import *
from ..generators.intel import *
from ..generators.deception import *

# Mapping string names to classes
ATTACK_REGISTRY = {
    # Active
    "TCP SYN Port Scan": TcpSynScan,
    "Full TCP Connect Scan": FullTcpConnectScan,
    "UDP Port Scan": UdpPortScan,
    "SSH Brute Force": SshBruteForce,
    "FTP Brute Force": FtpBruteForce,
    "RDP Brute Force": RdpBruteForce,
    "Telnet Login Attempts": TelnetLoginAttempts,
    "Web Login Brute Force": WebLoginBruteForce,
    "ICMP Flood": IcmpFlood,
    "HTTP Flood (L7 DoS)": HttpFloodDoS,

    # Passive
    "Slow Port Scan (Low & Slow)": SlowPortScan,
    "Credential Spraying": CredentialSpraying,
    "Password Guessing (Low Frequency)": PasswordGuessingLowFreq,
    "Network Fingerprinting": NetworkFingerprinting,
    "Passive OS Detection": PassiveOsDetection,
    "Banner Grabbing": BannerGrabbing,
    "SMB Enumeration": SmbEnumeration,
    "LDAP Enumeration": LdapEnumeration,
    "DNS Zone Walking": DnsZoneWalking,
    "ARP Spoofing Attempt": ArpSpoofing,

    # Malware
    "Command & Control (C2) Beaconing": C2Beaconing,
    "DNS-based C2": DnsBasedC2,
    "HTTPS Encrypted C2": HttpsEncryptedC2,
    "Dropper Download Detected": DropperDownload,
    "Malware Callback After Execution": MalwareCallback,
    "Suspicious User-Agent (malware UA)": SuspiciousUserAgent,
    "Binary Download from Unknown Domain": BinaryDownloadUnknown,
    "LOLBins Abuse (PowerShell, CertUtil)": LolBinsAbuse,
    "Process Injection Activity": ProcessInjection,
    "Repeated Failed AV Scans (evasion)": FailedAvScans,

    # Exfil
    "DNS Tunneling": DnsTunneling,
    "ICMP Tunneling": IcmpTunneling,
    "HTTP POST Exfiltration": HttpPostExfil,
    "FTP Data Dump": FtpDataDump,
    "Cloud Storage Exfiltration": CloudStorageExfil,
    "Large Outbound Data Spike": LargeOutboundSpike,
    "Slow Data Drip Exfiltration": SlowDataDrip,
    "Exfil via Email Attachment": ExfilEmail,
    "Base64 Encoded Payload Transfer": Base64Transfer,
    "Compression Before Exfiltration": CompressedExfil,

    # Identity
    "Off-hours Login": OffHoursLogin,
    "Login from New Country": NewCountryLogin,
    "Impossible Travel Login": ImpossibleTravel,
    "Privileged Account Abuse": PrivilegedAbuse,
    "Admin Account Created": AdminCreated,
    "Disabled Account Login Attempt": DisabledLogin,
    "MFA Bypass Attempt": MfaBypass,
    "Service Account Misuse": ServiceAccountMisuse,
    "Excessive Failed Auth Attempts": ExcessiveFailedAuth,
    "Token Reuse Detected": TokenReuse,

    # Insider
    "Access to Restricted Category Website": RestrictedWebsite,
    "Shadow IT Cloud Upload": ShadowItUpload,
    "Unauthorized VPN Usage": UnauthorizedVpn,
    "USB Tethering Detected": UsbTethering,
    "Internal Port Scanning": InternalPortScan,
    "Database Access Outside Role": DatabaseRoleAbuse,
    "File Server Access Spike": FileServerSpike,
    "Source Code Repository Download": RepoDownload,
    "Backup Server Access": BackupAccess,
    "Security Tool Tampering": SecurityToolTamper,
    
    # Network
    "Beaconing at Fixed Intervals": BeaconingFixedInterval,
    "Unusual Protocol Usage": UnusualProtocol,
    "Traffic on Uncommon Ports": UncommonPorts,
    "Abnormal Session Duration": AbnormalSessionDuration,
    "Abnormal Packet Size": AbnormalPacketSize,
    "Sudden Bandwidth Spike": BandwidthSpike,
    "Long-Lived TCP Connections": LongLivedTcp,
    "Abnormal DNS Query Length": AbnormalDnsLen,
    "Repeated NXDOMAIN Responses": RepeatedNxdomain,
    "Asymmetric Traffic Patterns": AsymmetricTraffic,
    
    # Infra
    "SMBv1 Traffic Detected": Smbv1Detected,
    "Telnet Allowed": TelnetAllowed,
    "Open Management Interface": OpenManagementInterface,
    "Firewall Rule Modified": FirewallRuleMod,
    "Policy Bypass Detected": PolicyBypass,
    "Logging Disabled": LoggingDisabled,
    "IDS Signature Disabled": IdsSignatureDisabled,
    "Default Credentials Usage": DefaultCreds,
    "Open RDP to Internet": OpenRdpInternet,
    "Expired Certificate in Use": ExpiredCert,

    # Intel
    "Known Malicious IP Communication": MaliciousIp,
    "TOR Exit Node Traffic": TorExitNode,
    "Bulletproof Hosting ASN Traffic": BulletproofHosting,
    "Newly Registered Domain Access": NewlyRegisteredDomain,
    "Domain Generation Algorithm (DGA)": DgaDomain,
    "Sinkholed Domain Access": SinkholedDomain,
    "Malware Hash Seen": MalwareHashSeen,
    "IOC Match from Feed": IocMatch,
    "IP Reputation Drop": IpReputationDrop,
    "Repeated Blocked Threat Intel Hits": BlockedIntelHits,
    
    # Deception
    "Honeytoken File Access": HoneytokenFileAccess,
    "Honeypot SSH Login": HoneypotSshLogin,
    "Fake Admin Account Login": FakeAdminLogin,
    "Canary DNS Triggered": CanaryDns,
    "Fake API Key Used": FakeApiKeyUsed,
    "Decoy Server Access": DecoyServerAccess,
    "Credential Trap Triggered": CredentialTrap,
    "Hidden Share Accessed": HiddenShareAccess,
    "Fake Backup Access": FakeBackupAccess,
    "Sandbox Evasion Behavior": SandboxEvasion,
}
