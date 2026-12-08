<script setup>
import { RouterLink, useRoute } from 'vue-router'
import { ref, watch, onMounted, onBeforeUnmount } from 'vue'
import articles from '@/data/blogArticles.json'
import logo from '@/assets/img/logo.svg'

// 選單：工藝家介紹（連到各工藝家頁）、工藝家故事（連到各篇文章）
const craftsmenMenu = [
    { id: 1, name: 'Marten Herma Anderson' },
    { id: 2, name: 'いとう みわ (伊藤美和)' },
    { id: 3, name: '陳建志 (Chien Chih Chen)' },
]
const storiesMenu = articles.map(a => ({ id: a.id, title: a.title }))

// 點了下拉選單裡的項目後，自動關閉下拉選單
// 做法：找出還開著的下拉選單，觸發它的切換按鈕，讓 Bootstrap 用自己的流程關閉（狀態保持一致）
function closeMenus() {
    document.querySelectorAll('.cb-nav .dropdown-menu.show').forEach(menu => {
        menu.closest('.dropdown')?.querySelector('[data-bs-toggle="dropdown"]')?.click()
    })
}
function onMenuItemClick() {
    // 等這次點擊處理完再檢查，避免和 Bootstrap 自己的關閉動作重複
    setTimeout(closeMenus, 0)
}

// 換頁後：關閉下拉選單，手機版也一併收合整個選單
const route = useRoute()
watch(() => route.fullPath, () => {
    closeMenus()
    document.getElementById('navbarSupportedContent')?.classList.remove('show')
    document.querySelector('.cb-nav .navbar-toggler')?.setAttribute('aria-expanded', 'false')
})

// 往下捲動時收起導覽列，往上捲時再出現
const hidden = ref(false)
const scrolled = ref(false)
let lastY = 0

function onScroll() {
    const y = window.scrollY
    scrolled.value = y > 10
    hidden.value = y > 200 && y > lastY
    lastY = y
}

onMounted(() => window.addEventListener('scroll', onScroll, { passive: true }))
onBeforeUnmount(() => window.removeEventListener('scroll', onScroll))
</script>

<template>
    <nav class="navbar navbar-expand-lg cb-nav" :class="{ 'is-hidden': hidden, 'is-scrolled': scrolled }">
        <div class="container-fluid cb-nav__inner">
            <RouterLink class="cb-brand" :to="{ name: 'home' }">
                <img :src="logo" alt="Pandora in the Cloud logo" width="40" height="40">
                <span>Pandora in the Cloud</span>
            </RouterLink>

            <button class="navbar-toggler" type="button" data-bs-toggle="collapse"
                data-bs-target="#navbarSupportedContent" aria-controls="navbarSupportedContent" aria-expanded="false"
                aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarSupportedContent">
                <ul class="navbar-nav ms-auto mb-2 mb-lg-0 align-items-lg-center">
                    <li class="nav-item">
                        <RouterLink class="nav-link cb-paren" :to="{ name: 'home' }">
                            Home
                        </RouterLink>
                    </li>
                    <li class="nav-item">
                        <RouterLink class="nav-link cb-paren" :to="{ name: 'about' }">
                            About
                        </RouterLink>
                    </li>
                    <li class="nav-item dropdown">
                        <a class="nav-link cb-paren dropdown-toggle"
                            :class="{ 'is-current': route.path.startsWith('/craftsman') }" href="#" role="button"
                            data-bs-toggle="dropdown" aria-expanded="false">
                            工藝家介紹
                        </a>
                        <ul class="dropdown-menu cb-menu">
                            <li v-for="c in craftsmenMenu" :key="c.id">
                                <RouterLink class="dropdown-item" @click="onMenuItemClick" :to="`/craftsman/${c.id}`">
                                    <CloudText :text="c.name" />
                                </RouterLink>
                            </li>
                        </ul>
                    </li>
                    <li class="nav-item dropdown">
                        <a class="nav-link cb-paren dropdown-toggle"
                            :class="{ 'is-current': route.path.startsWith('/blog') }" href="#" role="button"
                            data-bs-toggle="dropdown" aria-expanded="false">
                            工藝家故事
                        </a>
                        <ul class="dropdown-menu cb-menu">
                            <li v-for="a in storiesMenu" :key="a.id">
                                <RouterLink class="dropdown-item" @click="onMenuItemClick" :to="`/blog/${a.id}`">
                                    <CloudText :text="a.title" />
                                </RouterLink>
                            </li>
                        </ul>
                    </li>
                    <li class="nav-item">
                        <RouterLink class="nav-link cb-icon" :to="{ name: 'cart-step1' }" aria-label="Cart">
                            <i class="bi bi-bag-check-fill"></i>
                        </RouterLink>
                    </li>
                    <li class="nav-item dropdown">
                        <a class="nav-link cb-icon dropdown-toggle" href="#" role="button" data-bs-toggle="dropdown"
                            aria-expanded="false" aria-label="Account">
                            <i class="bi bi-person-circle"></i>
                        </a>
                        <ul class="dropdown-menu dropdown-menu-end">
                            <li><a class="dropdown-item" href="#">Home</a></li>
                            <li><a class="dropdown-item" href="#">About</a></li>
                            <li>
                                <hr class="dropdown-divider">
                            </li>
                            <li><a class="dropdown-item" href="#">Login</a></li>
                        </ul>
                    </li>
                </ul>
            </div>
        </div>
    </nav>
