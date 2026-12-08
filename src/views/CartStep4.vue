<script setup>
import { ref, computed } from 'vue'
import CartProgress from '@/components/CartProgress.vue'
import CartSummary from '@/components/CartSummary.vue'

// 讀取購物車 & 訂單資訊
const cart = ref(JSON.parse(localStorage.getItem('cart')) || [])
const orderInfo = ref(JSON.parse(localStorage.getItem('orderInfo')) || {})
const receiver = computed(() => orderInfo.value.receiver || {})

// 確認完成後清空購物車（可依需求決定是否在這裡清）
// localStorage.removeItem('cart')
// localStorage.removeItem('orderInfo')

// 價格若不是數字（例如「電洽」）就直接顯示文字，避免出現 NaN
function lineTotal(item) {
    return typeof item.price === 'number' ? '$' + item.price * (item.quantity || 1) : item.price
}
import { cartItemImg, onCartImgError } from '@/data/cartImage.js'
</script>

<template>
    <main class="cb-page">
        <header class="cb-rise">
            <p class="cb-eyebrow"><span><CloudParen side="l" />Cart<CloudParen side="r" /></span><span>合作提案</span></p>
            <h1 class="cb-title cp-300"><span class="p"><CloudParen side="l" /></span>訂單成立 🎉<span class="p"><CloudParen side="r" /></span></h1>
            <CartProgress :currentStep="4" />
        </header>

        <div class="cb-cart" style="margin-top: clamp(32px, 5vw, 64px);">
            <div class="cb-rise" style="--i:1">
                <!-- 訂單明細 -->
                <section>
                    <h2 class="cb-h cp-wrap cp-400">訂單明細</h2>
                    <div v-for="(item, index) in cart" :key="index" class="cb-item cb-item--static">
                        <img :src="cartItemImg(item)" class="cb-item__img" :alt="item.smallTitle" @error="onCartImgError">
                        <div class="cb-item__info">
                            <h3 class="cb-item__name"><CloudText :text="item.smallTitle" /></h3>
                            <p class="cb-item__desc"><CloudText :text="item.description" /></p>
                        </div>
                        <div class="cb-item__qty">x {{ item.quantity || 1 }}</div>
                        <div class="cb-item__price">{{ lineTotal(item) }}</div>
                    </div>
                </section>

                <hr class="cb-rule">

                <!-- 寄送資料 -->
                <section>
                    <h2 class="cb-h cp-wrap cp-400">寄送資料</h2>
                    <dl class="cb-dl">
                        <dt>姓名</dt>
                        <dd>{{ receiver.name || '—' }}</dd>
                        <dt>電話</dt>
                        <dd>{{ receiver.phone || '—' }}</dd>
                        <dt>Email</dt>
                        <dd>{{ receiver.email || '—' }}</dd>
                        <dt>地址</dt>
                        <dd>{{ receiver.city }}{{ receiver.zipcode }} {{ receiver.address }}</dd>
                    </dl>
                </section>
            </div>

            <!-- 金額摘要 + 按鈕 -->
            <aside class="cb-cart__aside cb-rise" style="--i:2">
                <CartSummary :cart="cart" />
                <div class="cb-cart__actions">
                    <RouterLink to="/" class="cb-btn">返回首頁</RouterLink>
                    <RouterLink to="/cart/step3" class="cb-btn--ghost">← 上一頁</RouterLink>
                </div>
            </aside>
        </div>
    </main>
</template>
