import React, { useState } from 'react';
import { ShieldAlert, ChevronDown, ChevronRight, Zap, ToggleLeft, ToggleRight, Search } from 'lucide-react';

const CATEGORIES = {
    "active": { label: "Active Network", icon: "🔴", color: "text-red-400" },
    "passive": { label: "Passive/Stealth", icon: "🟠", color: "text-orange-400" },
    "malware": { label: "Malware", icon: "🟡", color: "text-yellow-400" },
    "exfil": { label: "Exfiltration", icon: "🔵", color: "text-blue-400" },
    "identity": { label: "Identity", icon: "🟣", color: "text-purple-400" },
    "insider": { label: "Insider", icon: "🟤", color: "text-amber-600" },
    "network": { label: "Net Anomaly", icon: "⚫", color: "text-gray-400" },
    "infra": { label: "Infrastructure", icon: "🔻", color: "text-pink-400" },
    "intel": { label: "Threat Intel", icon: "🧠", color: "text-cyan-400" },
    "deception": { label: "Deception", icon: "🟢", color: "text-green-400" }
};

const ATTACK_MAPPING = {
    "TCP SYN Port Scan": "active", "Full TCP Connect Scan": "active", "UDP Port Scan": "active",
    "SSH Brute Force": "active", "FTP Brute Force": "active", "RDP Brute Force": "active",
    "Telnet Login Attempts": "active", "Web Login Brute Force": "active", "ICMP Flood": "active",
    "HTTP Flood (L7 DoS)": "active",

    "Slow Port Scan (Low & Slow)": "passive", "Credential Spraying": "passive",
    "Password Guessing (Low Frequency)": "passive", "Network Fingerprinting": "passive",
    "Passive OS Detection": "passive", "Banner Grabbing": "passive", "SMB Enumeration": "passive",
    "LDAP Enumeration": "passive", "DNS Zone Walking": "passive", "ARP Spoofing Attempt": "passive",

    "Command & Control (C2) Beaconing": "malware", "DNS-based C2": "malware",
    "HTTPS Encrypted C2": "malware", "Dropper Download Detected": "malware",
    "Malware Callback After Execution": "malware", "Suspicious User-Agent (malware UA)": "malware",
    "Binary Download from Unknown Domain": "malware", "LOLBins Abuse (PowerShell, CertUtil)": "malware",
    "Process Injection Activity": "malware", "Repeated Failed AV Scans (evasion)": "malware",

    "DNS Tunneling": "exfil", "ICMP Tunneling": "exfil", "HTTP POST Exfiltration": "exfil",
    "FTP Data Dump": "exfil", "Cloud Storage Exfiltration": "exfil", "Large Outbound Data Spike": "exfil",
    "Slow Data Drip Exfiltration": "exfil", "Exfil via Email Attachment": "exfil",
    "Base64 Encoded Payload Transfer": "exfil", "Compression Before Exfiltration": "exfil",

    "Off-hours Login": "identity", "Login from New Country": "identity", "Impossible Travel Login": "identity",
    "Privileged Account Abuse": "identity", "Admin Account Created": "identity",
    "Disabled Account Login Attempt": "identity", "MFA Bypass Attempt": "identity",
    "Service Account Misuse": "identity", "Excessive Failed Auth Attempts": "identity",
    "Token Reuse Detected": "identity",

    "Access to Restricted Category Website": "insider", "Shadow IT Cloud Upload": "insider",
    "Unauthorized VPN Usage": "insider", "USB Tethering Detected": "insider",
    "Internal Port Scanning": "insider", "Database Access Outside Role": "insider",
    "File Server Access Spike": "insider", "Source Code Repository Download": "insider",
    "Backup Server Access": "insider", "Security Tool Tampering": "insider",

    "Beaconing at Fixed Intervals": "network", "Unusual Protocol Usage": "network",
    "Traffic on Uncommon Ports": "network", "Abnormal Session Duration": "network",
    "Abnormal Packet Size": "network", "Sudden Bandwidth Spike": "network",
    "Long-Lived TCP Connections": "network", "Abnormal DNS Query Length": "network",
    "Repeated NXDOMAIN Responses": "network", "Asymmetric Traffic Patterns": "network",

    "SMBv1 Traffic Detected": "infra", "Telnet Allowed": "infra", "Open Management Interface": "infra",
    "Firewall Rule Modified": "infra", "Policy Bypass Detected": "infra", "Logging Disabled": "infra",
    "IDS Signature Disabled": "infra", "Default Credentials Usage": "infra",
    "Open RDP to Internet": "infra", "Expired Certificate in Use": "infra",

    "Known Malicious IP Communication": "intel", "TOR Exit Node Traffic": "intel",
    "Bulletproof Hosting ASN Traffic": "intel", "Newly Registered Domain Access": "intel",
    "Domain Generation Algorithm (DGA)": "intel", "Sinkholed Domain Access": "intel",
    "Malware Hash Seen": "intel", "IOC Match from Feed": "intel", "IP Reputation Drop": "intel",
    "Repeated Blocked Threat Intel Hits": "intel",

    "Honeytoken File Access": "deception", "Honeypot SSH Login": "deception",
    "Fake Admin Account Login": "deception", "Canary DNS Triggered": "deception",
    "Fake API Key Used": "deception", "Decoy Server Access": "deception",
    "Credential Trap Triggered": "deception", "Hidden Share Accessed": "deception",
    "Fake Backup Access": "deception", "Sandbox Evasion Behavior": "deception",
};

