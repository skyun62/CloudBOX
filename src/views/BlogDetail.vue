<script setup>
import { computed, ref, onMounted, onBeforeUnmount } from 'vue'
import { useRoute } from 'vue-router'
import LikeButton from '@/components/LikeButton.vue'
import articles from '@/data/blogArticles.json'

const route = useRoute()

const article = computed(() => {
    const id = Number(route.params.id)
    return articles.find(a => a.id === id) || null
})

const relatedArticles = computed(() => {
    if (!article.value) return []
    return article.value.relatedArticles
        .map(id => articles.find(a => a.id === id))
        .filter(Boolean)
})

const headings = computed(() =>
    article.value?.content.filter(b => b.type === 'heading').map(b => b.text) || []
)

// 閱讀進度條
const progress = ref(0)
function onScroll() {
    const h = document.documentElement
    const max = h.scrollHeight - h.clientHeight
    progress.value = max > 0 ? Math.min(1, h.scrollTop / max) : 0
}
onMounted(() => {
    window.addEventListener('scroll', onScroll, { passive: true })
    onScroll()
})
onBeforeUnmount(() => window.removeEventListener('scroll', onScroll))
</script>

<template>
    <div v-if="!article" class="cb-page not-found">
        <p>找不到這篇文章。</p>
        <router-link to="/" class="cb-btn--ghost">← 回到首頁</router-link>
    </div>

    <article v-else class="cb-page post">
        <div class="read-bar" :style="{ transform: `scaleX(${progress})` }" aria-hidden="true"></div>

        <!-- 標題 -->
        <header class="post-head">
            <p class="cb-eyebrow cb-rise">
                <span class="cat cp-wrap"><CloudText :text="article.category" /></span>
                <span>{{ article.date }}</span>
                <span>· {{ article.readTime }}</span>
            </p>
            <h1 class="post-title cb-rise" style="--i:1"><CloudText :text="article.title" /></h1>
            <p class="post-sub cb-rise" style="--i:2"><CloudText :text="article.subtitle" /></p>
        </header>

        <figure class="post-cover cb-rise" style="--i:3">
            <img :src="article.coverImg" :alt="article.title" />
        </figure>

        <!-- 主內容 -->
        <div class="post-grid">

            <!-- Sidebar -->
            <aside class="post-side">
                <div class="side-sticky">
                    <!-- 目錄 -->
                    <div class="side-block">
                        <div class="side-label">本文目錄</div>
                        <ol class="toc">
                            <li v-for="(h, idx) in headings" :key="idx"><span class="no"><CloudParen side="l" />0{{ idx + 1 }}<CloudParen side="r" /></span> <CloudText :text="h" /></li>
                        </ol>
                    </div>

                    <!-- 工藝家卡片 -->
                    <div class="side-block">
                        <div class="side-label">關於工藝家</div>
                        <div class="maker">
                            <img :src="article.craftsman.avatar" :alt="article.craftsman.name" />
                            <div>
                                <div class="maker-name"><CloudText :text="article.craftsman.name" /></div>
                                <a :href="article.craftsman.ig" target="_blank">{{ article.craftsman.igHandle }}</a>
                            </div>
                        </div>
                        <router-link :to="`/craftsman/${article.craftsman.id}`" class="cb-btn--ghost side-btn">
                            查看完整介紹 →
                        </router-link>
                    </div>
                </div>
            </aside>

            <!-- 文章主體 -->
            <div class="post-main">

                <!-- 工藝家列 -->
                <div class="byline">
                    <img :src="article.craftsman.avatar" :alt="article.craftsman.name" />
                    <div>
                        <div class="maker-name"><CloudText :text="article.craftsman.name" /></div>
                        <a :href="article.craftsman.ig" target="_blank">{{ article.craftsman.igHandle }} ↗</a>
                    </div>
                    <div class="ms-auto">
                        <LikeButton />
                    </div>
                </div>

                <!-- 內容區塊 -->
                <div class="article-body">
                    <template v-for="(block, i) in article.content" :key="i">
                        <p v-if="block.type === 'paragraph'"><CloudText :text="block.text" /></p>

                        <blockquote v-else-if="block.type === 'quote'">
                            <p class="cp-wrap"><CloudText :text="block.text" /></p>
                            <cite>— <CloudText :text="block.author" /></cite>
                        </blockquote>

                        <h2 v-else-if="block.type === 'heading'"><CloudText :text="block.text" /></h2>

                        <figure v-else-if="block.type === 'image'">
                            <img :src="block.src" :alt="block.caption" loading="lazy" />
                            <figcaption><CloudText :text="block.caption" /></figcaption>
                        </figure>
                    </template>
                </div>

                <!-- Tags -->
                <div class="tags">
                    <span v-for="tag in article.tags" :key="tag"># <CloudText :text="tag" /></span>
                </div>

                <!-- 外部連結 -->
                <div class="links">
                    <div class="side-label">延伸閱讀 &amp; 相關連結</div>
                    <ul>
                        <li v-for="(link, idx) in article.externalLinks" :key="idx">
                            <a :href="link.url" target="_blank" rel="noopener noreferrer">
                                <span><CloudText :text="link.label" /></span><span class="arr">↗</span>
                            </a>
                        </li>
                    </ul>
                </div>
            </div>
        </div>

        <!-- 相關文章 -->
        <section class="related">
            <div class="related-head">
                <h2 class="cb-h cp-wrap cp-400">你可能也會喜歡</h2>
                <p>每一件工藝，都有自己的故事。</p>
            </div>
            <div class="related-grid">
                <router-link v-for="rel in relatedArticles" :key="rel.id" :to="`/blog/${rel.id}`" class="rel">
                    <div class="rel-img"><img :src="rel.coverImg" :alt="rel.title" loading="lazy" /></div>
                    <span class="rel-cat"><CloudText :text="rel.category" /></span>
                    <p><CloudText :text="rel.title" /></p>
                </router-link>
            </div>
        </section>

        <div class="post-back">
            <router-link to="/" class="cb-btn--ghost">← 返回首頁</router-link>
        </div>
    </article>
