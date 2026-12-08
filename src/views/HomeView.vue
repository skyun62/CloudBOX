<script setup>
import { ref, computed, onMounted, onBeforeUnmount } from 'vue'
import { RouterLink } from 'vue-router'

// 拍立得
import Swiper from 'swiper'
import 'swiper/css'
import LikeButton from '@/components/LikeButton.vue'

// 購物卡片 / 地圖
import ShoppingCard from '@/components/ShoppingCard.vue'
import MapContact from '@/components/MapContact.vue'

// ===== 圖片 =====
import glasser_japan from '@/assets/img/glasser_japan.jpg'
import glasser_taiwan from '@/assets/img/glasser_taiwan.jpg'
import glasser_geme from '@/assets/img/glasser_geme.png'
import glass_candy from '@/assets/img/glass_candy.png'
import glass_fish from '@/assets/img/glass_fish.png'
import glass_black from '@/assets/img/glass_black.png'
import c_1 from '@/assets/img/c_1.jpg'
import c_2 from '@/assets/img/c_2.jpg'
import c_3 from '@/assets/img/c_3.jpg'
import c_4 from '@/assets/img/c_4.jpg'
import c_5 from '@/assets/img/c_5.jpg'
import c_6 from '@/assets/img/c_6.jpg'
import c_7 from '@/assets/img/c_7.jpg'
import c_8 from '@/assets/img/c_8.jpg'
import b_222 from '@/assets/img/b_222.jpg'
import b_333 from '@/assets/img/b_333.jpg'
import g_1 from '@/assets/img/g_1.jpg'
import g_2 from '@/assets/img/g_2.jpg'
import g_3 from '@/assets/img/g_3.jpg'
import g_4 from '@/assets/img/g_4.jpg'
import g_5 from '@/assets/img/g_5.jpg'
import g_6 from '@/assets/img/g_6.jpg'
import lamp_4_1 from '@/assets/img/lamp_4_1.jpg'
import lamp_4_2 from '@/assets/img/lamp_4_2.jpg'
import lamp_4_3 from '@/assets/img/lamp_4_3.jpg'
import lamp_4_4 from '@/assets/img/lamp_4_4.jpg'
import banner1_3 from '@/assets/img/banner1_3.jpg'

// ===== 原本輪播的三個畫面（文字不變，改成首頁主視覺輪替） =====
const heroSlides = [
    { img: c_5, title: 'Pandora in the Cloud', text: '一個裝滿了驚喜、細節與「不妥協」的盒子。' },
    { img: b_222, title: '一種瀕臨失傳的技藝', text: '一塊泥土，或一根纖維的前世今生' },
    { img: b_333, title: '火光點燃的瞬間', text: '也是我們想留住的時刻' },
]
const slideIndex = ref(0)
const currentSlide = computed(() => heroSlides[slideIndex.value])
let slideTimer = null

// ===== 工藝家（文字完全沿用原本內容） =====
const craftsmen = [
    {
        id: 1,
        name: 'Marten Herma Anderson',
        sub: '',
        img: glass_candy,
        avatar: glasser_geme,
        role: '德國陶藝、建築、玻璃創作',
        ig: '@mrtn.ndrsn',
        igUrl: 'https://www.instagram.com/mrtn.ndrsn/',
        paragraphs: [
            'candy🍭, or lamp💡?這是筆者我第一次見到他的作品，一見鍾情。',
            '他的創作靈感來自一個淘氣的童年時刻：融化的糖果黏在發熱的燈泡上。',
            '我著迷於這份斑斕，它將可能被大人責備的頑皮(maybe中西文化差異haha)，變成晶瑩剔透的藝術。糖漿代表兒時記憶，燈泡代表著一種希望與想像。',
        ],
    },
    {
        id: 2,
        name: 'いとう みわ',
        sub: '(伊藤美和)',
        img: glass_fish,
        avatar: glasser_japan,
        role: '日本大阪人，玻璃創作',
        ig: '@miwaito.official',
        igUrl: 'https://www.instagram.com/miwaito.official/',
        paragraphs: [
            '藝術起源於不遠的日常生活，生活，就是一種藝術呀✨',
            '有時候我會想，日本文化似乎很常關注一些普通人無法注意到的尋常小事，',
            '然後讓它變得特別，又或者，獵奇🧟?',
            '你想像的到的東西他都可以用玻璃創作，無論是一隻鯨魚的解剖，',
            '或只是你家巷口餐車在賣的一顆漢堡。',
        ],
    },
    {
        id: 3,
        name: '陳建志',
        sub: '(Chien Chih Chen)',
        img: glass_black,
        avatar: glasser_taiwan,
        role: '台灣玻璃工藝',
        ig: '@ccc.117',
        igUrl: 'https://www.instagram.com/ccc.117/',
        paragraphs: [
            '玻璃跟其他媒材最不一樣的特質就是：耗材的重製成本非常高，它們零散而幾乎難以回收，不過他運用化學元素的調配與互補，總能化腐朽為神奇，在烈焰中轉手又重塑了一個生命的誕生。',
            '在他作品系列中，我最喜歡黑玉，那是將飽含鐵屑的回收玻璃重塑、賦予新生的結晶系列，或者說，我其實是更喜歡他的創作精神。',
            '出社會後有經歷一段迷茫，曾經有想過要去當全職學徒，就是在那樣渴求創造的形況下認識老師的，碰巧，老師一開始也是由學徒開始，讓我多了分親切感。',
        ],
    },
]

// ===== 作品是生命的縮影（原 PhotoMosaic 的六張圖） =====
const mosaic = [
    { img: g_1, cls: 'm1', speed: -0.08 },
    { img: g_2, cls: 'm2', speed: 0.06 },
    { img: g_3, cls: 'm3', speed: -0.14 },
    { img: g_4, cls: 'm4', speed: 0.1 },
    { img: g_5, cls: 'm5', speed: -0.05 },
    { img: g_6, cls: 'm6', speed: 0.12 },
]

