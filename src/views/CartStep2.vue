<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import CartProgress from '@/components/CartProgress.vue'
import CartSummary from '@/components/CartSummary.vue'

const router = useRouter()

const cart = ref(JSON.parse(localStorage.getItem('cart')) || [])

// 付款 & 運送選項
const payMethod = ref('')
const deliveryMethod = ref('')

function goNext() {
    // 將選擇存入 localStorage，供後續步驟使用
    const orderInfo = JSON.parse(localStorage.getItem('orderInfo')) || {}
    orderInfo.payMethod = payMethod.value
    orderInfo.deliveryMethod = deliveryMethod.value
    localStorage.setItem('orderInfo', JSON.stringify(orderInfo))
    router.push('/cart/step3')
}
</script>

<template>
    <main class="cb-page">
        <header class="cb-rise">
            <p class="cb-eyebrow"><span><CloudParen side="l" />Cart<CloudParen side="r" /></span><span>合作提案</span></p>
            <h1 class="cb-title cp-300"><span class="p"><CloudParen side="l" /></span>付款與運送<span class="p"><CloudParen side="r" /></span></h1>
            <CartProgress :currentStep="2" />
        </header>

        <div class="cb-cart" style="margin-top: clamp(32px, 5vw, 64px);">
            <div class="cb-rise" style="--i:1">
                <!-- 付款方式 -->
                <section>
                    <h2 class="cb-h cp-wrap cp-400">付款方式</h2>
                    <div class="cb-choices" role="radiogroup" aria-label="付款方式">
                        <label class="cb-choice">
                            <input type="radio" name="pay" id="pay1" value="home" v-model="payMethod">
                            <span class="dot"></span>宅配到府
                        </label>
                        <label class="cb-choice">
                            <input type="radio" name="pay" id="pay2" value="store" v-model="payMethod">
                            <span class="dot"></span>超商取貨
                        </label>
                        <label class="cb-choice">
                            <input type="radio" name="pay" id="pay3" value="pickup" v-model="payMethod">
                            <span class="dot"></span>現場自取
                        </label>
                    </div>
                </section>

                <hr class="cb-rule">

                <!-- 運送方式 -->
                <section>
                    <h2 class="cb-h cp-wrap cp-400">運送方式</h2>
                    <div class="cb-choices" role="radiogroup" aria-label="運送方式">
                        <label class="cb-choice">
                            <input type="radio" name="delivery" id="del1" value="blackcat" v-model="deliveryMethod">
                            <span class="dot"></span>黑貓宅配
                        </label>
                        <label class="cb-choice">
                            <input type="radio" name="delivery" id="del2" value="convenience"
                                v-model="deliveryMethod">
                            <span class="dot"></span>超商店到店
                        </label>
                    </div>
                </section>
            </div>

            <!-- 金額摘要 + 按鈕 -->
            <aside class="cb-cart__aside cb-rise" style="--i:2">
                <CartSummary :cart="cart" />
                <div class="cb-cart__actions">
                    <button class="cb-btn" @click="goNext">下一頁 →</button>
                    <RouterLink to="/cart/step1" class="cb-btn--ghost">← 上一頁</RouterLink>
                </div>
            </aside>
        </div>
    </main>
</template>
