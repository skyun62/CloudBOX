<script setup>
/**
 * 把一段文字裡的括號 ( ) 與全形（ ）換成雲朵括號。
 * 用法：<CloudText :text="article.title" />
 * - 只處理成對、且括號內有文字或數字的情況；
 *   顏文字如 (❁´◡`❁)、╰(*°▽°*)╯ 的括號是臉的一部分，會保留原樣。
 * - 左括號與後一個字、右括號與前一個字綁在一起，不會被拆到不同行。
 */
import { computed } from 'vue'
import CloudParen from './CloudParen.vue'

const props = defineProps({
    text: { type: [String, Number], default: '' },
})

const PAIR = /[(（]([^()（）]*)[)）]/g
const HAS_WORD = /[\p{L}\p{N}]/u

const parts = computed(() => {
    const s = String(props.text ?? '')
    const out = []
    let last = 0
    for (const m of s.matchAll(PAIR)) {
        const inner = m[1]
        if (!HAS_WORD.test(inner)) continue // 顏文字等：保留原樣
        if (m.index > last) out.push({ t: s.slice(last, m.index) })
        const chars = [...inner]
        if (chars.length <= 1) {
            out.push({ open: true, close: true, t: inner })
        } else {
            out.push({ open: true, t: chars[0] })
            if (chars.length > 2) out.push({ t: chars.slice(1, -1).join('') })
            out.push({ close: true, t: chars[chars.length - 1] })
        }
        last = m.index + m[0].length
    }
    if (last < s.length) out.push({ t: s.slice(last) })
    return out
})
</script>

<template>
    <span class="ct"><template v-for="(p, i) in parts" :key="i"><span v-if="p.open || p.close" class="cp-nw"><CloudParen
                    v-if="p.open" side="l" />{{ p.t }}<CloudParen v-if="p.close" side="r" /></span><template
                v-else>{{ p.t }}</template></template></span>
</template>
