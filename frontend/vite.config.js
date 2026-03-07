
//import { defineConfig } from "vite"
//import react from "@vitejs/plugin-react"
// export default defineConfig({
//   plugins: [react()],
//   server: {
//     port: 5173,
//     proxy: {
//       "/smart-scheduling": {
//         target: "http://localhost:8080",
//         changeOrigin: true
//       }
//     }
//   }
// })

import { defineConfig } from "vite"
import react from "@vitejs/plugin-react"

export default defineConfig({
  base: "/smart-scheduling/ui/",
  plugins: [react()],
})