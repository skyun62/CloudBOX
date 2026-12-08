<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import CartProgress from '@/components/CartProgress.vue'
import CartSummary from '@/components/CartSummary.vue'

const router = useRouter()

// 從 localStorage 讀取購物車
const cart = ref(JSON.parse(localStorage.getItem('cart')) || [])

// 確保每筆都有 quantity
cart.value.forEach(item => {
    if (!item.quantity) item.quantity = 1
})

function saveCart() {
    localStorage.setItem('cart', JSON.stringify(cart.value))
}

function increase(index) {
    cart.value[index].quantity++
    saveCart()
}

function decrease(index) {
    if (cart.value[index].quantity > 1) {
        cart.value[index].quantity--
        saveCart()
    }
}

function remove(index) {
    cart.value.splice(index, 1)
    saveCart()
}

function clearCart() {
    localStorage.removeItem('cart')
    cart.value = []
}

function goNext() {
    router.push('/cart/step2')
}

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
            <h1 class="cb-title cp-300"><span class="p"><CloudParen side="l" /></span>合作明細<span class="p"><CloudParen side="r" /></span></h1>
            <CartProgress :currentStep="1" />
        </header>

        <div class="cb-cart" style="margin-top: clamp(32px, 5vw, 64px);">
            <!-- 合作明細 -->
            <section class="cb-rise" style="--i:1">
                <div class="cb-cart__head">
                    <h2 class="cb-h cp-wrap cp-400">合作明細</h2>
                    <button class="cb-btn--text" @click="clearCart">清空訂單</button>
                </div>

                <p v-if="cart.length === 0" class="cb-empty">訂單是空的</p>

                <div v-for="(item, index) in cart" :key="index" class="cb-item">
                    <img :src="cartItemImg(item)" class="cb-item__img" :alt="item.smallTitle" @error="onCartImgError">
                    <div class="cb-item__info">
                        <h3 class="cb-item__name"><CloudText :text="item.smallTitle" /></h3>
                        <p class="cb-item__desc"><CloudText :text="item.description" /></p>
                    </div>
                    <div class="cb-qty">
                        <button @click="decrease(index)" aria-label="減少">−</button>
                        <input type="text" :value="item.quantity" readonly aria-label="數量">
                        <button @click="increase(index)" aria-label="增加">+</button>
                    </div>
                    <div class="cb-item__price">{{ lineTotal(item) }}</div>
                    <button class="cb-item__x" @click="remove(index)" aria-label="移除">×</button>
                </div>
            </section>

            <!-- 金額摘要 + 按鈕 -->
            <aside class="cb-cart__aside cb-rise" style="--i:2">
                <CartSummary :cart="cart" />
                <div class="cb-cart__actions">
                    <button class="cb-btn" @click="goNext">下一頁 →</button>
                    <RouterLink to="/" class="cb-btn--ghost">返回首頁</RouterLink>
                </div>
            </aside>
        </div>
    </main>
</template>