</template>

<style scoped>
.cb-nav {
    position: sticky;
    top: 0;
    z-index: 90;
    background: rgba(255, 255, 255, 0);
    transition: transform .45s cubic-bezier(.2, .7, .1, 1), background .3s, border-color .3s;
    border-bottom: 1px solid transparent;
    padding: 10px 0;
}

.cb-nav.is-scrolled {
    background: rgba(255, 255, 255, .9);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border-bottom-color: rgba(20, 20, 20, .1);
}

.cb-nav.is-hidden {
    transform: translateY(-100%);
}

.cb-nav__inner {
    padding-left: clamp(18px, 3vw, 44px);
    padding-right: clamp(18px, 3vw, 44px);
}

.cb-brand {
    display: inline-flex;
    align-items: center;
    gap: 12px;
    text-decoration: none;
    color: #141414;
    font-size: 20px;
    letter-spacing: -0.01em;
}

.cb-brand img {
    display: block;
    transition: transform .6s cubic-bezier(.2, .9, .2, 1.2);
}

/* hover：雲朵標誌輕輕膨脹一下 */
.cb-brand:hover img {
    transform: scale(1.12);
}

/* 連結：hover 時兩側括號收合進來 */
.nav-link {
    color: #141414 !important;
    font-size: 16px;
    display: inline-flex;
    align-items: center;
    gap: 6px;
}

.cb-paren {
    position: relative;
    padding-left: 1rem !important;
    padding-right: 1rem !important;
}

/* hover 時出現的雲朵括號（共用 cloud-paren.css 的 SVG） */
.cb-paren::before,
.cb-paren::after {
    content: '';
    position: absolute;
    top: 50%;
    width: .316em;
    height: .957em;
    background-color: currentColor;
    -webkit-mask: var(--cp-img) center / 100% 100% no-repeat;
    mask: var(--cp-img) center / 100% 100% no-repeat;
    opacity: 0;
    transition: opacity .3s, transform .4s cubic-bezier(.2, .7, .1, 1);
}

.cb-paren::before {
    --cp-img: var(--cp-l);
    left: .1rem;
    transform: translate(-8px, -52%);
}

.cb-paren::after {
    --cp-img: var(--cp-r);
    right: .1rem;
    transform: translate(8px, -52%);
}

.cb-paren:hover::before,
.cb-paren:hover::after,
.cb-paren.is-current::before,
.cb-paren.is-current::after,
.cb-paren.router-link-exact-active::before,
.cb-paren.router-link-exact-active::after {
    opacity: 1;
    transform: translate(0, -52%);
}

