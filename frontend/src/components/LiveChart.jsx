import React from 'react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { Activity, Zap } from 'lucide-react';

const LiveChart = ({ data }) => {
    return (
        <div className="card p-5 h-[350px] flex flex-col relative overflow-hidden bg-soc-panel border-soc-border">
            <div className="absolute top-0 right-0 p-4 opacity-5 pointer-events-none">
                <Activity size={120} />
            </div>

            <div className="flex items-center justify-between mb-6 z-10">
                <div className="flex items-center gap-3">
                    <div className="p-1.5 rounded bg-soc-accent/10 border border-soc-accent/20">
                        <Activity size={16} className="text-soc-accent" />
                    </div>
                    <div>
                        <h3 className="text-sm font-bold text-white tracking-widest uppercase">Traffic Amplitude</h3>
                        <p className="text-[10px] text-soc-muted font-mono tracking-wider">REAL-TIME EPS ANALYZER</p>
                    </div>
                </div>
                <div className="flex items-center gap-4 text-[10px] font-mono font-bold uppercase tracking-wider">
                    <div className="flex items-center gap-2">
                        <span className="w-1.5 h-1.5 rounded-full bg-soc-success shadow-[0_0_8px_rgba(16,185,129,0.5)]"></span>
                        <span className="text-soc-muted">Normal</span>
                    </div>
                    <div className="flex items-center gap-2">
                        <span className="w-1.5 h-1.5 rounded-full bg-soc-danger shadow-[0_0_8px_rgba(239,68,68,0.5)]"></span>
                        <span className="text-soc-muted">Anomaly</span>
                    </div>
                </div>
            </div>

            <div className="flex-1 w-full min-h-0 z-10">
                <ResponsiveContainer width="100%" height="100%">
                    <AreaChart data={data}>
                        <defs>
                            <linearGradient id="colorNormal" x1="0" y1="0" x2="0" y2="1">
                                <stop offset="5%" stopColor="#10b981" stopOpacity={0.3} />
                                <stop offset="95%" stopColor="#10b981" stopOpacity={0} />
                            </linearGradient>
                            <linearGradient id="colorAttack" x1="0" y1="0" x2="0" y2="1">
                                <stop offset="5%" stopColor="#ef4444" stopOpacity={0.3} />
                                <stop offset="95%" stopColor="#ef4444" stopOpacity={0} />
                            </linearGradient>
                        </defs>
                        <CartesianGrid strokeDasharray="3 3" stroke="#27272a" vertical={false} />
                        <XAxis dataKey="time" stroke="#71717a" tick={{ fill: '#71717a', fontSize: 10, fontFamily: 'JetBrains Mono' }} tickLine={false} axisLine={false} />
                        <YAxis stroke="#71717a" tick={{ fill: '#71717a', fontSize: 10, fontFamily: 'JetBrains Mono' }} tickLine={false} axisLine={false} />
                        <Tooltip
                            contentStyle={{
                                backgroundColor: '#18181b',
                                borderColor: '#3f3f46',
                                color: '#f4f4f5',
                                borderRadius: '4px',
                                fontFamily: 'JetBrains Mono',
                                fontSize: '11px',
                                boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.1)'
                            }}
                            itemStyle={{ padding: 0 }}
                        />
                        <Area
                            type="monotone"
                            dataKey="normal"
                            stroke="#10b981"
                            strokeWidth={2}
                            fillOpacity={1}
                            fill="url(#colorNormal)"
                            isAnimationActive={false}
                        />
                        <Area
                            type="monotone"
                            dataKey="anomalies"
                            stroke="#ef4444"
                            strokeWidth={2}
                            fillOpacity={1}
                            fill="url(#colorAttack)"
                            isAnimationActive={false}
                        />
                    </AreaChart>
                </ResponsiveContainer>
            </div>
        </div>
    );
};


export default LiveChart;