</template>

<style scoped>
/* 閱讀進度 */
.read-bar {
    position: fixed;
    left: 0;
    right: 0;
    top: 0;
    height: 3px;
    background: #141414;
    transform-origin: left;
    z-index: 2000;
    pointer-events: none;
}

.not-found {
    text-align: center;
}

.not-found p {
    color: var(--mute);
    margin-bottom: 1.5rem;
}

/* 標題區 */
.post-head {
    max-width: 1040px;
}

.cat {
    color: var(--ink);
}


.post-title {
    font-size: clamp(32px, 5.2vw, 80px);
    font-weight: 300;
    line-height: 1.12;
    letter-spacing: -0.02em;
    margin: 0 0 1.2rem;
}

.post-sub {
    font-size: clamp(17px, 1.6vw, 22px);
    color: var(--mute);
    line-height: 1.7;
    max-width: 36em;
    margin: 0;
}

.post-cover {
    margin: clamp(32px, 5vw, 64px) 0 0;
    aspect-ratio: 2 / 1;
    overflow: hidden;
    background: var(--soft);
}

.post-cover img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
}

/* 版面：左側欄 + 文章 */
.post-grid {
    display: grid;
    grid-template-columns: 260px minmax(0, 680px);
    justify-content: space-between;
    gap: clamp(32px, 6vw, 96px);
    padding-top: clamp(40px, 6vw, 80px);
}

.side-sticky {
    position: sticky;
    top: 96px;
    display: flex;
    flex-direction: column;
    gap: 40px;
}

.side-label {
    font-size: 13px;
    color: var(--mute);
    margin-bottom: 12px;
}

.toc {
    list-style: none;
    margin: 0;
    padding: 0;
    counter-reset: toc;
}

.toc li {
    counter-increment: toc;
    font-size: 15px;
    line-height: 1.5;
    padding: 10px 0;
    border-top: 1px solid var(--line);
}

.toc .no {
    color: var(--mute);
    font-size: 12px;
}

.maker {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 16px;
}

.maker img,
.byline img {
    width: 48px;
    height: 48px;
    border-radius: 50%;
    object-fit: cover;
    background: var(--soft);
}

.maker-name {
    font-size: 15px;
    font-weight: 500;
}