// ===== 拍立得（原內容） =====
const polaroidPages = [
    [{ n: 1, cap: 'nice day' }, { n: 2, cap: '(❁´◡`❁)' }, { n: 3, cap: 'happyyyy✨' }],
    [{ n: 4, cap: 'At the café' }, { n: 5, cap: 'with friend' }],
    [{ n: 6, cap: 'lovely' }, { n: 7, cap: 'have fun' }],
    [{ n: 8, cap: 'have fun' }, { n: 9, cap: '╰(*°▽°*)╯' }],
]

const shoppingCards = [
    { img: c_5, smallTitle: '合作提案A', description: 'This is a UI concept project. No actual purchase is available.', price: "電洽" },
    { img: c_6, smallTitle: '合作提案B', description: 'This is a UI concept project. No actual purchase is available.', price: "電洽" },
    { img: c_7, smallTitle: '合作提案C', description: 'This is a UI concept project. No actual purchase is available.', price: "電洽" },
    { img: c_8, smallTitle: '合作提案D', description: 'This is a UI concept project. No actual purchase is available.', price: "電洽" },
]

const blogCards = [
    { id: 1, img: c_1, smallTitle: '火焰與玻璃之間', description: '當粗獷的原始材料遇上鮮豔色彩，如何在冷靜中帶有溫度？' },
    { id: 2, img: c_2, smallTitle: '器皿美學：日常儀式感', description: '一只碗、一個杯子，讓每一次使用都成為與美的相遇' },
    { id: 3, img: c_3, smallTitle: '玻璃吹製入門', description: '一塊砂礦如何在高溫與呼吸之間' },
    { id: 4, img: c_4, smallTitle: '重新定義「台灣製造」', description: '在這座城市的角落裡，重新定義「台灣製造」。' },
]

// ===== 主視覺：滑鼠視差 =====
const hero = ref(null)
function onHeroMove(e) {
    if (!hero.value) return
    const r = hero.value.getBoundingClientRect()
    const mx = (e.clientX - r.left) / r.width - 0.5
    const my = (e.clientY - r.top) / r.height - 0.5
    hero.value.style.setProperty('--mx', mx.toFixed(3))
    hero.value.style.setProperty('--my', my.toFixed(3))
}
function onHeroLeave() {
    hero.value?.style.setProperty('--mx', 0)
    hero.value?.style.setProperty('--my', 0)
}

// ===== 捲動效果：視差、括號開合、進場 =====
let rafId = null
let io = null
const reduceMotion = typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches

function tick() {
    const vh = window.innerHeight

    if (!reduceMotion) {
        document.querySelectorAll('[data-speed]').forEach((el) => {
            const r = el.parentElement.getBoundingClientRect()
            const center = r.top + r.height / 2 - vh / 2
            // 位移上限 ±40px，配合區塊上下留白，圖片不會移到標題或文字上
            const y = Math.max(-40, Math.min(40, center * parseFloat(el.dataset.speed)))
            el.style.transform = `translate3d(0, ${y.toFixed(1)}px, 0)`
        })
    }

    // 括號隨捲動張開：0 = 闔上, 1 = 張開
    document.querySelectorAll('[data-paren]').forEach((el) => {
        const r = el.getBoundingClientRect()
        const p = Math.min(1, Math.max(0, (vh - r.top) / (vh * 0.45)))
        el.style.setProperty('--p', reduceMotion ? 1 : p.toFixed(3))
    })

    rafId = requestAnimationFrame(tick)
}

onMounted(() => {
    new Swiper('.mySwiper', {
        slidesPerView: 1,
        spaceBetween: 50,
    })
    if (window.instgrm) {
        window.instgrm.Embeds.process()
    }

    // 進場動畫
    io = new IntersectionObserver(
        (entries) => {
            entries.forEach((en) => {
                if (en.isIntersecting) {
                    en.target.classList.add('is-in')
                    io.unobserve(en.target)
                }
            })
        },
        { threshold: 0.15, rootMargin: '0px 0px -8% 0px' }
    )
    document.querySelectorAll('[data-reveal]').forEach((el) => io.observe(el))

    // 主視覺輪替
    if (!reduceMotion) {
        slideTimer = setInterval(() => {
            slideIndex.value = (slideIndex.value + 1) % heroSlides.length
        }, 4200)
    }

    requestAnimationFrame(() => hero.value?.classList.add('is-ready'))
    rafId = requestAnimationFrame(tick)
})

onBeforeUnmount(() => {
    cancelAnimationFrame(rafId)
    clearInterval(slideTimer)
    io?.disconnect()
})

function goTop(e) {
    e.preventDefault()
    window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' })
}
</script>

