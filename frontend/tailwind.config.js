/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{vue,js,ts,jsx,tsx}'],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        brand: {
          50: '#eff5ff',
          100: '#dbe8fe',
          200: '#bfd6fe',
          300: '#93b8fd',
          400: '#6094fa',
          500: '#3b74f6',
          600: '#2457c9',
          700: '#1d46a5',
          800: '#1c3c85',
          900: '#1a356e',
          950: '#13224a',
        },
      },
      boxShadow: {
        glow: '0 0 28px -6px rgba(59, 116, 246, 0.55)',
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', '-apple-system', 'Segoe UI', 'sans-serif'],
        display: ['"Plus Jakarta Sans"', 'Inter', 'system-ui', 'sans-serif'],
      },
    },
  },
  plugins: [],
}
