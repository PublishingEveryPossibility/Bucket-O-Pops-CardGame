<template>
  <button class="card" :class="{revealed:card.visible,matched:card.matched}"
    :aria-label="'Card '+(index+1)+', '+(card.visible ? flavor : 'hidden')+(card.matched ? ', matched' : '')"
    :aria-disabled="card.visible" @click="$emit('select-card')">
    <span class="inner">
      <span class="back"><img :src="base+'logo.png'" alt=""></span>
      <span class="face"><img :src="base+card.value+'.png'" alt=""><b v-if="card.matched">✓</b></span>
    </span>
  </button>
</template>
<script setup>
/* global defineProps, defineEmits */
import {computed} from 'vue'
const props = defineProps({card:{type:Object,required:true},index:{type:Number,required:true}})
defineEmits(['select-card'])
const base = process.env.BASE_URL+'photos/'
const flavor = computed(()=>props.card.value==='pop-2'?'green ice pop':props.card.value.replace('-',' '))
</script>
<style scoped>
.card{position:relative;width:100%;aspect-ratio: .95;background:none;padding:0;perspective:800px;border-radius:14px}
.inner,.face,.back{position:absolute;inset:0;display:grid;place-items:center;border-radius:inherit}
.inner{transform-style:preserve-3d;transition:transform .32s}
.revealed .inner{transform:rotateY(180deg)}
.face,.back{backface-visibility:hidden;border:2px solid #37775e;box-shadow:0 3px #37775e}
.back{background:#afe0bb}
.back img,.face img{position:absolute;width:76%;height:77%;object-fit:contain}
.face{background:#fffdfa;transform:rotateY(180deg)}
.matched .face{background:#e5f8d7}
b{position:absolute;right:4px;bottom:4px;color:white;background:#206149;border-radius:50%;font-size:12px;width:19px;line-height:19px}
@media(hover:hover){.card:not(.revealed):hover .back{background:#8bd9b3}}
@media(prefers-reduced-motion:reduce){.inner{transition:none}}
</style>