<template>
    <div class="cb-home">

        <!-- ================= 主視覺 ================= -->
        <header ref="hero" class="cb-hero" @mousemove="onHeroMove" @mouseleave="onHeroLeave">
            <div class="cb-hero__top">
                <p class="cb-hero__lead">
                    <Transition name="swap" mode="out-in">
                        <span :key="slideIndex">
                            <strong>{{ currentSlide.title }}</strong><br>{{ currentSlide.text }}
                        </span>
                    </Transition>
                </p>
                <ol class="cb-hero__dots" aria-label="主視覺切換">
                    <li v-for="(s, i) in heroSlides" :key="i">
                        <button :class="{ on: i === slideIndex }" :aria-label="s.title" @click="slideIndex = i"></button>
                    </li>
                </ol>
            </div>

            <h1 class="cb-type cp-450" aria-label="Pandora in the Cloud">
                <!-- row 1 -->
                <span class="row-l">
                    <span class="g p" style="--i:0"><CloudParen side="l" /></span><span class="g" style="--i:1">Pandora</span>
                    <span class="t" style="--w:.5;--h:.62;--d:40;--i:2"><img :src="lamp_4_1" alt="lamp"></span>
                    <span class="t hide-md" style="--w:.62;--h:.46;--d:-24;--i:3"><img :src="g_5" alt="glass"></span>
                    <span class="t hide-sm" style="--w:1.1;--h:.9;--d:52;--i:4" data-cap="Marten Herma Anderson"><img :src="glass_candy" alt="Marten Herma Anderson 作品"></span>
                    <span class="g p" style="--i:5"><CloudParen side="r" /></span>
                    <span class="sp"></span>
                    <span class="g p" style="--i:6"><CloudParen side="l" /></span>
                    <span class="t" style="--w:.42;--h:.42;--d:-50;--i:7"><img :src="g_3" alt="glass"></span>
                    <span class="t hide-sm" style="--w:.8;--h:1.0;--d:60;--i:8" data-cap="いとう みわ"><img :src="glasser_japan" alt="いとう みわ"></span>
                </span>
                <!-- row 2 -->
                <span class="row-l">
                    <span class="sp-s"></span>
                    <span class="t hide-md" style="--w:.45;--h:.56;--d:44;--i:9"><img :src="lamp_4_3" alt="lamp"></span>
                    <span class="g" style="--i:10">in</span>
                    <span class="t feature" style="--w:1.4;--h:.95;--d:-20;--i:11" :data-cap="currentSlide.title">
                        <TransitionGroup name="xfade">
                            <img v-for="(s, i) in heroSlides" v-show="i === slideIndex" :key="i" :src="s.img" :alt="s.title">
                        </TransitionGroup>
                    </span>
                    <span class="g" style="--i:12">the</span>
                    <span class="g p" style="--i:13"><CloudParen side="r" /></span>
                    <span class="sp"></span>
                    <span class="g p" style="--i:14"><CloudParen side="l" /></span>
                    <span class="t" style="--w:.85;--h:.95;--d:-32;--i:15" data-cap="いとう みわ 作品"><img :src="glass_fish" alt="いとう みわ 作品"></span>
                </span>
                <!-- row 3 -->
                <span class="row-l">
                    <span class="t" style="--w:.44;--h:.58;--d:24;--i:16"><img :src="lamp_4_4" alt="lamp"></span>
                    <span class="g p" style="--i:17"><CloudParen side="r" /></span>
                    <span class="sp-s"></span>
                    <span class="g p" style="--i:18"><CloudParen side="l" /></span>
                    <span class="t" style="--w:.85;--h:.85;--d:-44;--i:19" data-cap="陳建志"><img :src="glasser_taiwan" alt="陳建志"></span>
                    <span class="t hide-md" style="--w:.72;--h:.6;--d:32;--i:20"><img :src="banner1_3" alt="interior"></span>
                    <span class="sp"></span>
                    <span class="g" style="--i:21">Cloud</span>
                </span>
                <!-- row 4 -->
                <span class="row-l">
                    <span class="t hide-sm" style="--w:.6;--h:.5;--d:-28;--i:22" data-cap="Marten Herma Anderson"><img :src="glasser_geme" alt="Marten Herma Anderson"></span>
                    <span class="t" style="--w:1.0;--h:.75;--d:40;--i:23" data-cap="陳建志 作品"><img :src="glass_black" alt="陳建志 作品"></span>
                    <span class="g p" style="--i:24"><CloudParen side="r" /></span>
                    <span class="sp"></span>
                    <span class="g p" style="--i:25"><CloudParen side="l" /></span>
                    <span class="t" style="--w:.5;--h:.7;--d:-36;--i:26"><img :src="lamp_4_2" alt="lamp"></span>
                    <span class="t hide-sm" style="--w:.9;--h:.6;--d:24;--i:27"><img :src="g_1" alt="glass"></span>
                    <span class="g p" style="--i:28"><CloudParen side="r" /></span>
                </span>
            </h1>

            <div class="cb-hero__bottom">
                <a href="#craftsmen" class="cb-pill">↓ scroll</a>
                <p class="cb-hero__meta">
                    Glass · Craft · Story<br>
                    3 craftsmen<br>
                    臺中市南屯區
                </p>
            </div>
        </header>

        <!-- ================= 跑馬燈標語 ================= -->
        <section class="cb-marquee" aria-label="每一件工藝品，也許都是某個人一生的偏執">
            <div class="cb-marquee__track">
                <span v-for="n in 2" :key="n" class="cb-marquee__set" :aria-hidden="n === 2">
                    <span><CloudParen side="l" />每一件工藝品，也許都是某個人一生的偏執<CloudParen side="r" /></span>
                    <em>「用心」的瞬間，也是分享的起點。</em>
                    <span><CloudParen side="l" />每一件工藝品，也許都是某個人一生的偏執<CloudParen side="r" /></span>
                    <em>「用心」的瞬間，也是分享的起點。</em>
                </span>
            </div>
        </section>

        <!-- ================= 三位工藝家 ================= -->
        <section id="craftsmen" class="cb-wrap">
            <article v-for="(c, i) in craftsmen" :key="c.id" class="cb-maker" :class="{ flip: i % 2 === 1 }">
                <div class="cb-maker__label" data-reveal>
                    <span><CloudParen side="l" />{{ String(i + 1).padStart(2, '0') }}/03<CloudParen side="r" /></span>
                    <span>{{ c.role }}</span>
                    <a :href="c.igUrl" target="_blank" rel="noopener">{{ c.ig }} ↗</a>
                </div>

                <h2 class="cb-maker__name cp-300" data-paren>
                    <span class="pl"><CloudParen side="l" /></span>
                    <span class="nm">{{ c.name }}<small v-if="c.sub"><CloudText :text="c.sub" /></small></span>
                    <span class="gap" aria-hidden="true"></span>
                    <span class="pr"><CloudParen side="r" /></span>
                </h2>

                <div class="cb-maker__body">
                    <figure class="cb-maker__img" data-reveal>
                        <div class="frame">
                            <img :src="c.img" :alt="`${c.name} 作品`" data-speed="-0.06">
                        </div>
                    </figure>
                    <div class="cb-maker__text" data-reveal>
                        <p v-for="(p, k) in c.paragraphs" :key="k"><CloudText :text="p" /></p>
                        <RouterLink :to="`/craftsman/${c.id}`" class="cb-link">read more →</RouterLink>
                    </div>
                </div>
            </article>
        </section>

        <!-- ================= Pandora in the Cloud + 工藝家索引 ================= -->
        <section class="cb-wrap cb-statement" data-paren>
            <p class="cb-statement__big cp-300">
                <span class="pl"><CloudParen side="l" /></span>Pandora in the Cloud<span class="pr"><CloudParen side="r" /></span>
            </p>
            <p class="cb-statement__sub" data-reveal>只是一個純粹因為喜歡而凝視的人，然後把這份欣賞，分享給同樣想看見美的你。</p>
        </section>

        <section class="cb-wrap cb-index">
            <RouterLink v-for="(c, i) in craftsmen" :key="c.id" :to="`/craftsman/${c.id}`" class="cb-index__row"
                data-reveal>
                <span class="no">{{ String(i + 1).padStart(2, '0') }}</span>
                <img class="av" :src="c.avatar" :alt="c.name">
                <span class="nm">{{ c.name }} <small v-if="c.sub"><CloudText :text="c.sub" /></small></span>
                <span class="rl">{{ c.role }}</span>
                <span class="go">read more ↗</span>
            </RouterLink>
        </section>

        <!-- ================= 作品是生命的縮影 ================= -->
        <section class="cb-wrap cb-split" data-reveal>
            <h3 class="cp-wrap cp-400">作品是生命的縮影</h3>
            <p>曾經有個朋友跟我說過一段我很喜歡的話，他說：「買一個人的產品就像是買了他的故事、奮鬥，是因為有這些經歷他才可以做出這個東西、然後賣給你。」</p>
        </section>

        <section class="cb-wrap cb-scatter">
            <div v-for="(m, i) in mosaic" :key="i" class="cb-scatter__item" :class="m.cls" data-reveal>
                <div class="cb-scatter__inner" :data-speed="m.speed"><img :src="m.img" alt="" loading="lazy"></div>
            </div>
        </section>

        <!-- ================= 一輩子專心做一件事的工藝家（拍立得） ================= -->
        <section class="cb-wrap cb-split" data-reveal>
            <h3 class="cp-wrap cp-400">一輩子專心做一件事的工藝家</h3>
            <p>擇所愛，讓靈感在舒適中自由流動。</p>
        </section>

        <section class="cb-wrap cb-polaroids">
            <div class="swiper mySwiper">
                <div class="swiper-wrapper">
                    <div v-for="(page, pi) in polaroidPages" :key="pi" class="swiper-slide">
                        <div v-for="p in page" :key="p.n" class="polaroid">
                            <div class="photo">
                                <img :src="`https://picsum.photos/400/500?${p.n}`" alt="" loading="lazy">
                            </div>
                            <LikeButton class="like-btn" />
                            <div class="caption"><CloudText :text="p.cap" /></div>
                        </div>
                    </div>
                </div>
            </div>
            <p class="cb-hint">← drag →</p>
            <div class="cb-center">
                <RouterLink to="/photo" class="cb-pill dark"><CloudParen side="l" />Look more →<CloudParen side="r" /></RouterLink>
            </div>
        </section>

        <!-- ================= 部落格 ================= -->
        <section class="cb-wrap cb-blog">
            <RouterLink v-for="(b, i) in blogCards" :key="b.id" :to="`/blog/${b.id}`" class="cb-post" data-reveal
                :style="{ '--i': i }">
                <div class="cb-post__img"><img :src="b.img" :alt="b.smallTitle" loading="lazy"></div>
                <span class="cb-post__no"><CloudParen side="l" />{{ String(b.id).padStart(2, '0') }}<CloudParen side="r" /></span>
                <h4><CloudText :text="b.smallTitle" /></h4>
                <p><CloudText :text="b.description" /></p>
                <span class="cb-link">read more →</span>
            </RouterLink>
        </section>

        <!-- ================= 座標 ================= -->
        <section class="cb-wrap cb-split" data-reveal>
            <h3 class="cp-wrap cp-400">座標</h3>
            <p>我們在城市的角落安置<br>地址：408臺中市南屯區向上路二段168號4樓</p>
        </section>
        <section class="cb-wrap cb-map" data-reveal>
            <MapContact @submit="(data) => console.log('表單送出', data)" />
        </section>

        <!-- ================= 或許，你也會喜歡 ================= -->
        <section class="cb-wrap cb-split" id="cardlist" data-reveal>
            <h3 class="cp-wrap cp-400">或許，你也會喜歡</h3>
            <p>相遇是意外或是巧合。</p>
        </section>
        <section class="cb-wrap cb-shop">
            <div class="row">
                <ShoppingCard v-for="(item, index) in shoppingCards" :key="index" :img="item.img"
                    :smallTitle="item.smallTitle" :description="item.description" :price="item.price" :index="index" />
            </div>
        </section>

        <div class="cb-wrap cb-top">
            <a href="#" class="cb-pill" @click="goTop">Go top ↑</a>
        </div>
    </div>