.cb-icon i {
    font-size: 18px;
    color: #141414;
    transition: transform .3s;
}

.cb-icon:hover i {
    transform: translateY(-2px);
}

.nav-link:focus-visible {
    outline: 1px solid #141414;
    outline-offset: 2px;
    border-radius: 999px;
}

/* Strongly remove bootstrap/browser focus on toggler */
.navbar-toggler,
.navbar-toggler:focus,
.navbar-toggler:active,
.navbar-toggler:focus-visible,
.navbar-toggler:focus:active,
.navbar-toggler:focus-within {
    outline: none !important;
    box-shadow: none !important;
    border: 0 !important;
    background: transparent !important;
}

.navbar-toggler::-moz-focus-inner {
    border: 0
}

.navbar-toggler {
    margin-left: auto
}

/* custom hamburger icon (three lines) */
.navbar-toggler .navbar-toggler-icon {
    background: none !important;
    display: inline-block;
    position: relative;
    width: 24px;
    height: 1.5px
}

.navbar-toggler .navbar-toggler-icon,
.navbar-toggler .navbar-toggler-icon::before,
.navbar-toggler .navbar-toggler-icon::after {
    background: #141414;
    border-radius: 2px
}

.navbar-toggler .navbar-toggler-icon::before,
.navbar-toggler .navbar-toggler-icon::after {
    content: '';
    position: absolute;
    left: 0;
    width: 24px;
    height: 1.5px
}

.navbar-toggler .navbar-toggler-icon::before {
    top: -7px
}

.navbar-toggler .navbar-toggler-icon::after {
    top: 7px
}

.navbar-toggler .navbar-toggler-icon,
.navbar-toggler .navbar-toggler-icon::before,
.navbar-toggler .navbar-toggler-icon::after {
    transition: transform .22s ease, opacity .18s ease, top .18s ease
}

.navbar-toggler[aria-expanded="true"] .navbar-toggler-icon {
    background: transparent
}

.navbar-toggler[aria-expanded="true"] .navbar-toggler-icon::before {
    top: 0;
    transform: rotate(45deg)
}

.navbar-toggler[aria-expanded="true"] .navbar-toggler-icon::after {
    top: 0;
    transform: rotate(-45deg)
}

@media (min-width: 992px) {
    .navbar-nav .nav-item+.nav-item {
        margin-left: .35rem;
    }
}

/* 工藝家介紹 / 工藝家故事 下拉選單 */
.cb-menu {
    min-width: 240px;
    max-width: 340px;
    padding: 6px 0;
    margin-top: 8px !important;
}

.cb-menu .dropdown-item {
    white-space: normal;
    line-height: 1.5;
    padding: 10px 18px;
    font-size: 15px;
    color: #141414;
    transition: background .2s, padding .3s;
}

.cb-menu .dropdown-item:hover,
.cb-menu .dropdown-item:focus {
    background: #f4f4f2;
    padding-left: 24px;
}

.cb-menu .dropdown-item.router-link-active {
    background: #141414;
    color: #fff;
}

/* hide dropdown caret（工藝家介紹 / 故事 的 ::after 用來畫右雲朵括號，所以排除 .cb-paren） */
.dropdown-toggle:not(.cb-paren)::after {
    display: none !important
}

.dropdown-toggle.cb-paren::after {
    border: 0;
    margin: 0;
    vertical-align: initial;
}

.dropdown-menu {
    border-radius: 0;
    border: 1px solid rgba(20, 20, 20, .12);
    background: #ffffff;
}

.dropdown-item:active {
    background: #141414;
}

@media (max-width: 400px) {
    .cb-brand {
        font-size: 16px;
        gap: 8px;
    }

    .cb-brand img {
        width: 32px;
        height: 32px;
    }
}

@media (max-width: 991px) {
    .cb-nav .navbar-collapse {
        padding: 1rem 0;
        background: #ffffff;
    }

    .cb-paren {
        padding-left: 0 !important;
    }

    .cb-paren::before,
    .cb-paren::after {
        display: none;
    }
}
</style>
