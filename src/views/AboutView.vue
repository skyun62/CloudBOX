<script setup>
//表格
import DataTable from '@/components/DataTable.vue'
import logo from '@/assets/img/logo.svg'
import glass_candy from '@/assets/img/glass_candy.png'
import glass_fish from '@/assets/img/glass_fish.png'
import glass_black from '@/assets/img/glass_black.png'

const skills = [
    { label: 'UI/UX Design', icon: 'bi-vector-pen' },
    { label: 'Wireframing', icon: 'bi-layout-text-window' },
    { label: 'Prototyping', icon: 'bi-phone' },
    { label: 'User Research', icon: 'bi-person-search' },
    { label: 'Vue 3', icon: 'bi-code-slash' },
    { label: 'HTML / CSS', icon: 'bi-braces' },
]
</script>

<template>
    <main class="cb-page about">

        <!-- Hero：大字 + 散落小圖 -->
        <section class="about-hero">
            <p class="cb-eyebrow cb-rise">
                <span>☁ 工藝 × 品味故事</span>
                <span><CloudParen side="l" />About<CloudParen side="r" /></span>
            </p>

            <h1 class="about-type cp-300" aria-label="Pandora in the Cloud">
                <span class="ln cb-rise" style="--i:1">
                    <span class="p"><CloudParen side="l" /></span>Pandora
                    <span class="tile tile--logo" style="--w:1.1;--h:.82"><img :src="logo" alt="Pandora in the Cloud logo"></span>
                    <span class="p"><CloudParen side="r" /></span>
                </span>
                <span class="ln right cb-rise" style="--i:2">
                    <span class="tile hide-sm" style="--w:.6;--h:.66"><img :src="glass_candy" alt=""></span>
                    <span class="tile hide-sm" style="--w:.5;--h:.5"><img :src="glass_fish" alt=""></span>
                    <span class="p"><CloudParen side="l" /></span>in the Cloud<span class="p"><CloudParen side="r" /></span>
                </span>
            </h1>

            <p class="about-desc cb-rise" style="--i:3">
                Pandora in the Cloud
                <br>✦ Curated with intention. Lived in with love.
            </p>
        </section>

        <!-- 關於 -->
        <section class="about-rows">
            <article class="about-row cb-rise" style="--i:4">
                <div class="k">
                    <span class="no"><CloudParen side="l" />01<CloudParen side="r" /></span>
                    <h2>About US</h2>
                </div>
                <p>
                    嗨，我們是 Pandora in the Cloud ☁️🎁
                    <br>古老神話說，那個盒子裡裝著所有人類的苦與福。而我相信真正的工藝品，也有同樣的重量。
                    <br>它裝著一個工匠的時間、一種瀕臨失傳的技藝、一塊泥土或一根纖維的前世今生。
                </p>
            </article>

            <article class="about-row">
                <div class="k">
                    <span class="no"><CloudParen side="l" />02<CloudParen side="r" /></span>
                    <h2>About Me</h2>
                </div>
                <div class="about-me">
                    <p>
                        嗨，我是SKY ☁️ 這個網站的製作者
                        <br>一直以來，都很欣賞著那些在一個領域持續耕耘的人們，那種廢寢忘食卻快樂地散發能量的樣子，令我著迷。
                        <br>因此我製作了這樣一個觀看的地方，觀看那些用雙手說話的人，觀看那些在日常器物裡藏著宇宙的作品，也想把這樣的美分享給你。
                    </p>
                    <figure class="about-me__img">
                        <img :src="glass_black" alt="">
                    </figure>
                </div>
            </article>

            <article class="about-row">
                <div class="k">
                    <span class="no"><CloudParen side="l" />03<CloudParen side="r" /></span>
                    <h2>About source</h2>
                </div>
                <div>
                    <p>
                        影像版權屬原創者所有。本站透過Official Instagram Embedding 嵌入，純屬非營利分享，若需調整或移除，請隨時聯繫。
                    </p>
                    <!-- 表格 -->
                    <div class="about-table">
                        <DataTable @select="(row) => console.log('選到', row)" />
                    </div>
                </div>
            </article>

            <article class="about-row">
                <div class="k">
                    <span class="no"><CloudParen side="l" />04<CloudParen side="r" /></span>
                    <h2>Contact</h2>
                </div>
                <dl class="cb-dl about-info">
                    <dt>地點</dt>
                    <dd>Taichung, Taiwan</dd>
                    <dt>聯繫</dt>
                    <dd><a href="mailto:your@email.com" class="info-link">skyhuschi@email.com</a></dd>
                </dl>
            </article>
        </section>

    </main>