const AttackMatrix = ({ config, setConfig }) => {
    const [expanded, setExpanded] = useState(null);
    const [searchTerm, setSearchTerm] = useState('');

    const toggleAttack = (name) => {
        const newAnomalies = config.anomalies.map(a =>
            a.name === name ? { ...a, enabled: !a.enabled } : a
        );
        setConfig({ ...config, anomalies: newAnomalies });
    };

    const updateIntensity = (name, val) => {
        const newAnomalies = config.anomalies.map(a =>
            a.name === name ? { ...a, intensity: parseInt(val) } : a
        );
        setConfig({ ...config, anomalies: newAnomalies });
    };

    const toggleCategory = (catKey) => {
        const items = grouped[catKey] || [];
        const allEnabled = items.every(i => i.enabled);

        const newAnomalies = config.anomalies.map(a => {
            if (ATTACK_MAPPING[a.name] === catKey) {
                return { ...a, enabled: !allEnabled };
            }
            return a;
        });
        setConfig({ ...config, anomalies: newAnomalies });
    };

    const grouped = {};
    if (config.anomalies) {
        config.anomalies.forEach(a => {
            const cat = ATTACK_MAPPING[a.name];
            if (cat) {
                if (!grouped[cat]) grouped[cat] = [];
                grouped[cat].push(a);
            }
        });
    }

    const enabledCount = config.anomalies.filter(a => a.enabled).length;

    const filteredGroups = {};
    Object.entries(grouped).forEach(([catKey, items]) => {
        const filtered = items.filter(item =>
            item.name.toLowerCase().includes(searchTerm.toLowerCase())
        );
        if (filtered.length > 0) {
            filteredGroups[catKey] = filtered;
        }
    });

    return (
        <div className="glass-panel rounded-xl flex flex-col h-full overflow-hidden">
            {/* Header */}
            <div className="p-3 border-b border-white/10 bg-gradient-to-r from-soc-danger/10 to-transparent shrink-0">
                <div className="flex items-center justify-between mb-3">
                    <div className="flex items-center gap-2">
                        <ShieldAlert className="text-soc-danger" size={18} />
                        <div>
                            <h2 className="text-sm font-display font-bold text-white tracking-wide">THREAT VECTORS</h2>
                            <p className="text-[10px] text-soc-muted font-mono leading-none">
                                {enabledCount} active
                            </p>
                        </div>
                    </div>
                </div>

                {/* Search */}
                <div className="relative">
                    <Search size={14} className="absolute left-2.5 top-1/2 -translate-y-1/2 text-soc-muted" />
                    <input
                        type="text"
                        placeholder="Search attacks..."
                        value={searchTerm}
                        onChange={(e) => setSearchTerm(e.target.value)}
                        className="w-full bg-black/40 border border-white/10 rounded pl-9 pr-3 py-2 text-xs text-white font-mono placeholder:text-soc-muted/50 focus:border-soc-accent/50 focus:ring-1 focus:ring-soc-accent/20 outline-none transition-all"
                    />
                </div>
            </div>

            {/* Categories */}
            <div className="flex-1 overflow-y-auto p-2 space-y-2 scrollbar-hide">
                {Object.entries(CATEGORIES).map(([catKey, catInfo]) => {
                    const items = filteredGroups[catKey] || [];
                    if (items.length === 0 && searchTerm) return null;

                    const allItems = grouped[catKey] || [];
                    const isExpanded = expanded === catKey || searchTerm.length > 0;
                    const activeInCategory = allItems.filter(i => i.enabled).length;
                    const allEnabled = allItems.length > 0 && allItems.every(i => i.enabled);

                    return (
                        <div key={catKey} className="border border-white/5 rounded-lg overflow-hidden bg-black/20 hover:border-white/10 transition-all">
                            {/* Category Header */}
                            <div className="flex items-center gap-2 p-2 bg-black/30">
                                <button
                                    onClick={() => setExpanded(expanded === catKey ? null : catKey)}
                                    className="flex-1 flex items-center gap-2 text-left"
                                >
                                    <div className="flex items-center gap-2">
                                        {isExpanded ? <ChevronDown size={14} className="text-soc-muted" /> : <ChevronRight size={14} className="text-soc-muted" />}
                                        <span className="text-lg">{catInfo.icon}</span>
                                    </div>
                                    <div className="flex-1 flex items-center gap-2">
                                        <span className={`font-mono text-xs font-bold uppercase tracking-wider ${catInfo.color}`}>
                                            {catInfo.label}
                                        </span>
                                        {activeInCategory > 0 && (
                                            <span className="px-2 py-0.5 bg-soc-accent/20 text-soc-accent text-[10px] font-mono rounded">
                                                {activeInCategory}
                                            </span>
                                        )}
                                    </div>
                                </button>

                                <button
                                    onClick={() => toggleCategory(catKey)}
                                    className={`p-1.5 rounded transition-all ${allEnabled
                                        ? 'bg-soc-accent/20 text-soc-accent'
                                        : 'bg-white/5 text-soc-muted hover:bg-white/10'
                                        }`}
                                    title={allEnabled ? 'Disable all' : 'Enable all'}
                                >
                                    {allEnabled ? <ToggleRight size={16} /> : <ToggleLeft size={16} />}
                                </button>
                            </div>

                            {/* Attack List */}
                            {isExpanded && (
                                <div className="p-2 space-y-1 bg-black/40 border-t border-white/5">
                                    {items.map((state) => (
                                        <div key={state.name} className={`group p-2 rounded transition-all ${state.enabled
                                            ? 'bg-gradient-to-r from-soc-accent/10 to-transparent border border-soc-accent/30'
                                            : 'bg-transparent hover:bg-white/5 border border-transparent'
                                            }`}>
                                            <div className="flex items-center gap-3">
                                                <button
                                                    onClick={() => toggleAttack(state.name)}
                                                    className={`relative w-8 h-4 rounded-full transition-all shrink-0 ${state.enabled
                                                        ? 'bg-soc-accent'
                                                        : 'bg-white/10'
                                                        }`}
                                                >
                                                    <div className={`absolute top-0.5 w-3 h-3 bg-white rounded-full transition-all shadow-sm ${state.enabled ? 'left-[18px]' : 'left-0.5'
                                                        }`} />
                                                </button>

                                                <span className={`text-[10px] font-mono leading-tight flex-1 ${state.enabled ? 'text-white font-semibold' : 'text-soc-muted'
                                                    }`}>
                                                    {state.name}
                                                </span>
                                            </div>

                                            {state.enabled && (
                                                <div className="flex items-center gap-3 mt-2 ml-11">
                                                    <Zap size={12} className="text-soc-warning shrink-0" />
                                                    <div className="flex-1 relative h-1.5 bg-black/60 rounded-full overflow-hidden">
                                                        <input
                                                            type="range"
                                                            min="0"
                                                            max="100"
                                                            value={state.intensity}
                                                            onChange={(e) => updateIntensity(state.name, e.target.value)}
                                                            className="absolute inset-0 w-full h-full opacity-0 cursor-pointer z-10"
                                                        />
                                                        <div
                                                            className="h-full bg-gradient-to-r from-soc-warning via-soc-danger to-red-600 rounded-full transition-all"
                                                            style={{ width: `${state.intensity}%` }}
                                                        />
                                                    </div>
                                                    <span className="text-[9px] font-mono text-soc-accent w-6 text-right font-bold">
                                                        {state.intensity}%
                                                    </span>
                                                </div>
                                            )}
                                        </div>
                                    ))}
                                </div>
                            )}
                        </div>
                    );
                })}
            </div>

            {/* Footer */}
            <div className="p-3 border-t border-white/10 bg-black/40 shrink-0">
                <div className="flex gap-2">
                    <button
                        onClick={() => setConfig({ ...config, anomalies: config.anomalies.map(a => ({ ...a, enabled: true })) })}
                        className="flex-1 py-1.5 bg-soc-success/20 text-soc-success text-xs font-mono rounded hover:bg-soc-success/30 transition-colors"
                    >
                        Enable All
                    </button>
                    <button
                        onClick={() => setConfig({ ...config, anomalies: config.anomalies.map(a => ({ ...a, enabled: false })) })}
                        className="flex-1 py-1.5 bg-soc-danger/20 text-soc-danger text-xs font-mono rounded hover:bg-soc-danger/30 transition-colors"
                    >
                        Disable All
                    </button>
                </div>
            </div>
        </div>
    );
};

export default AttackMatrix;
