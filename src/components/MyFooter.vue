<script setup></script>

<template>
    <footer class="footer-wrap">
        <div class="footer-main">
            <div class="footer-grid">

                <!-- 品牌欄 -->
                <div>
                    <div class="footer-brand-name">Pandora in the Cloud</div>
                    <p class="footer-brand-tagline">
                        只是一個純粹因為喜歡<br>
                        而凝視的人，<br>
                        把這份欣賞分享給你。
                    </p>
                    <div class="footer-social">
                        <a href="https://www.instagram.com/" target="_blank" aria-label="Instagram">
                            <i class="bi bi-instagram"></i>
                        </a>
                        <a href="https://www.facebook.com/" target="_blank" aria-label="Facebook">
                            <i class="fa-brands fa-facebook-f"></i>
                        </a>
                        <a href="https://twitter.com/" target="_blank" aria-label="Twitter">
                            <i class="bi bi-twitter-x"></i>
                        </a>
                    </div>
                </div>

                <!-- 探索 -->
                <div>
                    <div class="footer-col-title">探索</div>
                    <ul class="footer-links">
                        <li><router-link to="/craftsman/1">工藝家介紹</router-link></li>
                        <li><router-link to="/photo">作品圖輯</router-link></li>
                    </ul>
                </div>

                <!-- 關於 -->
                <div>
                    <div class="footer-col-title">關於</div>
                    <ul class="footer-links">
                        <li><a href="#">我們的故事</a></li>
                        <li><a href="#">合作提案</a></li>
                    </ul>
                </div>

                <!-- 訂閱 -->
                <div>
                    <div class="footer-col-title">訂閱電子報</div>
                    <p class="footer-subscribe-desc">不定期寄出工藝故事與展覽資訊</p>
                    <div class="footer-subscribe-form">
                        <input type="email" placeholder="your@email.com" />
                        <button type="button">送出</button>
                    </div>
                </div>

            </div>
        </div>

        <hr class="footer-divider" />

        <div class="footer-wordmark cp-300" aria-hidden="true">
            <span><CloudParen side="l" /></span>Pandora in the Cloud<span><CloudParen side="r" /></span>
        </div>

        <div class="footer-bottom">
            <div class="footer-copy-wrap">
                <span class="footer-copy">© 2026 skyun_62 · Pandora in the Cloud</span>
                <p class="footer-note">本網站的文字介紹參考真實故事改編，不代表工藝家本人或相關單位的立場。</p>
            </div>
            <div class="footer-bottom-links">
                <a>隱私政策</a>
                <a>使用條款</a>
            </div>
        </div>
    </footer>
</template>

<style scoped>
.footer-wrap {
    font-family: inherit;
    background: #141414;
    color: #fff;
}

.footer-wordmark {
    background: #141414;
    color: #fff;
    font-size: clamp(26px, 6.6vw, 124px);
    font-weight: 300;
    letter-spacing: -0.03em;
    line-height: 1;
    text-align: center;
    white-space: nowrap;
    padding: 2rem .5em 1.5rem;
    overflow: hidden;
}

.footer-wordmark span {
    font-weight: 200;
    display: inline-block;
    transition: transform .6s cubic-bezier(.2, .7, .1, 1);
}

.footer-wrap:hover .footer-wordmark span:first-child {
    transform: translateX(-.12em);
}

.footer-wrap:hover .footer-wordmark span:last-child {
    transform: translateX(.12em);
}

.footer-main {
    background: #141414;
    padding: 3rem 2rem 2rem;
    border-top: 0.5px solid rgba(255,255,255,.14);
}

.footer-grid {
    display: grid;
    grid-template-columns: 1.6fr 1fr 1fr 1fr;
    gap: 2rem;
    max-width: 960px;
    margin: 0 auto;
}

.footer-brand-name {
    font-size: 20px;
    font-weight: 500;
    color: #ffffff;
    letter-spacing: 0.08em;
    margin-bottom: 6px;
}

.footer-brand-tagline {
    font-size: 12px;
    color: rgba(255,255,255,.6);
    line-height: 1.8;
    margin-bottom: 1.2rem;
}

.footer-social {
    display: flex;
    gap: 10px;
}

.footer-social a {
    width: 30px;
    height: 30px;
    border-radius: 50%;
    border: 0.5px solid rgba(255,255,255,.3);
    display: flex;
    align-items: center;
    justify-content: center;
    text-decoration: none;
    color: rgba(255,255,255,.6);
    font-size: 12px;
    transition: border-color 0.2s, color 0.2s;
}

.footer-social a:hover {
    border-color: #ba9393;
    color: #ba9393;
}

.footer-col-title {
    font-size: 11px;
    font-weight: 500;
    letter-spacing: 0.15em;
    color: #ba9393;
    margin-bottom: 1rem;
    text-transform: uppercase;
}

.footer-links {
    list-style: none;
    padding: 0;
    margin: 0;
}

.footer-links li {
    margin-bottom: 8px;
}

.footer-links a {
    font-size: 15px;
    color: rgba(255,255,255,.75);
    text-decoration: none;
    transition: color 0.2s;
}

.footer-links a:hover {
    color: #ffffff;
}

.footer-subscribe-desc {
    font-size: 12px;
    color: rgba(255,255,255,.6);
    line-height: 1.7;
    margin-bottom: 10px;
}

.footer-subscribe-form {
    display: flex;
    border: 0.5px solid rgba(255,255,255,.3);
    border-radius: 999px;
    overflow: hidden;
    max-width: 240px;
}

.footer-subscribe-form input {
    border: none;
    background: transparent;
    padding: 7px 10px;
    font-size: 12px;
    color: #ffffff;
    flex: 1;
    outline: none;
    min-width: 0;
}

.footer-subscribe-form button {
    background: #ffffff;
    border: none;
    padding: 7px 12px;
    font-size: 11px;
    color: #141414;
    cursor: pointer;
    letter-spacing: 0.05em;
    transition: background 0.2s;
}

.footer-subscribe-form button:hover {
    background: #ba9393;
    color: #fff;
}

.footer-divider {
    border: none;
    border-top: 0.5px solid rgba(255,255,255,.14);
    margin: 0;
}

.footer-bottom {
    background: #141414;
    padding: 0.9rem 2rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.footer-copy {
    font-size: 12px;
    color: rgba(255,255,255,.5);
}

.footer-copy-wrap {
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.footer-note {
    margin: 0;
    font-size: 12px;
    line-height: 1.6;
    color: rgba(255, 255, 255, .5);
    max-width: 40em;
}

.footer-bottom-links {
    display: flex;
    gap: 16px;
}

.footer-bottom-links a {
    font-size: 12px;
    color: rgba(255,255,255,.5);
    text-decoration: none;
    transition: color 0.2s;
}

.footer-bottom-links a:hover {
    color: #ba9393;
}

/* 手機版 */
@media (max-width: 768px) {
    .footer-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 1.5rem;
    }

    .footer-main {
        padding-left: 1.25rem;
        padding-right: 1.25rem;
    }

    .footer-subscribe-form {
        max-width: 100%;
    }

    .footer-bottom {
        flex-direction: column;
        gap: 8px;
        text-align: center;
    }
}
</style>