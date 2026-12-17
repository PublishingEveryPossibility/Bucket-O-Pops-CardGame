<template>
  <main>
    <header>
      <p class="brand">Publishing Every Possibility</p>
      <h1>Bucket <em>O’</em> Pops</h1>
      <p>Flip two cards. Match all six flavors.</p>
    </header>
    <div class="stats">
      <strong aria-live="polite">{{ remaining ? remaining + ' pairs left' : 'You won!' }}</strong>
      <span>Moves <b>{{ moves }}</b></span>
      <button @click="restartGame">↻ Restart</button>
    </div>
    <section aria-label="Memory cards">
      <CardValue v-for="(card,i) in cards" :key="card.id" :card="card"
        :index="i" @select-card="flipCard(i)" />
    </section>
    <footer><a href="https://publishingeverypossibility.com/" target="_blank" rel="noopener">Publishing Every Possibility ↗</a>
    <a href="https://github.com/PublishingEveryPossibility/Bucket-O-Pops-CardGame" target="_blank" rel="noopener">View code ↗</a></footer>
  </main>
</template>
<script setup>
import {ref,computed,onUnmounted} from 'vue'
import shuffle from 'lodash/shuffle'
import confetti from 'canvas-confetti'
import CardValue from './components/CardValue.vue'

const flavors = ['pineapple','pop-2','coconut','cuba-libre','watermelon','banana']
const cards = ref([])
const moves = ref(0)
const remaining = computed(()=>cards.value.filter(c=>!c.matched).length / 2)
import {createRound} from './round.mjs'
let round
function restartGame(){
  round?.dispose()
  moves.value = 0
  confetti.reset()
  cards.value = shuffle([...flavors,...flavors].map((value,id)=>({id,value,visible:false,matched:false})))
  round = createRound(cards.value, () => {
    confetti({particleCount:120, spread:90, disableForReducedMotion:true})
  })
}
function flipCard(i){
  if (round.flip(i)) moves.value++
}
onUnmounted(() => round.dispose())
restartGame()
</script>
<style>
*{box-sizing:border-box}
body{margin:0;background:#fff5df;color:#253d36;font:16px system-ui,sans-serif}
main{width:min(94vw,600px,78svh);min-width:min(94vw,340px);margin:auto;padding:clamp(12px,3vh,36px) 0;text-align:center}
p,h1{margin:0}
.brand{font-size:11px;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:#356e5d}
h1{font:bold clamp(38px,min(11vw,8vh),72px)/1.14 Georgia,serif;letter-spacing:-.065em}
em{color:#c8362d}
.stats,footer{display:flex;align-items:center;justify-content:space-between;gap:4px;margin:16px 0 10px;font-size:clamp(13px,3vw,16px)}
button{color:inherit;cursor:pointer;border:0;font:inherit}
.stats button{background:#254d41;border-radius:50px;padding:9px 15px;color:white;font-weight:bold}
button:focus-visible,a:focus-visible{outline:3px solid #1165cc;outline-offset:3px}
section{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(7px,1.6vw,14px)}
footer{font-size:clamp(11px,2.5vw,13px);flex-wrap:wrap}
a{color:#345e52;text-underline-offset:3px}
</style>
