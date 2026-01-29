import React, { useState } from 'react';
import { Server, Monitor, Smartphone, Wifi, Plus, Minus } from 'lucide-react';

const DEVICE_TYPES = [
    {
        type: 'SERVER',
        label: 'Servers',
        icon: Server,
        color: 'text-cyan-400',
        bgColor: 'bg-cyan-400/10',
        borderColor: 'border-cyan-400/30',
        description: 'Linux/Windows servers, databases',
        defaultCount: 5,
        threats: ['Brute force', 'Privilege e..', 'Exploits']
    },
    {
        type: 'WORKSTATION',
        label: 'Workstations',
        icon: Monitor,
        color: 'text-green-400',
        bgColor: 'bg-green-400/10',
        borderColor: 'border-green-400/30',
        description: 'Employee desktops, laptops',
        defaultCount: 15,
        threats: ['Phishing', 'Malware', 'Insider']
    },
    {
        type: 'IOT_DEVICE',
        label: 'IoT Devices',
        icon: Wifi,
        color: 'text-purple-400',
        bgColor: 'bg-purple-400/10',
        borderColor: 'border-purple-400/30',
        description: 'Cameras, sensors, smart devices',
        defaultCount: 25,
        threats: ['Default creds', 'Firmware', 'Botnets']
    },
    {
        type: 'MOBILE',
        label: 'Mobile Devices',
        icon: Smartphone,
        color: 'text-orange-400',
        bgColor: 'bg-orange-400/10',
        borderColor: 'border-orange-400/30',
        description: 'Smartphones, tablets',
        defaultCount: 10,
        threats: ['App vulns', 'BYOD', 'Data leak']
    }
];

export const DeviceConfig = ({ config, setConfig }) => {
    const updateDeviceCount = (deviceType, delta) => {
        const newDevices = config.devices.map(d => {
            if (d.type === deviceType) {
                const newCount = Math.max(0, Math.min(50, d.count + delta));
                return { ...d, count: newCount };
            }
            return d;
        });
        setConfig({ ...config, devices: newDevices });
    };

    const toggleDevice = (deviceType) => {
        const newDevices = config.devices.map(d => {
            if (d.type === deviceType) {
                return { ...d, enabled: !d.enabled };
            }
            return d;
        });
        setConfig({ ...config, devices: newDevices });
    };

    const getDeviceConfig = (type) => {
        return config.devices.find(d => d.type === type) || { type, count: 0, enabled: false };
    };

    const totalDevices = config.devices
        .filter(d => d.enabled)
        .reduce((sum, d) => sum + d.count, 0);

    return (
        <div className="glass-panel rounded-xl p-4 h-full flex flex-col">
            <div className="mb-4 shrink-0 flex items-center justify-between">
                <h3 className="text-sm font-display font-bold text-white tracking-wide">NETWORK TOPOLOGY</h3>
                <span className="px-2 py-0.5 bg-white/5 rounded text-[10px] text-soc-muted font-mono border border-white/5">
                    Total Nodes: <span className="text-white font-bold">{totalDevices}</span>
                </span>
            </div>

            <div className="flex-1 overflow-y-auto space-y-3 pr-2 scrollbar-hide">
                {DEVICE_TYPES.map((deviceType) => {
                    const deviceConfig = getDeviceConfig(deviceType.type);
                    const Icon = deviceType.icon;

                    return (
                        <div
                            key={deviceType.type}
                            className={`border rounded-lg p-3 transition-all ${deviceConfig.enabled
                                ? `${deviceType.borderColor} ${deviceType.bgColor}`
                                : 'border-white/5 bg-black/20'
                                }`}
                        >
                            <div className="flex items-center gap-3 mb-3">
                                {/* Icon */}
                                <div className={`p-2 rounded-lg ${deviceConfig.enabled ? deviceType.bgColor : 'bg-white/5'}`}>
                                    <Icon className={deviceConfig.enabled ? deviceType.color : 'text-soc-muted'} size={18} />
                                </div>

                                {/* Info */}
                                <div className="flex-1 min-w-0">
                                    <div className="flex items-center justify-between">
                                        <h4 className={`text-sm font-display font-bold ${deviceConfig.enabled ? 'text-white' : 'text-soc-muted'}`}>
                                            {deviceType.label}
                                        </h4>
                                        <button
                                            onClick={() => toggleDevice(deviceType.type)}
                                            className={`relative w-9 h-5 rounded-full transition-all ${deviceConfig.enabled ? deviceType.color.replace('text-', 'bg-') : 'bg-white/10'
                                                }`}
                                        >
                                            <div
                                                className={`absolute top-1 w-3 h-3 bg-white rounded-full transition-all shadow-sm ${deviceConfig.enabled ? 'left-[20px]' : 'left-1'
                                                    }`}
                                            />
                                        </button>
                                    </div>
                                    <p className="text-[10px] text-soc-muted mt-0.5">{deviceType.description}</p>
                                </div>
                            </div>

                            <div className="space-y-3">
                                {/* Controls */}
                                {deviceConfig.enabled && (
                                    <div className="flex items-center gap-3 bg-black/20 p-2 rounded-lg border border-white/5">
                                        <button
                                            onClick={() => updateDeviceCount(deviceType.type, -1)}
                                            disabled={deviceConfig.count <= 0}
                                            className="p-1.5 bg-black/40 hover:bg-black/60 border border-white/10 rounded disabled:opacity-30 disabled:cursor-not-allowed transition-all"
                                        >
                                            <Minus size={12} className="text-white" />
                                        </button>

                                        <div className="flex-1 flex flex-col gap-1">
                                            <input
                                                type="range"
                                                min="0"
                                                max="50"
                                                value={deviceConfig.count}
                                                onChange={(e) => {
                                                    const newDevices = config.devices.map(d =>
                                                        d.type === deviceType.type ? { ...d, count: parseInt(e.target.value) } : d
                                                    );
                                                    setConfig({ ...config, devices: newDevices });
                                                }}
                                                className="w-full h-1.5 bg-black/40 rounded-lg appearance-none cursor-pointer"
                                                style={{
                                                    background: `linear-gradient(to right, ${deviceType.color.replace('text-', '#')} 0%, ${deviceType.color.replace('text-', '#')} ${(deviceConfig.count / 50) * 100}%, rgba(0,0,0,0.4) ${(deviceConfig.count / 50) * 100}%, rgba(0,0,0,0.4) 100%)`
                                                }}
                                            />
                                        </div>

                                        <button
                                            onClick={() => updateDeviceCount(deviceType.type, 1)}
                                            disabled={deviceConfig.count >= 50}
                                            className="p-1.5 bg-black/40 hover:bg-black/60 border border-white/10 rounded disabled:opacity-30 disabled:cursor-not-allowed transition-all"
                                        >
                                            <Plus size={12} className="text-white" />
                                        </button>

                                        <span className="text-xs font-mono text-white w-6 text-right font-bold">
                                            {deviceConfig.count}
                                        </span>
                                    </div>
                                )}

                                <div className="flex flex-wrap gap-1.5">
                                    {deviceType.threats.map((threat, i) => (
                                        <span key={i} className="px-2 py-0.5 bg-black/30 text-soc-muted text-[10px] font-mono rounded border border-white/5">
                                            {threat}
                                        </span>
                                    ))}
                                </div>
                            </div>
                        </div>
                    );
                })}
            </div>
        </div>
    );
};