</template>

<style scoped>
/* =========================================================
   Pandora in the Cloud — 「括號」編排風格
   淺灰底、細線無襯線大字、括號切分版面、小圖散落於文字之間
   ========================================================= */
.cb-home {
    --bg: #ffffff;
    --ink: #141414;
    --mute: #6e6e6a;
    --line: rgba(20, 20, 20, .12);
    --soft: #f4f4f2;
    --accent: #ba9393;
    --sans: 'ZevHeiTC-N Web', 'PingFang TC', 'Microsoft JhengHei', sans-serif;
    background: var(--bg);
    color: var(--ink);
    font-family: 'ZevHeiTC-N Web', 'PingFang TC', 'Microsoft JhengHei', sans-serif;
    overflow-x: clip;
}

.cb-home * {
    font-family: inherit;
}

.cb-wrap {
    max-width: 1440px;
    margin: 0 auto;
    padding-left: clamp(18px, 4vw, 56px);
    padding-right: clamp(18px, 4vw, 56px);
}

/* ---------- 共用：按鈕 / 連結 ---------- */
.cb-pill {
    display: inline-flex;
    align-items: center;
    gap: .4em;
    padding: .55em 1.2em;
    border-radius: 999px;
    background: #fff;
    border: 1px solid var(--ink);
    color: var(--ink);
    text-decoration: none;
    font-size: 15px;
    transition: background .3s, color .3s, transform .3s;
}

