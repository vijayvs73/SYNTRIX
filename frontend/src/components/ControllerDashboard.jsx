import React, { useState } from 'react';
import LogConsole from './LogConsole';
import AttackMatrix from './AttackMatrix';
import { DeviceConfig } from './DeviceConfig';
import { Play, StopCircle, Download, Activity, Database, Gauge, Network } from 'lucide-react';

export const ControllerDashboard = ({
    config, setConfig,
    startSimulation, stopSimulation, isGenerating,
    logs, handleExport, isExporting,
    eps
}) => {
    const [activeTab, setActiveTab] = useState('devices');

    return (
        <div className="h-full flex flex-col lg:flex-row gap-6 p-6 overflow-hidden">
            {/* Left Panel: Controls & Configuration */}
            <div className="w-full lg:w-96 xl:w-[450px] flex flex-col gap-6 shrink-0 overflow-hidden h-full">

                {/* Top Section: Simulation Controls */}
                <div className="card p-6 shrink-0">
                    <div className="flex items-center gap-3 mb-6">
                        <div className="p-2.5 bg-soc-accent/10 rounded border border-soc-accent/20">
                            <Activity className="text-soc-accent" size={20} />
                        </div>
                        <div>
                            <h2 className="text-sm font-bold text-white tracking-widest leading-tight">SIMULATION</h2>
                            <p className="text-[10px] text-soc-muted font-mono tracking-wider">CONTROLLER</p>
                        </div>
                    </div>

                    <div className="space-y-5">
                        {/* EPS Control */}
                        <div className="space-y-3">
                            <div className="flex items-center justify-between">
                                <label className="text-[10px] font-mono text-soc-muted uppercase tracking-wider flex items-center gap-2">
                                    <Gauge size={14} className="text-soc-accent" />
                                    Throughput
                                </label>
                                <span className="font-mono text-xs font-bold text-soc-accent bg-soc-accent/10 px-2 py-0.5 rounded border border-soc-accent/20">
                                    {config.events_per_second} EPS
                                </span>
                            </div>
                            <input
                                type="range"
                                min="10"
                                max="500"
                                step="10"
                                value={config.events_per_second}
                                onChange={(e) => setConfig({ ...config, events_per_second: parseInt(e.target.value) })}
                                disabled={isGenerating}
                                className="range-slider accent-soc-accent"
                            />
                        </div>

                        {/* Duration Input */}
                        <div className="space-y-3">
                            <label className="text-[10px] font-mono text-soc-muted uppercase tracking-wider mb-1 block">Duration (seconds)</label>
                            <input
                                type="number"
                                className="input-field py-2 px-3 w-full"
                                value={config.duration}
                                onChange={(e) => setConfig({ ...config, duration: parseInt(e.target.value) || 60 })}
                                min="10"
                                max="3600"
                                disabled={isGenerating}
                            />
                        </div>

                        {/* Buttons */}
                        <div className="grid grid-cols-2 gap-3 pt-2">
                            {!isGenerating ? (
                                <button
                                    onClick={startSimulation}
                                    className="col-span-2 btn-primary py-3 text-sm flex items-center justify-center gap-2"
                                >
                                    <Play size={18} fill="currentColor" />
                                    <span className="tracking-wider">INITIALIZE</span>
                                </button>
                            ) : (
                                <button
                                    onClick={stopSimulation}
                                    className="col-span-2 btn-danger py-3 text-sm flex items-center justify-center gap-2 animate-pulse"
                                >
                                    <StopCircle size={18} fill="currentColor" />
                                    <span className="tracking-wider">TERMINATE</span>
                                </button>
                            )}

                            <button
                                onClick={handleExport}
                                disabled={isExporting}
                                className="col-span-2 btn-secondary py-2 text-xs flex items-center justify-center gap-2"
                            >
                                <Download size={14} /> {isExporting ? 'PROCESSING...' : 'EXPORT DATASET'}
                            </button>
                        </div>
                    </div>
                </div>

                {/* Bottom Section: Config Panel */}
                <div className="flex-1 min-h-0 flex flex-col gap-3">
                    {/* Tab Selector */}
                    <div className="flex gap-1 shrink-0 bg-soc-surface p-1 rounded-lg border border-soc-border">
                        <button
                            onClick={() => setActiveTab('devices')}
                            className={`flex-1 py-2 rounded font-mono text-[10px] uppercase tracking-wider transition-all flex items-center justify-center gap-2 ${activeTab === 'devices'
                                ? 'bg-soc-panel text-soc-accent border border-soc-border shadow-sm font-bold'
                                : 'text-soc-muted hover:text-white'
                                }`}
                        >
                            <Network size={14} /> Topology
                        </button>
                        <button
                            onClick={() => setActiveTab('attacks')}
                            className={`flex-1 py-2 rounded font-mono text-[10px] uppercase tracking-wider transition-all flex items-center justify-center gap-2 ${activeTab === 'attacks'
                                ? 'bg-soc-panel text-soc-danger border border-soc-border shadow-sm font-bold'
                                : 'text-soc-muted hover:text-white'
                                }`}
                        >
                            <Activity size={14} /> Threats
                        </button>
                    </div>

                    {/* Content */}
                    <div className="flex-1 min-h-0 relative">
                        <div className="absolute inset-0">
                            {activeTab === 'devices' ? (
                                <DeviceConfig config={config} setConfig={setConfig} />
                            ) : (
                                <AttackMatrix config={config} setConfig={setConfig} />
                            )}
                        </div>
                    </div>
                </div>
            </div>

            {/* Right Panel: Live Console */}
            <div className="flex-1 min-w-0 flex flex-col gap-4 h-full overflow-hidden">
                {/* Status Bar */}
                <div className="card p-4 flex items-center justify-between shrink-0">
                    <div className="flex items-center gap-3">
                        <div className={`w-2 h-2 rounded-full ${isGenerating ? 'bg-soc-success animate-pulse' : 'bg-soc-faint'}`} />
                        <span className={`font-mono text-xs tracking-wider font-bold ${isGenerating ? 'text-white' : 'text-soc-muted'}`}>
                            {isGenerating ? 'LIVE STREAM :: ACTIVE' : 'SYSTEM STANDBY'}
                        </span>
                    </div>
                    <div className="flex items-center gap-4">
                        <div className="flex items-center gap-2 text-soc-accent bg-soc-accent/5 px-2.5 py-1 rounded border border-soc-accent/10">
                            <Gauge size={14} />
                            <span className="font-mono text-xs font-bold">{eps} EPS</span>
                        </div>
                        <div className="flex items-center gap-2 text-soc-muted bg-soc-bg px-2.5 py-1 rounded border border-soc-border">
                            <Database size={14} />
                            <span className="font-mono text-xs">{logs.length} EVENTS</span>
                        </div>
                    </div>
                </div>

                {/* Log Console */}
                <div className="flex-1 min-h-0 relative rounded-lg border border-soc-border bg-[#050505] shadow-inner overflow-hidden">
                    {/* Glossy overlay attempt or grid line overlay can go here, but kept simple for now */}
                    <div className="absolute inset-0">
                        <LogConsole logs={logs} />
                    </div>
                </div>
            </div>
        </div>
    );
};

