<script setup>
import { RouterView, RouterLink } from 'vue-router';
import MyNav from './components/MyNav.vue';
import MyFooter from './components/MyFooter.vue';
</script>

<template>
  <MyNav></MyNav>
  <main class="content">
    <RouterView />
  </main>
  <MyFooter />
</template>

<style>
/* 引入字體已在 index.html 處理
   全站字體：宙黑體 Zev Hei TC（N 版，main.js 引入），白底 */

:root:root {
  --cb-bg: #ffffff;
  --cb-ink: #141414;
  --cb-accent: #ba9393;
  --bs-font-sans-serif: 'ZevHeiTC-N Web', 'PingFang TC', 'Microsoft JhengHei', sans-serif;
  --bs-body-font-family: 'ZevHeiTC-N Web', 'PingFang TC', 'Microsoft JhengHei', sans-serif;
  --bs-body-font-weight: 300;
  --bs-body-bg: #ffffff;
  --bs-body-color: #141414;
}

html,
html body {
  background: var(--cb-bg);
  color: var(--cb-ink);
}

body,
p,
span,
li,
a,
button,
input,
label {
  font-family: 'ZevHeiTC-N Web', 'PingFang TC', 'Microsoft JhengHei', sans-serif;
  font-weight: 300;
}

h1,
h2,
h3,
h4,
h5,
h6,
.display-1,
.display-2,
.display-3,
.fs-2,
.fs-4,
.fs-5 {
  font-family: 'ZevHeiTC-N Web', 'PingFang TC', 'Microsoft JhengHei', sans-serif;
  font-weight: 400;
  letter-spacing: -0.01em;
}

::selection {
  background: var(--cb-ink);
  color: #fff;
}

</style>
