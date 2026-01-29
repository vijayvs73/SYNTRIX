import React, { useState, useEffect, useRef } from 'react';
import { BrowserRouter as Router, Routes, Route, Link, useLocation } from 'react-router-dom';
import { LayoutDashboard, Activity, Home } from 'lucide-react';

import { HomeDashboard } from './components/HomeDashboard';
import { LiveTrafficDashboard } from './components/LiveTrafficDashboard';
import { ControllerDashboard } from './components/ControllerDashboard';

const ALL_ANOMALIES_NAMES = [
  "TCP SYN Port Scan", "Full TCP Connect Scan", "UDP Port Scan", "SSH Brute Force",
  "FTP Brute Force", "RDP Brute Force", "Telnet Login Attempts", "Web Login Brute Force",
  "ICMP Flood", "HTTP Flood (L7 DoS)",
  "Slow Port Scan (Low & Slow)", "Credential Spraying", "Password Guessing (Low Frequency)",
  "Network Fingerprinting", "Passive OS Detection", "Banner Grabbing", "SMB Enumeration",
  "LDAP Enumeration", "DNS Zone Walking", "ARP Spoofing Attempt",
  "Command & Control (C2) Beaconing", "DNS-based C2", "HTTPS Encrypted C2",
  "Dropper Download Detected", "Malware Callback After Execution",
  "Suspicious User-Agent (malware UA)", "Binary Download from Unknown Domain",
  "LOLBins Abuse (PowerShell, CertUtil)", "Process Injection Activity",
  "Repeated Failed AV Scans (evasion)",
  "DNS Tunneling", "ICMP Tunneling", "HTTP POST Exfiltration", "FTP Data Dump",
  "Cloud Storage Exfiltration", "Large Outbound Data Spike", "Slow Data Drip Exfiltration",
  "Exfil via Email Attachment", "Base64 Encoded Payload Transfer",
  "Compression Before Exfiltration",
  "Off-hours Login", "Login from New Country", "Impossible Travel Login",
  "Privileged Account Abuse", "Admin Account Created", "Disabled Account Login Attempt",
  "MFA Bypass Attempt", "Service Account Misuse", "Excessive Failed Auth Attempts",
  "Token Reuse Detected",
  "Access to Restricted Category Website", "Shadow IT Cloud Upload", "Unauthorized VPN Usage",
  "USB Tethering Detected", "Internal Port Scanning", "Database Access Outside Role",
  "File Server Access Spike", "Source Code Repository Download", "Backup Server Access",
  "Security Tool Tampering",
  "Beaconing at Fixed Intervals", "Unusual Protocol Usage", "Traffic on Uncommon Ports",
  "Abnormal Session Duration", "Abnormal Packet Size", "Sudden Bandwidth Spike",
  "Long-Lived TCP Connections", "Abnormal DNS Query Length", "Repeated NXDOMAIN Responses",
  "Asymmetric Traffic Patterns",
  "SMBv1 Traffic Detected", "Telnet Allowed", "Open Management Interface",
  "Firewall Rule Modified", "Policy Bypass Detected", "Logging Disabled",
  "IDS Signature Disabled", "Default Credentials Usage", "Open RDP to Internet",
  "Expired Certificate in Use",
  "Known Malicious IP Communication", "TOR Exit Node Traffic", "Bulletproof Hosting ASN Traffic",
  "Newly Registered Domain Access", "Domain Generation Algorithm (DGA)", "Sinkholed Domain Access",
  "Malware Hash Seen", "IOC Match from Feed", "IP Reputation Drop", "Repeated Blocked Threat Intel Hits",
  "Honeytoken File Access", "Honeypot SSH Login", "Fake Admin Account Login",
  "Canary DNS Triggered", "Fake API Key Used", "Decoy Server Access", "Credential Trap Triggered",
  "Hidden Share Accessed", "Fake Backup Access", "Sandbox Evasion Behavior"
];

const INITIAL_ANOMALIES = ALL_ANOMALIES_NAMES.map(name => ({ name, enabled: false, intensity: 50 }));

const INITIAL_DEVICES = [
  { type: 'SERVER', count: 3, enabled: true },
  { type: 'WORKSTATION', count: 5, enabled: true },
  { type: 'IOT_DEVICE', count: 10, enabled: true },
  { type: 'MOBILE', count: 0, enabled: false }
];

function NavLink({ to, icon: Icon, label }) {
  const location = useLocation();
  const isActive = location.pathname === to;

  return (
    <Link to={to} className={`flex items-center gap-3 px-4 py-3 border-l-2 transition-all duration-300 ${isActive ? 'border-soc-accent bg-soc-accent/10 text-white' : 'border-transparent text-soc-muted hover:text-white hover:bg-white/5'}`}>
      <Icon size={18} />
      <span className="font-mono text-xs tracking-wider uppercase">{label}</span>
    </Link>
  )
}