.cb-pill:hover {
    background: var(--ink);
    color: #fff;
    transform: translateY(-2px);
}

.cb-pill.dark {
    background: transparent;
    border: 1px solid var(--ink);
    font-size: 18px;
}

.cb-pill.dark:hover {
    background: var(--ink);
}

.cb-link {
    display: inline-block;
    margin-top: 1.2rem;
    color: var(--ink);
    text-decoration: none;
    font-size: 15px;
    border-bottom: 1px solid currentColor;
    padding-bottom: 2px;
    transition: letter-spacing .35s, color .3s;
}

.cb-link:hover {
    letter-spacing: .08em;
    color: var(--accent);
}

.cb-center {
    display: flex;
    justify-content: center;
    padding: 3rem 0 1rem;
}

/* ---------- 進場動畫 ---------- */
[data-reveal] {
    opacity: 0;
    transform: translateY(36px);
    transition: opacity .9s cubic-bezier(.2, .7, .1, 1), transform .9s cubic-bezier(.2, .7, .1, 1);
    transition-delay: calc(var(--i, 0) * 90ms);
}

[data-reveal].is-in {
    opacity: 1;
    transform: none;
}

/* =================== 主視覺 =================== */
.cb-hero {
    --mx: 0;
    --my: 0;
    position: relative;
    min-height: calc(100svh - 64px);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: clamp(16px, 2.4vw, 32px) clamp(18px, 3vw, 44px) clamp(18px, 2.4vw, 32px);
}

.cb-hero__top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 1rem;
}

.cb-hero__lead {
    font-size: clamp(16px, 1.6vw, 24px);
    line-height: 1.35;
    margin: 0;
    min-height: 2.7em;
}

.cb-hero__lead strong {
    font-weight: 500;
}

.cb-hero__dots {
    display: flex;
    gap: 8px;
    list-style: none;
    margin: .4em 0 0;
    padding: 0;
}

.cb-hero__dots button {
    width: 28px;
    height: 3px;
    border: 0;
    padding: 0;
    background: var(--line);
    transition: background .3s, width .3s;
}

.cb-hero__dots button.on {
    background: var(--ink);
    width: 44px;
}

/* 大字排版 */
.cb-type {
    /* ▼ 主視覺可調整的兩個數值 ▼
       --gap：圖片與文字、圖片與圖片之間的距離（em = 字的大小的倍數，.12em 約為字高的 12%）
       --fs ：大字的大小 */
    --gap: .12em;
    /* --parallax：滑鼠視差的整體倍率。1 = 基本幅度、0 = 關閉、2 = 兩倍。
       每張圖另外有自己的 --d（寫在 HTML 的 style 裡），數字越大移動越多、負號反方向。
       大字在圖片上層，所以幅度調大也不會蓋住字；只是圖片之間可能互相重疊。 */
    --parallax: 1.5;
    --fs: clamp(48px, min(8.4vw, 14.5vh), 160px);
    font-size: var(--fs);
    font-weight: 300;
    line-height: 1;
    letter-spacing: -0.02em;
    /* 宙黑體字框較高，上下多留 .25em 讓大字不碰到上下的小字 */
    margin: .25em 0;
    display: flex;
    flex-direction: column;
    gap: .08em;
}

.row-l {
    display: flex;
    align-items: center;
    gap: var(--gap);
    white-space: nowrap;
}

.row-l .sp {
    flex: 1;
}

.row-l .sp-s {
    width: .5em;
}

/* 主視覺括號（雲朵括號）的線條粗細＝ h1 上的 .cp-450，與大字字重 450 一致；
   若之後改了 .g 的 font-weight，請把 .cp-450 一起改成最接近的 .cp-300 / .cp-400 / .cp-500 / .cp-700 */

.g {
    /* 大字在圖片上層：圖片跟著滑鼠移動時，最多從字的後面經過，不會蓋住字 */
    position: relative;
    z-index: 2;
    display: inline-block;
    font-weight: 450;
    opacity: 0;
    transform: translateY(.35em);
    transition: opacity .9s cubic-bezier(.2, .7, .1, 1), transform .9s cubic-bezier(.2, .7, .1, 1);
    transition-delay: calc(var(--i) * 45ms);
}

.g.latin {
    font-family: 'ZevHeiTC-N Web', 'PingFang TC', 'Microsoft JhengHei', sans-serif;
}

/* 圖片磚：尺寸以字級 em 為單位，隨字一起縮放 */
.t {
    position: relative;
    display: inline-block;
    flex: none;
    width: calc(var(--w) * 1em);
    height: calc(var(--h) * 1em);
    /* 滑鼠視差位移跟著 --gap 縮放，最多只移動間距的 4 成，不會壓到文字 */
    transform: translate3d(calc(var(--mx) * var(--d) * var(--parallax) * var(--gap) / 30), calc(var(--my) * var(--d) * var(--parallax) * var(--gap) / 30), 0);
    transition: transform .6s cubic-bezier(.2, .7, .1, 1);
    z-index: 1;
}

