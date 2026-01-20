import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
    plugins: [react()],
    server: {
        proxy: {
            '/api': {
                target: 'http://127.0.0.1:5000',
                changeOrigin: true,
                secure: false
            },
            '/node-api': {
                target: 'http://127.0.0.1:3000/api',
                changeOrigin: true,
                rewrite: (path) => path.replace(/^\/node-api/, ''),
                secure: false
            }
        }
    }
})
