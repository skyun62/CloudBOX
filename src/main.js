// 引入boostrap
// main.js
import { createApp } from 'vue'
import App from './App.vue'
import router from './router'

// // Tailwind
// import './index.css'

// Bootstrap CSS
import 'bootstrap/dist/css/bootstrap.min.css'

// Bootstrap Icons
import 'bootstrap-icons/font/bootstrap-icons.css'

// Bootstrap JS（包含 Popper）
import 'bootstrap/dist/js/bootstrap.bundle.min.js'

//引入fontawesome
import '@fortawesome/fontawesome-free/css/all.css'

// 宙黑體 Zev Hei TC（N 版）：依 unicode-range 分包，瀏覽器只下載頁面用到的字
// 想換成保留底腳的 F 版：改成 zevheitc_f.css，並把各處 'ZevHeiTC-N Web' 改成 'ZevHeiTC-F Web'
import '@chiron-fonts/zev-hei-tc-webfont-truetype/css/zevheitc_n.css'

// CloudBOX 共用頁面樣式（購物車 / About / 文章）
import './assets/css/cloudbox-pages.css'

// 雲朵括號：樣式（SVG 由 tools/gen_cloud_paren.py 產生）與兩個全站元件
import './assets/css/cloud-paren.css'
import CloudParen from './components/CloudParen.vue'
import CloudText from './components/CloudText.vue'

const app = createApp(App)

app.component('CloudParen', CloudParen)
app.component('CloudText', CloudText)

app.use(router)

app.mount('#app')
