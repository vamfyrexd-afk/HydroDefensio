/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        red: {
          zone: '#ef4444',
        },
        yellow: {
          zone: '#eab308',
        },
        green: {
          zone: '#22c55e',
        },
      },
    },
  },
  plugins: [],
}