.t img {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    opacity: 0;
    transform: scale(.4);
    transition: opacity .7s ease, transform .9s cubic-bezier(.2, .9, .2, 1.15);
    transition-delay: calc(var(--i) * 55ms + 250ms);
}

.cb-hero.is-ready .g {
    opacity: 1;
    transform: none;
}

.cb-hero.is-ready .t img {
    opacity: 1;
    transform: scale(1);
}

/* hover：放大並顯示名稱 */
/* hover：圖片只在自己的框內放大，名稱標籤也在框內，不會蓋到旁邊的字 */
.t {
    overflow: hidden;
}

.cb-hero.is-ready .t:hover img {
    transform: scale(1.12);
    transition-delay: 0s;
}

.t[data-cap]::after {
    content: attr(data-cap);
    position: absolute;
    left: 4px;
    right: 4px;
    bottom: 4px;
    font-size: 11px;
    line-height: 1.2;
    letter-spacing: .02em;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
    background: var(--ink);
    color: #fff;
    padding: 4px 6px;
    opacity: 0;
    transform: translateY(6px);
    pointer-events: none;
    transition: opacity .3s, transform .3s;
    z-index: 2;
}

.t[data-cap]:hover::after {
    opacity: 1;
    transform: none;
}

/* 主視覺輪替圖（原輪播三張） */
.t.feature img {
    transition-property: opacity, transform;
}

.xfade-enter-active,
.xfade-leave-active {
    transition: opacity 1.1s ease, clip-path 1.1s cubic-bezier(.7, 0, .2, 1) !important;
}

.xfade-enter-from {
    clip-path: inset(0 0 0 100%);
}

.xfade-enter-to {
    clip-path: inset(0 0 0 0);
}

.xfade-leave-to {
    opacity: 0 !important;
}

.swap-enter-active,
.swap-leave-active {
    transition: opacity .45s ease, transform .45s ease;
}

.swap-enter-from {
    opacity: 0;
    transform: translateY(10px);
}

.swap-leave-to {
    opacity: 0;
    transform: translateY(-10px);
}

.cb-hero__bottom {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
}

.cb-hero__meta {
    margin: 0;
    font-size: clamp(16px, 1.6vw, 24px);
    line-height: 1.2;
}

/* =================== 跑馬燈 =================== */
.cb-marquee {
    border-top: 1px solid var(--line);
    border-bottom: 1px solid var(--line);
    overflow: hidden;
    padding: 1.1rem 0;
}

.cb-marquee__track {
    display: flex;
    width: max-content;
    animation: marquee 38s linear infinite;
}

.cb-marquee:hover .cb-marquee__track {
    animation-play-state: paused;
}

.cb-marquee__set {
    display: flex;
    align-items: center;
    gap: 3rem;
    padding-right: 3rem;
    font-size: clamp(22px, 3vw, 44px);
    font-weight: 300;
    white-space: nowrap;
}

.cb-marquee__set em {
    font-style: normal;
    font-size: .55em;
    color: var(--mute);
}

@keyframes marquee {
    to {
        transform: translateX(-50%);
    }
}

/* =================== 工藝家 =================== */
.cb-maker {
    padding: clamp(64px, 10vw, 140px) 0 clamp(24px, 4vw, 48px);
    border-bottom: 1px solid var(--line);
}

.cb-maker__label {
    display: flex;
    flex-wrap: wrap;
    gap: .5rem 2rem;
    font-size: 14px;
    color: var(--mute);
    margin-bottom: 1rem;
}

.cb-maker__label a {
    color: var(--ink);
    text-decoration: none;
    margin-left: auto;
    letter-spacing: .06em;
}

.cb-maker__label a:hover {
    color: var(--accent);
}

/* 括號隨捲動張開 */
[data-paren] {
    --p: 0;
}

.cb-maker__name,
.cb-statement__big {
    display: flex;
    align-items: baseline;
    flex-wrap: nowrap;
    font-size: clamp(40px, 7.4vw, 124px);
    font-weight: 300;
    letter-spacing: -0.025em;
    /* 宙黑體的字框約 1.45em，行高拉高避免與上下文字的字框重疊 */
    line-height: 1.32;
    margin: 0 0 clamp(24px, 4vw, 56px);
}

.cb-maker__name .pl,
.cb-maker__name .pr,
.cb-statement__big .pl,
.cb-statement__big .pr {
    display: inline-block;
    font-weight: 200;
    will-change: transform;
}

/* 名字永遠完整顯示；右括號由名字旁邊被「推」到最右側 */
.cb-maker__name .nm {
    display: inline-block;
    min-width: 0;
    flex: 0 1 auto;
    padding: 0 .12em;
    opacity: calc(.25 + var(--p) * .75);
}

.cb-maker__name .gap {
    flex: var(--p) 1 0px;
    min-width: 0;
}

.cb-maker__name .pr {
    flex: none;
}

/* 宣言：括號由貼近文字往外張開（只往外移，不會壓字） */
.cb-statement__big .pl {
    transform: translateX(calc(var(--p) * -.3em));
}

.cb-statement__big .pr {
    transform: translateX(calc(var(--p) * .3em));
}

.cb-maker__name small {
    display: block;
    font-size: .38em;
    line-height: 1.45;
    letter-spacing: 0;
    margin-top: .1em;
    color: var(--mute);
}

.cb-maker.flip .cb-maker__name {
    flex-direction: row;
}

.cb-maker__body {
    display: grid;
    grid-template-columns: 5fr 7fr;
    gap: clamp(24px, 5vw, 80px);
    align-items: start;
}

.cb-maker.flip .cb-maker__body {
    grid-template-columns: 7fr 5fr;
}

.cb-maker.flip .cb-maker__img {
    order: 2;
}

.cb-maker__img {
    margin: 0;
}

.cb-maker__img .frame {
    overflow: hidden;
    aspect-ratio: 4 / 5;
    background: var(--soft);
}

