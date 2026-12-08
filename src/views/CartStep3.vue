<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import CartProgress from '@/components/CartProgress.vue'
import CartSummary from '@/components/CartSummary.vue'

const router = useRouter()

const cart = ref(JSON.parse(localStorage.getItem('cart')) || [])

// 寄送資料表單
const form = ref({
    name: '',
    phone: '',
    email: '',
    city: '',
    zipcode: '',
    address: '',
})

function goNext() {
    // 將寄送資料存入 localStorage，供第 4 步顯示
    const orderInfo = JSON.parse(localStorage.getItem('orderInfo')) || {}
    orderInfo.receiver = { ...form.value }
    localStorage.setItem('orderInfo', JSON.stringify(orderInfo))
    router.push('/cart/step4')
}
</script>

<template>
    <main class="cb-page">
        <header class="cb-rise">
            <p class="cb-eyebrow"><span><CloudParen side="l" />Cart<CloudParen side="r" /></span><span>合作提案</span></p>
            <h1 class="cb-title cp-300"><span class="p"><CloudParen side="l" /></span>寄送資料<span class="p"><CloudParen side="r" /></span></h1>
            <CartProgress :currentStep="3" />
        </header>

        <div class="cb-cart" style="margin-top: clamp(32px, 5vw, 64px);">
            <!-- 寄送資料 -->
            <section class="cb-rise" style="--i:1">
                <h2 class="cb-h cp-wrap cp-400">寄送資料</h2>
                <div class="cb-fields">
                    <div class="cb-field">
                        <label for="f-name">姓名</label>
                        <input id="f-name" type="text" placeholder="姓名" v-model="form.name">
                    </div>
                    <div class="cb-field">
                        <label for="f-phone">電話</label>
                        <input id="f-phone" type="tel" placeholder="電話" v-model="form.phone">
                    </div>
                    <div class="cb-field cb-field--full">
                        <label for="f-email">Email</label>
                        <input id="f-email" type="email" placeholder="Email" v-model="form.email">
                    </div>
                    <div class="cb-field">
                        <label for="f-city">地址</label>
                        <input id="f-city" type="text" placeholder="城市" v-model="form.city">
                    </div>
                    <div class="cb-field">
                        <span class="lbl">&nbsp;</span>
                        <input type="text" placeholder="郵遞區號" v-model="form.zipcode" aria-label="郵遞區號">
                    </div>
                    <div class="cb-field cb-field--full">
                        <input type="text" placeholder="地址" v-model="form.address" aria-label="地址">
                    </div>
                </div>
            </section>

            <!-- 金額摘要 + 按鈕 -->
            <aside class="cb-cart__aside cb-rise" style="--i:2">
                <CartSummary :cart="cart" />
                <div class="cb-cart__actions">
                    <button class="cb-btn" @click="goNext">前往付款 →</button>
                    <RouterLink to="/cart/step2" class="cb-btn--ghost">← 上一頁</RouterLink>
                </div>
            </aside>
        </div>
    </main>
</template>
