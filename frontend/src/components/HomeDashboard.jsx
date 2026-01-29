import React from 'react';
import { Activity, Shield, Database, Zap, TrendingUp, Server, AlertTriangle, CheckCircle, Clock, Cpu } from 'lucide-react';

export const HomeDashboard = ({ logs, config, isGenerating, eps }) => {
    const totalLogs = logs.length;
    const enabledAttacks = config.anomalies.filter(a => a.enabled).length;

    const errorLogs = logs.filter(log => {
        const msg = log.message.toLowerCase();
        return msg.includes('error') || msg.includes('404') || msg.includes('500') || msg.includes('critical') || msg.includes('fail');
    }).length;

    const warningLogs = logs.filter(log => {
        const msg = log.message.toLowerCase();
        return msg.includes('warn') || msg.includes('alert');
    }).length;

    const successLogs = totalLogs - errorLogs - warningLogs;
    const healthScore = totalLogs > 0 ? Math.round((successLogs / totalLogs) * 100) : 100;
    const recentActivity = logs.slice(-5).reverse();

    return (
        <div className="h-full overflow-y-auto p-4 md:p-6 space-y-6">
            {/* Header */}
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
                <div>
                    <h1 className="text-3xl md:text-4xl font-display font-bold text-white tracking-wider mb-2">
                        SYNTRIX ENGINE
                    </h1>
                    <p className="text-sm text-soc-muted font-mono">Synthetic Security Operations Center Log Generator</p>
                </div>
                <div className={`flex items-center gap-3 px-5 py-3 glass-panel rounded-lg border-l-4 ${isGenerating ? 'border-l-soc-success' : 'border-l-soc-danger'}`}>
                    <div className={`w-3 h-3 rounded-full ${isGenerating ? 'bg-soc-success animate-pulse' : 'bg-soc-danger'}`} />
                    <div>
                        <div className="text-xs text-soc-muted font-mono uppercase">System Status</div>
                        <div className={`text-sm font-display font-bold ${isGenerating ? 'text-soc-success' : 'text-soc-muted'}`}>
                            {isGenerating ? 'ACTIVE' : 'STANDBY'}
                        </div>
                    </div>
                </div>
            </div>

            {/* Key Metrics Grid */}
            <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
                <div className="glass-panel p-5 rounded-xl border-l-4 border-l-soc-accent hover:scale-105 transition-transform">
                    <div className="flex items-center justify-between mb-3">
                        <Activity className="text-soc-accent" size={24} />
                        <span className="text-xs font-mono text-soc-muted uppercase">Events/Sec</span>
                    </div>
                    <div className="text-3xl font-display font-bold text-white mb-1">{eps}</div>
                    <div className="text-xs text-soc-accent font-mono">Current Throughput</div>
                </div>

                <div className="glass-panel p-5 rounded-xl border-l-4 border-l-soc-success hover:scale-105 transition-transform">
                    <div className="flex items-center justify-between mb-3">
                        <Database className="text-soc-success" size={24} />
                        <span className="text-xs font-mono text-soc-muted uppercase">Total Logs</span>
                    </div>
                    <div className="text-3xl font-display font-bold text-white mb-1">{totalLogs}</div>
                    <div className="text-xs text-soc-success font-mono">Events Generated</div>
                </div>

                <div className="glass-panel p-5 rounded-xl border-l-4 border-l-soc-warning hover:scale-105 transition-transform">
                    <div className="flex items-center justify-between mb-3">
                        <Zap className="text-soc-warning" size={24} />
                        <span className="text-xs font-mono text-soc-muted uppercase">Active Threats</span>
                    </div>
                    <div className="text-3xl font-display font-bold text-white mb-1">{enabledAttacks}</div>
                    <div className="text-xs text-soc-warning font-mono">Attack Vectors</div>
                </div>

                <div className="glass-panel p-5 rounded-xl border-l-4 border-l-soc-danger hover:scale-105 transition-transform">
                    <div className="flex items-center justify-between mb-3">
                        <Shield className="text-soc-danger" size={24} />
                        <span className="text-xs font-mono text-soc-muted uppercase">Health Score</span>
                    </div>
                    <div className={`text-3xl font-display font-bold mb-1 ${healthScore > 80 ? 'text-soc-success' : healthScore > 50 ? 'text-soc-warning' : 'text-soc-danger'}`}>
                        {healthScore}%
                    </div>
                    <div className="text-xs text-soc-danger font-mono">System Health</div>
                </div>
            </div>

            {/* Main Content Grid */}
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                {/* Severity Breakdown */}
                <div className="glass-panel p-6 rounded-xl lg:col-span-2">
                    <div className="flex items-center gap-3 mb-6">
                        <TrendingUp className="text-soc-accent" size={20} />
                        <div>
                            <h3 className="text-lg font-display font-bold text-white tracking-wide">SEVERITY BREAKDOWN</h3>
                            <p className="text-xs text-soc-muted font-mono">Event classification distribution</p>
                        </div>
                    </div>

                    <div className="space-y-4">
                        <div>
                            <div className="flex items-center justify-between mb-2">
                                <div className="flex items-center gap-2">
                                    <AlertTriangle size={16} className="text-soc-danger" />
                                    <span className="text-sm font-mono text-white">Critical / Errors</span>
                                </div>
                                <span className="text-sm font-mono text-soc-danger font-bold">{errorLogs} events</span>
                            </div>
                            <div className="h-3 bg-black/40 rounded-full overflow-hidden">
                                <div
                                    className="h-full bg-gradient-to-r from-soc-danger to-red-600 rounded-full transition-all duration-500"
                                    style={{ width: `${totalLogs > 0 ? (errorLogs / totalLogs) * 100 : 0}%` }}
                                />
                            </div>
                        </div>

                        <div>
                            <div className="flex items-center justify-between mb-2">
                                <div className="flex items-center gap-2">
                                    <Shield size={16} className="text-soc-warning" />
                                    <span className="text-sm font-mono text-white">Warnings / Alerts</span>
                                </div>
                                <span className="text-sm font-mono text-soc-warning font-bold">{warningLogs} events</span>
                            </div>
                            <div className="h-3 bg-black/40 rounded-full overflow-hidden">
                                <div
                                    className="h-full bg-gradient-to-r from-soc-warning to-orange-500 rounded-full transition-all duration-500"
                                    style={{ width: `${totalLogs > 0 ? (warningLogs / totalLogs) * 100 : 0}%` }}
                                />
                            </div>
                        </div>

                        <div>
                            <div className="flex items-center justify-between mb-2">
                                <div className="flex items-center gap-2">
                                    <CheckCircle size={16} className="text-soc-success" />
                                    <span className="text-sm font-mono text-white">Normal / Success</span>
                                </div>
                                <span className="text-sm font-mono text-soc-success font-bold">{successLogs} events</span>
                            </div>
                            <div className="h-3 bg-black/40 rounded-full overflow-hidden">
                                <div
                                    className="h-full bg-gradient-to-r from-soc-success to-green-600 rounded-full transition-all duration-500"
                                    style={{ width: `${totalLogs > 0 ? (successLogs / totalLogs) * 100 : 0}%` }}
                                />
                            </div>
                        </div>
                    </div>
                </div>

                {/* Quick Stats */}
                <div className="glass-panel p-6 rounded-xl">
                    <div className="flex items-center gap-3 mb-6">
                        <Server className="text-soc-accent" size={20} />
                        <div>
                            <h3 className="text-lg font-display font-bold text-white tracking-wide">QUICK STATS</h3>
                            <p className="text-xs text-soc-muted font-mono">System overview</p>
                        </div>
                    </div>

                    <div className="space-y-4">
                        <div className="flex items-center justify-between p-3 bg-black/40 rounded-lg border border-white/5">
                            <div className="flex items-center gap-2">
                                <Clock size={14} className="text-soc-accent" />
                                <span className="text-xs font-mono text-soc-muted">Duration</span>
                            </div>
                            <span className="text-sm font-display font-bold text-white">{config.duration}s</span>
                        </div>

                        <div className="flex items-center justify-between p-3 bg-black/40 rounded-lg border border-white/5">
                            <div className="flex items-center gap-2">
                                <Cpu size={14} className="text-soc-success" />
                                <span className="text-xs font-mono text-soc-muted">Hosts</span>
                            </div>
                            <span className="text-sm font-display font-bold text-white">15</span>
                        </div>

                        <div className="flex items-center justify-between p-3 bg-black/40 rounded-lg border border-white/5">
                            <div className="flex items-center gap-2">
                                <Shield size={14} className="text-soc-warning" />
                                <span className="text-xs font-mono text-soc-muted">Vectors</span>
                            </div>
                            <span className="text-sm font-display font-bold text-white">{config.anomalies.length}</span>
                        </div>

                        <div className="flex items-center justify-between p-3 bg-black/40 rounded-lg border border-white/5">
                            <div className="flex items-center gap-2">
                                <Activity size={14} className="text-soc-accent" />
                                <span className="text-xs font-mono text-soc-muted">Uptime</span>
                            </div>
                            <span className="text-sm font-display font-bold text-soc-accent">99.8%</span>
                        </div>
                    </div>
                </div>
            </div>

            {/* Recent Activity */}
            <div className="glass-panel p-6 rounded-xl">
                <div className="flex items-center gap-3 mb-6">
                    <Activity className="text-soc-accent" size={20} />
                    <div>
                        <h3 className="text-lg font-display font-bold text-white tracking-wide">RECENT ACTIVITY</h3>
                        <p className="text-xs text-soc-muted font-mono">Latest 5 events from stream</p>
                    </div>
                </div>

                {recentActivity.length === 0 ? (
                    <div className="text-center py-8 text-soc-muted">
                        <Activity size={32} className="mx-auto mb-3 opacity-30" />
                        <p className="text-sm font-mono">No activity yet. Start a simulation to see events.</p>
                    </div>
                ) : (
                    <div className="space-y-2">
                        {recentActivity.map((log, i) => {
                            const msg = log.message.toLowerCase();
                            const isError = msg.includes('error') || msg.includes('404') || msg.includes('500') || msg.includes('critical');
                            const isWarning = msg.includes('warn') || msg.includes('alert');

                            return (
                                <div key={i} className="flex items-start gap-3 p-3 bg-black/40 rounded-lg border border-white/5 hover:border-white/10 transition-colors">
                                    <div className={`w-2 h-2 rounded-full mt-2 ${isError ? 'bg-soc-danger' : isWarning ? 'bg-soc-warning' : 'bg-soc-success'}`} />
                                    <div className="flex-1 min-w-0">
                                        <div className="flex items-center gap-2 mb-1">
                                            <span className="text-xs font-mono text-soc-accent">{log.host}</span>
                                            <span className="text-xs font-mono text-soc-muted">
                                                {new Date(log.timestamp).toLocaleTimeString()}
                                            </span>
                                        </div>
                                        <p className="text-xs font-mono text-white/80 truncate">{log.message}</p>
                                    </div>
                                </div>
                            );
                        })}
                    </div>
                )}
            </div>

            {/* Info Footer */}
            <div className="glass-panel p-4 rounded-xl border-l-4 border-l-soc-accent">
                <div className="flex flex-col md:flex-row md:items-center justify-between gap-3">
                    <div className="flex items-center gap-3">
                        <img src="/syntrix-logo.svg" alt="SYNTRIX" className="w-8 h-8 object-contain bg-soc-bg rounded p-1 border border-soc-border" />
                        <div>
                            <p className="text-sm font-display font-bold text-white">SYNTRIX v1.0</p>
                            <p className="text-xs text-soc-muted font-mono">Synthetic log generation for security testing</p>
                        </div>
                    </div>
                    <div className="text-xs font-mono text-soc-muted">
                        Build 2026.01.06 | 100+ Attack Vectors
                    </div>
                </div>
            </div>
        </div>
    );
};
