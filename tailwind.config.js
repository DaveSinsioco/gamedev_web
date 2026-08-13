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
        sans: ['Inter', '-apple-system', 'BlinkMacSystemFont', 'Segoe UI', 'Roboto', 'sans-serif'],
        notepad: ['"Pixelify Sans"', 'monospace'],
        mono: ['"Pixelify Sans"', 'monospace'],
        pixel: ['"Pixelify Sans"', 'monospace'],
        logo: ['Century Gothic', 'CenturyGothic', 'AppleGothic', 'sans-serif'],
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
