<script setup>
const props = defineProps({
    currentStep: { type: Number, default: 1 }
})

const steps = ['確認', '付款與運送', '填寫資料', '完成訂單']
</script>

<template>
    <ol class="cb-steps" :style="{ '--done': (currentStep - 1) / (steps.length - 1) }">
        <li v-for="(label, index) in steps" :key="index" :class="{
            done: index + 1 < currentStep,
            now: index + 1 === currentStep
        }" :aria-current="index + 1 === currentStep ? 'step' : null">
            <span class="no"><CloudParen side="l" />{{ String(index + 1).padStart(2, '0') }}<CloudParen side="r" /></span>
            <span class="lb">{{ label }}</span>
        </li>
    </ol>
</template>

<style scoped>
.cb-steps {
    --done: 0;
    position: relative;
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    list-style: none;
    margin: 0;
    padding: 0 0 18px;
}

/* 底線：整條灰線 + 已完成的黑線（進場時長出來） */
.cb-steps::before,
.cb-steps::after {
    content: '';
    position: absolute;
    left: 0;
    bottom: 0;
    height: 2px;
}

.cb-steps::before {
    right: 0;
    background: rgba(20, 20, 20, .1);
}

.cb-steps::after {
    width: calc((var(--done) * 75% + 25%));
    background: #141414;
    animation: grow 1s cubic-bezier(.2, .7, .1, 1) both;
    transform-origin: left;
}

@keyframes grow {
    from {
        transform: scaleX(0);
    }
}

li {
    display: flex;
    flex-direction: column;
    gap: 4px;
    color: #a8a8a3;
    transition: color .3s;
    min-width: 0;
}

.no {
    font-size: 13px;
}

.lb {
    font-size: clamp(14px, 1.4vw, 18px);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

li.done,
li.now {
    color: #141414;
}

li.now .lb {
    font-weight: 500;
}

li.done .no::after {
    content: ' ✓';
}

@media (max-width: 480px) {
    .lb {
        white-space: normal;
        font-size: 13px;
        line-height: 1.3;
    }
}

@media (prefers-reduced-motion: reduce) {
    .cb-steps::after {
        animation: none;
    }
}
</style>