.cb-maker__img img {
    width: 100%;
    height: 116%;
    margin-top: -8%;
    object-fit: cover;
    display: block;
    transition: scale 1.2s cubic-bezier(.2, .7, .1, 1);
}

.cb-maker__img:hover img {
    scale: 1.05;
}

.cb-maker__img[data-reveal] {
    opacity: 1;
    transform: none;
}

.cb-maker__img .frame {
    clip-path: inset(100% 0 0 0);
    transition: clip-path 1.3s cubic-bezier(.7, 0, .2, 1);
}

.cb-maker__img.is-in .frame {
    clip-path: inset(0 0 0 0);
}

.cb-maker__text {
    font-size: clamp(16px, 1.25vw, 19px);
    line-height: 1.95;
    max-width: 36em;
    padding-top: .5rem;
}

.cb-maker__text p {
    margin: 0 0 .6em;
}

/* =================== 宣言 =================== */
.cb-statement {
    padding-top: clamp(80px, 12vw, 180px);
    padding-bottom: clamp(32px, 5vw, 64px);
    text-align: center;
}

.cb-statement__big {
    justify-content: center;
    font-size: clamp(26px, 6.4vw, 112px);
    padding: 0 .35em;
}

.cb-statement__big .pl,
.cb-statement__big .pr {
    padding: 0 .1em;
}

.cb-statement__sub {
    font-size: clamp(16px, 1.4vw, 20px);
    color: var(--mute);
    max-width: 30em;
    margin: 0 auto;
    line-height: 1.8;
}

/* =================== 工藝家索引 =================== */
.cb-index {
    padding-top: clamp(24px, 4vw, 48px);
    padding-bottom: clamp(64px, 8vw, 120px);
}

.cb-index__row {
    display: grid;
    grid-template-columns: 60px auto 1.4fr 1fr auto;
    align-items: center;
    gap: 1.5rem;
    padding: 1.4rem 0;
    border-top: 1px solid var(--line);
    color: var(--ink);
    text-decoration: none;
    position: relative;
    transition: padding .45s cubic-bezier(.2, .7, .1, 1), color .3s;
}

.cb-index__row:last-of-type {
    border-bottom: 1px solid var(--line);
}

.cb-index__row::before {
    content: '';
    position: absolute;
    inset: 0;
    background: var(--ink);
    transform: scaleY(0);
    transform-origin: bottom;
    transition: transform .45s cubic-bezier(.2, .7, .1, 1);
    z-index: 0;
}

.cb-index__row>* {
    position: relative;
    z-index: 1;
}

.cb-index__row:hover {
    color: #fff;
    padding-left: 1.2rem;
    padding-right: 1.2rem;
}

.cb-index__row:hover::before {
    transform: scaleY(1);
}

.cb-index__row .no {
    font-size: 14px;
}

/* 頭像在列內展開（佔自己的欄位，不覆蓋文字） */
.cb-index__row .av {
    display: block;
    width: 0;
    height: 64px;
    object-fit: cover;
    border-radius: 50%;
    opacity: 0;
    transition: width .45s cubic-bezier(.2, .7, .1, 1), opacity .3s;
}

.cb-index__row:hover .av,
.cb-index__row:focus-visible .av {
    width: 64px;
    opacity: 1;
}

.cb-index__row .nm {
    font-size: clamp(22px, 2.8vw, 40px);
    font-weight: 300;
    line-height: 1.15;
}

.cb-index__row .nm small {
    font-size: .5em;
    opacity: .7;
}

.cb-index__row .rl {
    font-size: 15px;
    opacity: .8;
}

.cb-index__row .go {
    font-size: 14px;
    white-space: nowrap;
}

/* =================== 段落標題（左標題 / 右內文） =================== */
.cb-split {
    display: grid;
    grid-template-columns: 4fr 8fr;
    gap: 1rem 3rem;
    padding-top: clamp(56px, 8vw, 110px);
    padding-bottom: clamp(24px, 3vw, 40px);
    align-items: end;
}

.cb-split h3 {
    font-size: clamp(24px, 2.6vw, 38px);
    font-weight: 400;
    margin: 0;
    line-height: 1.25;
}


.cb-split p {
    margin: 0;
    font-size: clamp(16px, 1.3vw, 19px);
    line-height: 1.85;
    color: #333;
}

/* =================== 散落圖輯 =================== */
.cb-scatter {
    position: relative;
    display: grid;
    grid-template-columns: repeat(12, 1fr);
    grid-auto-rows: minmax(40px, auto);
    gap: 1.2rem;
    padding-top: 56px;
    padding-bottom: 96px;
    overflow: hidden;
}

.cb-scatter__item {
    position: relative;
}

.cb-scatter__inner {
    width: 100%;
    height: 100%;
    overflow: hidden;
    will-change: transform;
}

.cb-scatter__item img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    filter: grayscale(.25);
    transition: filter .6s, scale .8s cubic-bezier(.2, .7, .1, 1);
}

.cb-scatter__inner:hover img {
    filter: none;
    scale: 1.06;
}

.m1 { grid-column: 1 / span 3; aspect-ratio: 2/3; margin-top: 4rem; }
.m2 { grid-column: 5 / span 4; aspect-ratio: 2/3; }
.m3 { grid-column: 10 / span 3; aspect-ratio: 3/2; margin-top: 10rem; }
.m4 { grid-column: 1 / span 5; aspect-ratio: 4/3; }
.m5 { grid-column: 8 / span 2; aspect-ratio: 3/4; margin-top: 4rem; }
.m6 { grid-column: 10 / span 3; aspect-ratio: 1/1; margin-top: 1rem; }

/* =================== 拍立得 =================== */
.cb-polaroids {
    overflow: hidden;
}

.cb-polaroids .swiper-slide {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 30px;
    padding: 20px 0 10px;
}

.polaroid {
    max-width: 230px;
    width: 100%;
    background: #fff;
    border: 1px solid var(--line);
    padding: 12px 12px 18px;
    position: relative;
    cursor: grab;
    transition: transform .5s cubic-bezier(.2, .7, .1, 1), box-shadow .5s;
}

