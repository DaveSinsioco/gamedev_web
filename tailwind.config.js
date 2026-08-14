/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./templates/**/*.html",
    "./static/js/**/*.js",
    "./app.py",
    "./scripts/**/*.py"
  ],
  theme: {
    extend: {
      colors: {
        'bg-primary': '#090d16',
        'bg-secondary': '#0f172a',
        'bg-surface': '#1e293b',
        'bg-surface-hover': '#334155',
        'text-main': '#f8fafc',
        'text-muted': '#94a3b8',
        'text-dim': '#64748b',
        'accent-primary': '#06b6d4',
        'accent-primary-hover': '#0891b2',
        'accent-secondary': '#3b82f6',
      },
      fontFamily: {
        sans: ['"Press Start 2P"', '"VT323"', '"Courier New"', 'monospace'],
        notepad: ['"Press Start 2P"', '"VT323"', '"Courier New"', 'monospace'],
        mono: ['"Press Start 2P"', '"VT323"', '"Courier New"', 'monospace'],
        pixel: ['"Press Start 2P"', '"VT323"', '"Courier New"', 'monospace'],
        logo: ['"Press Start 2P"', '"VT323"', '"Courier New"', 'monospace'],
      },
      boxShadow: {
        'accent-glow': '0 4px 14px rgba(6, 182, 212, 0.3)',
        'accent-glow-hover': '0 6px 20px rgba(6, 182, 212, 0.45)',
        'nav-scrolled': '0 8px 24px rgba(0, 0, 0, 0.25)',
      }
    },
  },
  plugins: [],
}
