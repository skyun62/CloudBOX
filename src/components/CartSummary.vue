<script setup>
// 接收 cart 陣列，自動計算總計
const props = defineProps({
    cart: {
        type: Array,
        default: () => []
    },
    shippingFee: {
        type: Number,
        default: 60
    }
})

import { computed } from 'vue'

// 價格若不是數字（例如「電洽」），金額欄改顯示「電洽」而不是 NaN
const hasQuote = computed(() => props.cart.some(item => typeof item.price !== 'number'))

const totalQty = computed(() =>
    props.cart.reduce((sum, item) => sum + (item.quantity || 1), 0)
)
const subTotal = computed(() =>
    props.cart.reduce((sum, item) => sum + item.price * (item.quantity || 1), 0)
)
const grandTotal = computed(() =>
    props.cart.length ? subTotal.value + props.shippingFee : 0
)
</script>

<template>
    <section class="cb-sum">
        <div class="r">
            <span>數量：</span>
            <span>{{ totalQty }}</span>
        </div>
        <div class="r">
            <span>小計：</span>
            <span>{{ hasQuote ? '電洽' : '$' + subTotal }}</span>
        </div>
        <div class="r">
            <span>運費：</span>
            <span>${{ shippingFee }}</span>
        </div>
        <div class="r total">
            <span>總計：</span>
            <span>{{ hasQuote ? '電洽' : '$' + grandTotal }}</span>
        </div>
    </section>
</template>

<style scoped>
.cb-sum {
    font-size: 15px;
}

.r {
    display: flex;
    justify-content: space-between;
    gap: 1rem;
    padding: 10px 0;
    border-bottom: 1px solid rgba(20, 20, 20, .1);
}

.r span:first-child {
    color: #6e6e6a;
}

.total {
    border-bottom: 0;
    padding-top: 18px;
    font-size: 22px;
    font-weight: 500;
}

.total span:first-child {
    color: #141414;
}
</style>