.polaroid:nth-child(odd) {
    transform: rotate(-1.6deg);
}

.polaroid:nth-child(even) {
    transform: rotate(1.4deg) translateY(14px);
}

.polaroid:hover {
    transform: rotate(0) translateY(-10px) scale(1.03);
    box-shadow: 0 30px 50px -25px rgba(0, 0, 0, .35);
}

.photo {
    width: 100%;
    aspect-ratio: 4 / 5;
    overflow: hidden;
    background: var(--soft);
}

.photo img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
}

.caption {
    margin-top: 16px;
    text-align: center;
    font-size: 15px;
    color: var(--ink);
}

.like-btn {
    font-size: 12px;
    position: absolute;
    left: 10px;
    z-index: 10;
}

.cb-hint {
    text-align: center;
    font-size: 13px;
    color: var(--mute);
    margin: 1.4rem 0 0;
    letter-spacing: .2em;
}

/* =================== 部落格 =================== */
.cb-blog {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: clamp(16px, 2vw, 32px);
    padding-top: clamp(56px, 8vw, 110px);
}

.cb-post {
    color: var(--ink);
    text-decoration: none;
    display: block;
}

.cb-post__img {
    overflow: hidden;
    aspect-ratio: 3 / 4;
    background: var(--soft);
    margin-bottom: 1rem;
}

.cb-post__img img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    filter: grayscale(1);
    transition: filter .7s, scale 1s cubic-bezier(.2, .7, .1, 1);
}

.cb-post:hover .cb-post__img img {
    filter: none;
    scale: 1.06;
}

.cb-post__no {
    font-size: 13px;
    color: var(--mute);
}

.cb-post h4 {
    font-size: clamp(18px, 1.5vw, 22px);
    font-weight: 500;
    margin: .3rem 0 .4rem;
}

.cb-post p {
    font-size: 15px;
    line-height: 1.7;
    color: #444;
    margin: 0;
}

.cb-post .cb-link {
    margin-top: .8rem;
}

/* =================== 地圖 / 購物（覆寫子元件外觀，不動其邏輯） =================== */
.cb-map :deep(iframe) {
    filter: grayscale(1) contrast(1.05);
    display: block;
}

.cb-map :deep(.contact-card) {
    border-radius: 0 !important;
    padding: 1.6rem !important;
    box-shadow: 0 30px 60px -30px rgba(0, 0, 0, .3);
}

.cb-map :deep(.contact-card h4) {
    font-weight: 400;
}

.cb-map :deep(.form-control) {
    border-radius: 0;
    border: 0;
    border-bottom: 1px solid var(--ink);
    background: transparent;
    padding-left: 0;
}

.cb-map :deep(.form-control:focus) {
    box-shadow: none;
    border-color: var(--accent);
}

.cb-map :deep(.btn-primary) {
    background: var(--ink);
    border: 0;
    border-radius: 999px;
}

.cb-map :deep(.btn-primary:hover) {
    background: var(--accent);
}

.cb-shop :deep(.card) {
    background: transparent;
    border: 0;
    border-radius: 0;
    padding: 0 !important;
}

.cb-shop :deep(.card-img-top) {
    border-radius: 0;
}

.cb-shop :deep(.card-body) {
    padding: 1rem 0 0;
}

.cb-shop :deep(.card-title) {
    font-weight: 500;
}

.cb-shop :deep(.price) {
    color: var(--ink);
}

.cb-shop :deep(.shopping-btn) {
    border-color: var(--ink);
    color: var(--ink);
    border-radius: 999px;
}

.cb-shop :deep(.shopping-btn:hover) {
    background: var(--ink);
    color: #fff;
}

.cb-top {
    display: flex;
    justify-content: flex-end;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

/* =================== 響應式 =================== */
@media (max-width: 1100px) {
    .hide-md {
        display: none !important;
    }
}

@media (max-width: 991px) {
    .cb-blog {
        grid-template-columns: repeat(2, 1fr);
    }

    .cb-index__row {
        grid-template-columns: 40px auto 1fr auto;
    }

    .cb-index__row .rl {
        display: none;
    }
}

@media (max-width: 767px) {
    .cb-type {
        --fs: 12.5vw;
    }

    .row-l .sp-s {
        width: .18em;
    }

    .hide-sm {
        display: none !important;
    }

    .cb-hero {
        min-height: auto;
        gap: 1.5rem;
    }

    .cb-maker__body,
    .cb-maker.flip .cb-maker__body {
        grid-template-columns: 1fr;
    }

    .cb-maker.flip .cb-maker__img {
        order: 0;
    }

    .cb-maker__name {
        font-size: 34px;
    }

    .cb-maker__name .nm {
        opacity: 1;
    }

    .cb-split {
        grid-template-columns: 1fr;
    }

    .cb-scatter {
        grid-template-columns: repeat(2, 1fr);
        gap: .8rem;
    }

    .cb-scatter__item {
        grid-column: auto !important;
        margin-top: 0 !important;
    }

    .cb-scatter__item:nth-child(even) {
        margin-top: 2.5rem !important;
    }

    .cb-polaroids .swiper-slide {
        flex-wrap: wrap;
        gap: 16px;
    }

    .polaroid {
        max-width: 150px;
    }

    .cb-index__row .av {
        width: 52px;
        height: 52px;
        opacity: 1;
    }

    .cb-index__row {
        grid-template-columns: 52px 1fr;
    }

    .cb-index__row .no,
    .cb-index__row .go {
        display: none;
    }

}

@media (prefers-reduced-motion: reduce) {

    .cb-home *,
    .cb-home *::before,
    .cb-home *::after {
        animation: none !important;
        transition-duration: .01ms !important;
        transition-delay: 0s !important;
    }

    [data-reveal] {
        opacity: 1;
        transform: none;
    }
}
</style>
