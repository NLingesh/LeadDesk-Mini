/** @type {import('tailwindcss').Config} */
export default { content: ['./index.html', './src/**/*.{ts,tsx}'], darkMode: 'class', theme: { extend: { fontFamily: { sans: ['Inter', 'ui-sans-serif', 'system-ui'] }, boxShadow: { glow: '0 0 50px rgba(99, 102, 241, .25)' } } }, plugins: [] }
