import React, { useState, useEffect } from 'react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, BarChart, Bar, PieChart, Pie, Cell, Legend } from 'recharts';
import { Activity, Shield, Wifi, TrendingUp, AlertTriangle, CheckCircle, Server, Cpu, HardDrive, Radio } from 'lucide-react';

export const LiveTrafficDashboard = ({ logs, isGenerating }) => {
    const [trafficData, setTrafficData] = useState([]);
    const [metrics, setMetrics] = useState({
        http: 0,
        syslog: 0,
        errors: 0,
        warnings: 0,
        success: 0,
        bandwidth: 0,
        devices: {
            server: 0,
            workstation: 0,
            iot: 0,
            network: 0
        }
    });

    useEffect(() => {
        if (logs.length === 0) return;

        const now = new Date().toLocaleTimeString();
        const recentLogs = logs.slice(-10);

        let errorCount = 0;
        let warningCount = 0;
        let successCount = 0;
        let httpCount = 0;
        let syslogCount = 0;
        let bandwidthAccum = 0;

        const deviceCounts = {
            server: 0,
            workstation: 0,
            iot: 0,
            network: 0
        };

        recentLogs.forEach(log => {
            const msg = log.message.toLowerCase();

            if (msg.includes('error') || msg.includes('404') || msg.includes('500') || msg.includes('critical') || msg.includes('fail')) {
                errorCount++;
            } else if (msg.includes('warn') || msg.includes('alert')) {
                warningCount++;
            } else if (msg.includes('success') || msg.includes('200') || msg.includes('accepted')) {
                successCount++;
            }

            if (msg.includes('http') || msg.includes('get') || msg.includes('post')) {
                httpCount++;
            } else {
                syslogCount++;
            }

            bandwidthAccum += Math.floor(Math.random() * 2048);

            const hostname = log.host || '';
            if (hostname.includes('srv') || hostname.includes('server')) {
                deviceCounts.server++;
            } else if (hostname.includes('ws') || hostname.includes('workstation')) {
                deviceCounts.workstation++;
            } else if (hostname.includes('iot') || hostname.includes('sensor')) {
                deviceCounts.iot++;
            } else {
                deviceCounts.network++;
            }
        });

        setTrafficData(prev => {
            const newPoint = {
                time: now,
                traffic: successCount + warningCount,
                anomalies: errorCount,
                total: recentLogs.length
            };
            return [...prev.slice(-30), newPoint];
        });

        setMetrics(prev => ({
            http: prev.http + httpCount,
            syslog: prev.syslog + syslogCount,
            errors: prev.errors + errorCount,
            warnings: prev.warnings + warningCount,
            success: prev.success + successCount,
            bandwidth: prev.bandwidth + bandwidthAccum,
            devices: {
                server: prev.devices.server + deviceCounts.server,
                workstation: prev.devices.workstation + deviceCounts.workstation,
                iot: prev.devices.iot + deviceCounts.iot,
                network: prev.devices.network + deviceCounts.network
            }
        }));

    }, [logs]);

    const CustomTooltip = ({ active, payload }) => {
        if (active && payload && payload.length) {
            return (
                <div className="bg-black/90 border border-white/20 rounded-lg p-3 backdrop-blur-xl">
                    <p className="text-xs text-soc-muted font-mono mb-1">{payload[0].payload.time}</p>
                    {payload.map((entry, index) => (
                        <p key={index} className="text-xs font-mono" style={{ color: entry.color }}>
                            {entry.name}: {entry.value}
                        </p>
                    ))}
                </div>
            );
        }
        return null;
    };

    const deviceData = [
        { name: 'Servers', value: metrics.devices.server, color: '#00f2ff' },
        { name: 'Workstations', value: metrics.devices.workstation, color: '#00ff9d' },
        { name: 'IoT Devices', value: metrics.devices.iot, color: '#ffb02e' },
        { name: 'Network', value: metrics.devices.network, color: '#ff2a6d' }
    ];

    const totalEvents = metrics.errors + metrics.warnings + metrics.success;
    const healthPercentage = totalEvents > 0 ? Math.round((metrics.success / totalEvents) * 100) : 100;

    return (
        <div className="h-full overflow-y-auto p-4 md:p-6 space-y-4 md:space-y-6">
            {/* Header with Live Indicator */}
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
                <div>
                    <h1 className="text-2xl md:text-3xl font-display font-bold text-white tracking-wider mb-1">LIVE METRICS</h1>
                    <p className="text-xs md:text-sm text-soc-muted font-mono">Real-time traffic analysis & visualization</p>
                </div>
                <div className={`flex items-center gap-2 px-4 py-2 glass-panel rounded-lg self-start md:self-auto border-l-4 ${isGenerating ? 'border-l-soc-success' : 'border-l-soc-danger'
                    }`}>
                    <Radio size={16} className={isGenerating ? 'text-soc-success animate-pulse' : 'text-soc-danger'} />
                    <span className={`text-xs font-mono ${isGenerating ? 'text-soc-success' : 'text-soc-muted'}`}>
                        {isGenerating ? 'LIVE STREAM ACTIVE' : 'AWAITING DATA'}
                    </span>
                </div>
            </div>

            {/* Stats Grid */}
            <div className="grid grid-cols-2 lg:grid-cols-4 gap-3 md:gap-4">
                <div className="glass-panel p-4 md:p-5 rounded-xl border-l-4 border-l-soc-danger hover:scale-105 transition-transform">
                    <div className="flex items-center justify-between mb-2 md:mb-3">
                        <AlertTriangle className="text-soc-danger" size={20} />
                        <span className="text-[10px] md:text-xs font-mono text-soc-muted uppercase">Critical</span>
                    </div>
                    <div className="text-2xl md:text-3xl font-display font-bold text-white">{metrics.errors}</div>
                    <div className="text-[10px] md:text-xs text-soc-danger font-mono mt-1">Error Events</div>
                </div>

                <div className="glass-panel p-4 md:p-5 rounded-xl border-l-4 border-l-soc-warning hover:scale-105 transition-transform">
                    <div className="flex items-center justify-between mb-2 md:mb-3">
                        <Shield className="text-soc-warning" size={20} />
                        <span className="text-[10px] md:text-xs font-mono text-soc-muted uppercase">Alert</span>
                    </div>
                    <div className="text-2xl md:text-3xl font-display font-bold text-white">{metrics.warnings}</div>
                    <div className="text-[10px] md:text-xs text-soc-warning font-mono mt-1">Warning Level</div>
                </div>

                <div className="glass-panel p-4 md:p-5 rounded-xl border-l-4 border-l-soc-success hover:scale-105 transition-transform">
                    <div className="flex items-center justify-between mb-2 md:mb-3">
                        <CheckCircle className="text-soc-success" size={20} />
                        <span className="text-[10px] md:text-xs font-mono text-soc-muted uppercase">Healthy</span>
                    </div>
                    <div className="text-2xl md:text-3xl font-display font-bold text-white">{metrics.success}</div>
                    <div className="text-[10px] md:text-xs text-soc-success font-mono mt-1">Normal Ops</div>
                </div>

                <div className="glass-panel p-4 md:p-5 rounded-xl border-l-4 border-l-soc-accent hover:scale-105 transition-transform">
                    <div className="flex items-center justify-between mb-2 md:mb-3">
                        <Wifi className="text-soc-accent" size={20} />
                        <span className="text-[10px] md:text-xs font-mono text-soc-muted uppercase">Bandwidth</span>
                    </div>
                    <div className="text-2xl md:text-3xl font-display font-bold text-white">{(metrics.bandwidth / 1024).toFixed(1)}</div>
                    <div className="text-[10px] md:text-xs text-soc-accent font-mono mt-1">MB Transferred</div>
                </div>
            </div>

            {/* Main Traffic Chart */}
            <div className="glass-panel p-4 md:p-6 rounded-xl">
                <div className="flex items-center gap-3 mb-4 md:mb-6">
                    <Activity className="text-soc-accent" size={20} />
                    <div>
                        <h3 className="text-base md:text-lg font-display font-bold text-white tracking-wide">NETWORK TRAFFIC AMPLITUDE</h3>
                        <p className="text-[10px] md:text-xs text-soc-muted font-mono">30-second rolling window • Real-time WebSocket feed</p>
                    </div>
                </div>
                <div className="h-64 md:h-80">
                    <ResponsiveContainer width="100%" height="100%">
                        <AreaChart data={trafficData}>
                            <defs>
                                <linearGradient id="colorTraffic" x1="0" y1="0" x2="0" y2="1">
                                    <stop offset="5%" stopColor="#00f2ff" stopOpacity={0.4} />
                                    <stop offset="95%" stopColor="#00f2ff" stopOpacity={0} />
                                </linearGradient>
                                <linearGradient id="colorAnomaly" x1="0" y1="0" x2="0" y2="1">
                                    <stop offset="5%" stopColor="#ff2a6d" stopOpacity={0.4} />
                                    <stop offset="95%" stopColor="#ff2a6d" stopOpacity={0} />
                                </linearGradient>
                            </defs>
                            <CartesianGrid strokeDasharray="3 3" stroke="#1f1f2e" vertical={false} />
                            <XAxis
                                dataKey="time"
                                stroke="#52525b"
                                style={{ fontSize: '10px', fontFamily: 'JetBrains Mono' }}
                                tickLine={false}
                            />
                            <YAxis
                                stroke="#52525b"
                                style={{ fontSize: '10px', fontFamily: 'JetBrains Mono' }}
                                tickLine={false}
                            />
                            <Tooltip content={<CustomTooltip />} />
                            <Area
                                type="monotone"
                                dataKey="traffic"
                                stroke="#00f2ff"
                                strokeWidth={2}
                                fill="url(#colorTraffic)"
                                name="Normal Traffic"
                                isAnimationActive={false}
                            />
                            <Area
                                type="monotone"
                                dataKey="anomalies"
                                stroke="#ff2a6d"
                                strokeWidth={2}
                                fill="url(#colorAnomaly)"
                                name="Anomalies"
                                isAnimationActive={false}
                            />
                        </AreaChart>
                    </ResponsiveContainer>
                </div>
            </div>

            {/* Bottom Grid */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-4 md:gap-6">
                {/* Protocol Distribution */}
                <div className="glass-panel p-4 md:p-6 rounded-xl">
                    <div className="flex items-center gap-3 mb-4 md:mb-6">
                        <TrendingUp className="text-soc-success" size={20} />
                        <div>
                            <h3 className="text-base md:text-lg font-display font-bold text-white tracking-wide">PROTOCOL DISTRIBUTION</h3>
                            <p className="text-[10px] md:text-xs text-soc-muted font-mono">Event type breakdown</p>
                        </div>
                    </div>
                    <div className="h-48 md:h-64">
                        <ResponsiveContainer width="100%" height="100%">
                            <BarChart data={[
                                { name: 'HTTP', val: metrics.http },
                                { name: 'Syslog', val: metrics.syslog }
                            ]}>
                                <CartesianGrid strokeDasharray="3 3" stroke="#1f1f2e" vertical={false} />
                                <XAxis
                                    dataKey="name"
                                    stroke="#52525b"
                                    style={{ fontSize: '10px', fontFamily: 'JetBrains Mono' }}
                                    tickLine={false}
                                />
                                <YAxis
                                    stroke="#52525b"
                                    style={{ fontSize: '10px', fontFamily: 'JetBrains Mono' }}
                                    tickLine={false}
                                />
                                <Tooltip content={<CustomTooltip />} />
                                <Bar dataKey="val" fill="#00ff9d" radius={[8, 8, 0, 0]} />
                            </BarChart>
                        </ResponsiveContainer>
                    </div>
                </div>

                {/* Device Type Distribution */}
                <div className="glass-panel p-4 md:p-6 rounded-xl">
                    <div className="flex items-center gap-3 mb-4 md:mb-6">
                        <Server className="text-soc-accent" size={20} />
                        <div>
                            <h3 className="text-base md:text-lg font-display font-bold text-white tracking-wide">DEVICE DISTRIBUTION</h3>
                            <p className="text-[10px] md:text-xs text-soc-muted font-mono">Asset type breakdown</p>
                        </div>
                    </div>
                    <div className="h-48 md:h-64 flex items-center justify-center">
                        <ResponsiveContainer width="100%" height="100%">
                            <PieChart>
                                <Pie
                                    data={deviceData}
                                    cx="50%"
                                    cy="50%"
                                    innerRadius={40}
                                    outerRadius={80}
                                    paddingAngle={5}
                                    dataKey="value"
                                >
                                    {deviceData.map((entry, index) => (
                                        <Cell key={`cell-${index}`} fill={entry.color} />
                                    ))}
                                </Pie>
                                <Tooltip content={<CustomTooltip />} />
                                <Legend
                                    wrapperStyle={{ fontSize: '11px', fontFamily: 'JetBrains Mono' }}
                                    iconType="circle"
                                />
                            </PieChart>
                        </ResponsiveContainer>
                    </div>
                </div>

                {/* System Health */}
                <div className="glass-panel p-4 md:p-6 rounded-xl lg:col-span-2">
                    <div className="flex items-center gap-3 mb-4 md:mb-6">
                        <Shield className="text-soc-accent" size={20} />
                        <div>
                            <h3 className="text-base md:text-lg font-display font-bold text-white tracking-wide">SYSTEM HEALTH</h3>
                            <p className="text-[10px] md:text-xs text-soc-muted font-mono">Infrastructure status • Live updates</p>
                        </div>
                    </div>
                    <div className="grid grid-cols-2 md:grid-cols-4 gap-3 md:gap-4">
                        <div className="flex items-center justify-between p-3 md:p-4 bg-black/40 rounded-lg border border-white/5">
                            <div className="flex items-center gap-2">
                                <Cpu size={16} className="text-soc-accent" />
                                <span className="text-xs md:text-sm font-mono text-soc-muted">Health</span>
                            </div>
                            <span className={`text-base md:text-lg font-display font-bold ${healthPercentage > 80 ? 'text-soc-success' : healthPercentage > 50 ? 'text-soc-warning' : 'text-soc-danger'}`}>
                                {healthPercentage}%
                            </span>
                        </div>
                        <div className="flex items-center justify-between p-3 md:p-4 bg-black/40 rounded-lg border border-white/5">
                            <div className="flex items-center gap-2">
                                <Server size={16} className="text-soc-success" />
                                <span className="text-xs md:text-sm font-mono text-soc-muted">Hosts</span>
                            </div>
                            <span className="text-base md:text-lg font-display font-bold text-white">
                                {Object.values(metrics.devices).reduce((a, b) => a + b, 0)}
                            </span>
                        </div>
                        <div className="flex items-center justify-between p-3 md:p-4 bg-black/40 rounded-lg border border-white/5">
                            <div className="flex items-center gap-2">
                                <HardDrive size={16} className="text-soc-warning" />
                                <span className="text-xs md:text-sm font-mono text-soc-muted">Events</span>
                            </div>
                            <span className="text-base md:text-lg font-display font-bold text-white">{totalEvents}</span>
                        </div>
                        <div className="flex items-center justify-between p-3 md:p-4 bg-black/40 rounded-lg border border-white/5">
                            <div className="flex items-center gap-2">
                                <Activity size={16} className="text-soc-accent" />
                                <span className="text-xs md:text-sm font-mono text-soc-muted">Uptime</span>
                            </div>
                            <span className="text-base md:text-lg font-display font-bold text-soc-accent">99.8%</span>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
};
