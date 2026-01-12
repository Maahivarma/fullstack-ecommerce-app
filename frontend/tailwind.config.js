/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#f1f6ff',
          100: '#dce9ff',
          200: '#b2d0ff',
          300: '#83b1ff',
          400: '#4f8dff',
          500: '#1f6aff',
          600: '#0d52e6',
          700: '#0a41b4',
          800: '#0a3692',
          900: '#0c2f78',
        },
        amber: {
          50: '#fff8e6',
          100: '#ffecbf',
          200: '#ffd98a',
          300: '#ffc44d',
          400: '#ffb31f',
          500: '#ff9900',
          600: '#e68000',
          700: '#b35f00',
          800: '#8c4c00',
          900: '#663700',
        },
        flamingo: {
          50: '#fff1f3',
          100: '#ffe0e6',
          200: '#ffb8c3',
          300: '#ff8fa0',
          400: '#ff5772',
          500: '#ff2d4f',
          600: '#e61942',
          700: '#b31233',
          800: '#8c0f2b',
          900: '#660a21',
        },
        violet: {
          50: '#f7f4ff',
          100: '#ebe4ff',
          200: '#d6c8ff',
          300: '#b69aff',
          400: '#9270ff',
          500: '#6c42ff',
          600: '#5527e6',
          700: '#4220b4',
          800: '#351a8c',
          900: '#281469',
        },
        forest: {
          50: '#edfff7',
          100: '#d5ffe9',
          200: '#a9ffd3',
          300: '#70ffb9',
          400: '#34f59a',
          500: '#0fd67a',
          600: '#09b064',
          700: '#0b8c52',
          800: '#0c6b40',
          900: '#0b5635',
        },
      },
      fontFamily: {
        sans: ['Inter', 'Poppins', 'system-ui', 'sans-serif'],
      },
      fontSize: {
        'fluid-lg': 'clamp(1.1rem, 1vw + 0.6rem, 1.6rem)',
        'fluid-xl': 'clamp(1.35rem, 1.2vw + 0.8rem, 1.9rem)',
        'fluid-2xl': 'clamp(1.6rem, 1.6vw + 0.9rem, 2.3rem)',
        'fluid-3xl': 'clamp(1.9rem, 2vw + 1rem, 2.8rem)',
      },
      boxShadow: {
        'soft': '0 2px 15px -3px rgba(0, 0, 0, 0.07), 0 10px 20px -2px rgba(0, 0, 0, 0.04)',
        'hover': '0 12px 30px -6px rgba(0, 0, 0, 0.12), 0 12px 12px -8px rgba(0, 0, 0, 0.06)',
        'card': '0 15px 45px -12px rgba(0, 40, 120, 0.25)',
      },
      animation: {
        'fade-in': 'fadeIn 0.5s ease-in-out',
        'slide-up': 'slideUp 0.3s ease-out',
        'pulse-soft': 'pulseSoft 2.2s ease-in-out infinite',
        'marquee': 'marquee 30s linear infinite',
        'shimmer': 'shimmer 1.6s ease-in-out infinite',
      },
      keyframes: {
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
        slideUp: {
          '0%': { transform: 'translateY(10px)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        },
        pulseSoft: {
          '0%, 100%': { opacity: '1' },
          '50%': { opacity: '0.6' },
        },
        marquee: {
          '0%': { transform: 'translateX(0)' },
          '100%': { transform: 'translateX(-50%)' },
        },
        shimmer: {
          '0%': { backgroundPosition: '-200% 0' },
          '100%': { backgroundPosition: '200% 0' },
        },
      },
      backgroundImage: {
        'gradient-hero':
          'linear-gradient(135deg, rgba(31,106,255,0.95), rgba(255,153,0,0.9))',
        'gradient-cta':
          'linear-gradient(120deg, rgba(255,45,79,0.95), rgba(108,66,255,0.9))',
        'gradient-forest':
          'linear-gradient(135deg, rgba(15,214,122,0.95), rgba(0,82,230,0.9))',
        'gradient-sunrise':
          'linear-gradient(135deg, #ffb200, #ff2d4f)',
        'gradient-night':
          'linear-gradient(160deg, #0d52e6, #6c42ff)',
      },
    },
  },
  plugins: [],
}
