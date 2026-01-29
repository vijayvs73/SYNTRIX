/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        soc: {
          bg: '#09090b',     // Zinc 950 - Deep Void
          panel: '#18181b',  // Zinc 900 - Surface
          surface: '#27272a',// Zinc 800 - Elevated
          border: '#3f3f46', // Zinc 700 - Borders

          accent: '#06b6d4',      // Cyan 500 - Primary Brand
          accentHover: '#22d3ee', // Cyan 400 - Hover
          accentGlow: 'rgba(34, 211, 238, 0.15)',

          success: '#10b981', // Emerald 500
          danger: '#ef4444',  // Red 500
          warning: '#f59e0b', // Amber 500

          text: '#f4f4f5',      // Zinc 100 - Primary Text
          muted: '#a1a1aa',     // Zinc 400 - Secondary Text
          faint: '#52525b',     // Zinc 600 - Disabled/Subtle
        }
      },

      fontFamily: {
        mono: ['"JetBrains Mono"', '"Fira Code"', 'monospace'], // Techier font preference if available
        display: ['"Rajdhani"', '"Inter"', 'sans-serif'] // Sci-fi display font
      },
      boxShadow: {
        'glow': '0 0 10px rgba(0, 242, 255, 0.3), 0 0 20px rgba(0, 242, 255, 0.1)',
        'glow-danger': '0 0 10px rgba(255, 42, 109, 0.3), 0 0 20px rgba(255, 42, 109, 0.1)',
      },
      animation: {
        'pulse-fast': 'pulse 1s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'scanline': 'scanline 8s linear infinite',
      },
      keyframes: {
        scanline: {
          '0%': { transform: 'translateY(-100%)' },
          '100%': { transform: 'translateY(100%)' }
        }
      }
    },
  },
  plugins: [],
}
