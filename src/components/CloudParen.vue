<script setup>
/**
 * 雲朵括號（單一個）
 * 用法：<CloudParen side="l" />  <CloudParen side="r" />
 * 樣式與 SVG 在 src/assets/css/cloud-paren.css；
 * 線條粗細跟著外層容器的 .cp-200 / .cp-300(預設) / .cp-450 … 類別。
 */
defineProps({
    side: { type: String, default: 'l', validator: v => v === 'l' || v === 'r' },
})
</script>

<template>
    <span class="cp" :class="side === 'l' ? 'cp--l' : 'cp--r'"><span class="cp-sr">{{ side === 'l' ? '(' : ')'
            }}</span></span>
</template>
