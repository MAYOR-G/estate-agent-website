/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        gold: {
          DEFAULT: '#C9A45C',
          hover: '#b59353',
        },
        charcoal: {
          navy: '#1E2A3A',
          DEFAULT: '#1E1E1E',
        },
        ivory: '#FAF8F5',
        success: '#10B981',
      },
      fontFamily: {
        serif: ['"Cormorant Garamond"', 'serif'],
        sans: ['"Inter"', 'sans-serif'],
      },
      letterSpacing: {
        widest: '0.1em',
        cta: '0.06em',
      }
    },
  },
  plugins: [],
}