</template>

<style scoped>
/* ===== Hero ===== */
.about-hero {
    padding-bottom: clamp(48px, 8vw, 120px);
    border-bottom: 1px solid var(--line);
}

.about-type {
    font-size: clamp(48px, 9.6vw, 136px);
    font-weight: 300;
    letter-spacing: -0.035em;
    line-height: .98;
    margin: 0;
    display: flex;
    flex-direction: column;
    gap: .06em;
}

.about-type .ln {
    display: flex;
    align-items: center;
    gap: .12em;
    white-space: nowrap;
}

.about-type .ln.right {
    justify-content: flex-end;
}

.about-type .p {
    font-weight: 200;
}

/* 圖片磚：尺寸跟字級連動；hover 只在框內放大，不會蓋到字 */
.tile {
    display: inline-block;
    flex: none;
    width: calc(var(--w) * 1em);
    height: calc(var(--h) * 1em);
    overflow: hidden;
    background: var(--soft);
}

.tile img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    transition: transform .8s cubic-bezier(.2, .7, .1, 1);
}

.tile:hover img {
    transform: scale(1.1);
}

/* 標誌磚：完整顯示雲朵括號，不裁切 */
.tile--logo {
    background: var(--soft);
}

.tile--logo img {
    object-fit: contain;
    padding: .1em;
}

.about-desc {
    margin: clamp(24px, 3vw, 40px) 0 0;
    font-size: clamp(17px, 1.6vw, 22px);
    line-height: 1.7;
    max-width: 28em;
}

/* ===== 段落列 ===== */
.about-row {
    display: grid;
    grid-template-columns: minmax(0, 4fr) minmax(0, 8fr);
    gap: 1rem 3rem;
    padding: clamp(40px, 6vw, 80px) 0;
    border-bottom: 1px solid var(--line);
}

.about-row .k {
    display: flex;
    flex-direction: column;
    gap: .4rem;
}

.about-row .no {
    font-size: 14px;
    color: var(--mute);
}

.about-row h2 {
    font-size: clamp(28px, 3.4vw, 48px);
    font-weight: 300;
    letter-spacing: -0.02em;
    margin: 0;
}

.about-row p {
    font-size: clamp(16px, 1.3vw, 19px);
    line-height: 2;
    margin: 0;
    color: #2a2a2a;
}

.about-me {
    display: grid;
    grid-template-columns: minmax(0, 1fr) 220px;
    gap: 2.5rem;
    align-items: start;
}

.about-me__img {
    margin: 0;
    aspect-ratio: 4 / 5;
    overflow: hidden;
    background: var(--soft);
}

.about-me__img img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    filter: grayscale(1);
    transition: filter .7s, transform 1s cubic-bezier(.2, .7, .1, 1);
}

.about-me__img:hover img {
    filter: none;
    transform: scale(1.05);
}

/* 表格（只改外觀） */
.about-table {
    margin-top: 2rem;
    overflow-x: auto;
}

.about-table :deep(.table) {
    --bs-table-bg: transparent;
    margin: 0;
    font-size: 15px;
    min-width: 520px;
}

.about-table :deep(th) {
    font-weight: 400;
    color: var(--mute);
    font-size: 13px;
}

.about-table :deep(td),
.about-table :deep(th) {
    padding: 14px 8px 14px 0;
    border-color: var(--line);
}

.about-table :deep(input[type="checkbox"]) {
    accent-color: #141414;
}

.about-info {
    align-self: start;
}

.info-link {
    color: var(--ink);
    text-decoration: none;
    border-bottom: 1px solid currentColor;
    transition: color .3s;
}

.info-link:hover {
    color: var(--accent);
}

/* ===== 響應式 ===== */
@media (max-width: 767px) {
    .about-type {
        font-size: 11vw;
    }

    .hide-sm {
        display: none;
    }

    .about-row {
        grid-template-columns: minmax(0, 1fr);
    }

    .about-me {
        grid-template-columns: 1fr;
    }

    .about-me__img {
        max-width: 240px;
    }
}
</style>
