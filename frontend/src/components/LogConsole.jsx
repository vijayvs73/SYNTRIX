import React, { useEffect, useRef } from 'react';
import { Terminal } from 'lucide-react';

const LogConsole = ({ logs }) => {
    const bottomRef = useRef(null);

    useEffect(() => {
        bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
    }, [logs]);

    const getLogColor = (log) => {
        const msg = log.message.toLowerCase();
        if (msg.includes('error') || msg.includes('fail') || msg.includes('404') || msg.includes('500') || msg.includes('critical'))
            return 'text-soc-danger';
        if (msg.includes('warn') || msg.includes('alert'))
            return 'text-soc-warning';
        if (msg.includes('success') || msg.includes('200'))
            return 'text-soc-success';
        return 'text-soc-text/80';
    };

    return (
        <div className="h-full flex flex-col bg-black/90 rounded-xl overflow-hidden border border-white/10 scanline">
            {/* Terminal Header */}
            <div className="flex items-center justify-between px-4 py-2.5 bg-black/60 border-b border-white/10">
                <div className="flex items-center gap-2">
                    <Terminal size={14} className="text-soc-accent" />
                    <span className="text-xs font-mono text-soc-accent/80 font-bold tracking-widest">/var/log/stream</span>
                </div>
                <div className="flex gap-1.5">
                    <div className="w-2.5 h-2.5 rounded-full bg-red-500/30 border border-red-500/60" />
                    <div className="w-2.5 h-2.5 rounded-full bg-yellow-500/30 border border-yellow-500/60" />
                    <div className="w-2.5 h-2.5 rounded-full bg-green-500/30 border border-green-500/60" />
                </div>
            </div>

            {/* Console Content */}
            <div className="flex-1 overflow-y-auto p-4 font-mono text-[11px] space-y-1">
                {logs.length === 0 && (
                    <div className="flex flex-col items-center justify-center h-full text-soc-muted/50 space-y-3">
                        <div className="w-8 h-8 border-2 border-soc-accent/30 border-t-soc-accent rounded-full animate-spin" />
                        <span className="text-xs">Awaiting telemetry stream...</span>
                    </div>
                )}

                {logs.map((log, i) => (
                    <div key={i} className="flex gap-3 hover:bg-white/5 px-2 py-1 rounded transition-colors group">
                        <span className="text-soc-muted/60 shrink-0 w-20 text-[10px]">
                            {new Date(log.timestamp).toLocaleTimeString()}
                        </span>
                        <span className="text-soc-accent/70 shrink-0 w-24 font-bold text-[10px] truncate" title={log.host}>
                            {log.host}
                        </span>
                        <span className={`${getLogColor(log)} break-all flex-1 leading-relaxed`}>
                            {log.message}
                        </span>
                    </div>
                ))}
                <div ref={bottomRef} />
            </div>
        </div>
    );
};

export default LogConsole;