function App() {
  const [config, setConfig] = useState({
    duration: 60,
    events_per_second: 40,

    anomalies: INITIAL_ANOMALIES,
    devices: INITIAL_DEVICES
  });
  const [isGenerating, setIsGenerating] = useState(false);
  const [logs, setLogs] = useState([]);
  const [downloadJobId, setDownloadJobId] = useState(null);
  const [isExporting, setIsExporting] = useState(false);
  const [eps, setEps] = useState(0);
  const ws = useRef(null);
  const reconnectTimer = useRef(null);

  const startSimulation = () => {
    setIsGenerating(true);
    setLogs([]);
    connectWebSocket();
  };

  const connectWebSocket = () => {
    try {
      ws.current = new WebSocket('ws://localhost:8000/ws/live');

      ws.current.onopen = () => {
        console.log('WebSocket connected');
        ws.current.send(JSON.stringify(config));
      };

      ws.current.onmessage = (event) => {
        const data = JSON.parse(event.data);
        setLogs(prev => {
          const update = [...prev.slice(-200), data];
          return update;
        });

        const isAnomaly = data.message.includes('ERROR') || data.message.includes('ALERT') || data.message.includes('CRITICAL');
        setEps(prev => Math.floor(prev * 0.9 + (isAnomaly ? 20 : 5)));
      };

      ws.current.onclose = () => {
        console.log('WebSocket closed');
        setIsGenerating(false);
      };

      ws.current.onerror = (error) => {
        console.error('WebSocket error:', error);
      };
    } catch (e) {
      console.error("Connection Failed", e);
      setIsGenerating(false);
    }
  };

  const stopSimulation = () => {
    if (reconnectTimer.current) {
      clearTimeout(reconnectTimer.current);
    }
    if (ws.current) {
      ws.current.close();
    }
    setIsGenerating(false);
  }

  const handleExport = async () => {
    setIsExporting(true);
    try {
      const res = await fetch('http://localhost:8000/api/create_dataset', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(config)
      });
      const data = await res.json();
      setDownloadJobId(data.job_id);

      const interval = setInterval(async () => {
        const checkRes = await fetch(`http://localhost:8000/api/download/${data.job_id}`);
        if (checkRes.ok) {
          clearInterval(interval);
          const blob = await checkRes.blob();
          const url = window.URL.createObjectURL(blob);
          const a = document.createElement('a');
          a.href = url;
          a.download = "syntrix_logs.zip";
          document.body.appendChild(a);
          a.click();
          window.URL.revokeObjectURL(url);
          setIsExporting(false);
          setDownloadJobId(null);
        }
      }, 2000);

    } catch (e) {
      console.error(e);
      setIsExporting(false);
    }
  };

  useEffect(() => {
    return () => {
      if (ws.current) {
        ws.current.close();
      }
      if (reconnectTimer.current) {
        clearTimeout(reconnectTimer.current);
      }
    };
  }, []);

  return (
    <Router>
      <div className="flex h-screen bg-soc-bg text-soc-text overflow-hidden font-sans selection:bg-soc-accent/30 bg-grid-tech">
        {/* Sidebar */}
        <div className="w-64 flex flex-col border-r border-soc-border bg-soc-panel z-20 shadow-2xl">
          <div className="h-16 flex items-center px-6 border-b border-soc-border gap-3">
            <div className="w-8 h-8 rounded bg-gradient-to-br from-soc-accent to-blue-600 flex items-center justify-center shadow-lg shadow-soc-accent/20">
              <Activity className="text-black" size={20} />
            </div>
            <div>
              <h1 className="font-display font-bold text-lg text-white tracking-wider leading-none">SYNTRIX</h1>
              <span className="text-[10px] text-soc-muted tracking-[0.2em] font-mono">SOC ENGINE</span>
            </div>
          </div>

          <div className="flex-1 py-6 px-3 space-y-1">
            <NavLink to="/" icon={Home} label="Overview" />
            <NavLink to="/controller" icon={LayoutDashboard} label="Mission Control" />
            <NavLink to="/metrics" icon={Activity} label="Live Telemetry" />
          </div>

          <div className="p-4 border-t border-soc-border bg-soc-bg/30">
            <div className="bg-soc-surface rounded p-3 flex items-center gap-3 border border-soc-border">
              <div className="relative">
                <div className={`w-2.5 h-2.5 rounded-full ${isGenerating ? 'bg-soc-success animate-pulse' : 'bg-soc-danger'}`} />
                {isGenerating && <div className="absolute inset-0 rounded-full bg-soc-success animate-ping opacity-75" />}
              </div>
              <div className="flex flex-col">
                <span className="text-[10px] text-soc-muted font-mono tracking-wider">SYSTEM STATUS</span>
                <span className={`text-xs font-bold font-mono ${isGenerating ? 'text-soc-success' : 'text-soc-faint'}`}>
                  {isGenerating ? 'ONLINE' : 'STANDBY'}
                </span>
              </div>
            </div>

          </div>
        </div>

        {/* Main Content */}
        <div className="flex-1 flex flex-col min-w-0 relative z-10">
          <Routes>
            <Route path="/" element={
              <HomeDashboard
                logs={logs}
                config={config}
                isGenerating={isGenerating}
                eps={eps}
              />
            } />
            <Route path="/controller" element={
              <ControllerDashboard
                config={config} setConfig={setConfig}
                startSimulation={startSimulation} stopSimulation={stopSimulation}
                isGenerating={isGenerating}
                logs={logs}
                handleExport={handleExport} isExporting={isExporting}
                eps={eps}
              />
            } />
            <Route path="/metrics" element={
              <LiveTrafficDashboard
                logs={logs}
                isGenerating={isGenerating}
              />
            } />
          </Routes>
        </div>
      </div>
    </Router>

  );
}

export default App;