.maker a,
.byline a {
    font-size: 13px;
    color: var(--mute);
    text-decoration: none;
}

.maker a:hover,
.byline a:hover {
    color: var(--accent);
}

.side-btn {
    width: 100%;
    font-size: 14px;
}

.byline {
    display: flex;
    align-items: center;
    gap: 14px;
    padding-bottom: 28px;
    margin-bottom: 40px;
    border-bottom: 1px solid var(--line);
}

/* 內文 */
.article-body p {
    font-size: 17px;
    line-height: 2.05;
    color: #222;
    margin: 0 0 1.8rem;
}

.article-body>p:first-child::first-letter {
    font-size: 3.6em;
    font-weight: 300;
    float: left;
    line-height: .9;
    margin: 6px 10px 0 0;
}

.article-body h2 {
    font-size: clamp(22px, 2.2vw, 30px);
    font-weight: 400;
    margin: 3.2rem 0 1.2rem;
    letter-spacing: -0.01em;
}

.article-body blockquote {
    margin: 3rem 0;
    padding: 0;
    position: relative;
}

.article-body blockquote p {
    font-size: clamp(20px, 2vw, 26px);
    line-height: 1.7;
    font-weight: 300;
    margin: 0 0 .8rem;
}


.article-body cite {
    font-style: normal;
    font-size: 14px;
    color: var(--mute);
}

.article-body figure {
    margin: 3rem 0;
}

.article-body figure img {
    width: 100%;
    max-height: 460px;
    object-fit: cover;
    display: block;
    background: var(--soft);
}

.article-body figcaption {
    margin-top: 10px;
    font-size: 13px;
    color: var(--mute);
}

.tags {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    padding-top: 32px;
    margin-top: 16px;
    border-top: 1px solid var(--line);
}

.tags span {
    font-size: 13px;
    padding: 6px 14px;
    border: 1px solid var(--line);
    border-radius: 999px;
}

.links {
    margin-top: 48px;
}

.links ul {
    list-style: none;
    margin: 0;
    padding: 0;
}

.links a {
    display: flex;
    justify-content: space-between;
    gap: 1rem;
    padding: 16px 0;
    border-top: 1px solid var(--line);
    color: var(--ink);
    text-decoration: none;
    font-size: 16px;
    transition: padding .4s cubic-bezier(.2, .7, .1, 1), color .3s;
}

.links li:last-child a {
    border-bottom: 1px solid var(--line);
}

.links a:hover {
    padding-left: 10px;
    color: var(--accent);
}

/* 相關文章 */
.related {
    margin-top: clamp(64px, 9vw, 128px);
    padding-top: clamp(40px, 5vw, 64px);
    border-top: 1px solid var(--line);
}

.related-head {
    display: flex;
    flex-wrap: wrap;
    align-items: baseline;
    gap: .5rem 2rem;
    margin-bottom: 2rem;
}

.related-head .cb-h {
    margin: 0;
}

.related-head p {
    margin: 0;
    color: var(--mute);
}

.related-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: clamp(16px, 2vw, 32px);
}

.rel {
    color: var(--ink);
    text-decoration: none;
}

.rel-img {
    aspect-ratio: 4 / 3;
    overflow: hidden;
    background: var(--soft);
    margin-bottom: 12px;
}

.rel-img img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    filter: grayscale(1);
    transition: filter .7s, transform 1s cubic-bezier(.2, .7, .1, 1);
}

.rel:hover .rel-img img {
    filter: none;
    transform: scale(1.05);
}

.rel-cat {
    font-size: 13px;
    color: var(--mute);
}

.rel p {
    font-size: 17px;
    font-weight: 500;
    line-height: 1.5;
    margin: 4px 0 0;
}

.post-back {
    display: flex;
    justify-content: flex-end;
    margin-top: 48px;
}

/* 響應式 */
@media (max-width: 991px) {
    .post-grid {
        grid-template-columns: 1fr;
    }

    .post-side {
        order: 2;
    }

    .side-sticky {
        position: static;
    }

    .related-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

@media (max-width: 575px) {
    .post-cover {
        aspect-ratio: 4 / 3;
    }

    .related-grid {
        grid-template-columns: 1fr;
    }
}
</style>
