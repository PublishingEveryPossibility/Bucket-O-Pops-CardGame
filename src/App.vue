<!-- used the 'lodash' library for 'shuffle ' method download through console using npm install lodash-->

<template>
    <div class="application">
<h1 class="sr-only">Bucket-o-pops</h1>
<img src="../public/photos/orgin-logo.png" alt="Bucket-o-pops" class="title"/>
<div class="instructions">
     <p> How many popsicle flavors can you find?</p>
   </div>
   

    <transition-group tag="section" class="game-board" name="shuffle-card">
    
  <CardValue
   v-for="card in cardList" 
   
   :key="`${card.value} -${card.variant}`" 
   :value="card.value"
   :matched="card.matched"
   :visible="card.visible"
   :position="card.position"
   @select-card="flipCard"
   />
    

    </transition-group>

    <button :onclick="restartGame" class="button">
        <img src="../public/photos/restart.png"/> Refresh
    </button>
        </div>
</template>
<script>
// ref used with reactive data
// watch method allows us to watch the userSelection array for card matches
import {computed,ref, watch} from 'vue'
import CardValue from './components/CardValue.vue';
import { launchConfetti} from './utilities/confetti';
// importing lodash
import _ from 'lodash'

export default{
    name:'App',
    components:{
      CardValue
    },
    setup(){

        // ref() is used to define reactive data
        const cardList = ref([])
        const userSelection = ref([])
        const status = computed(()=>{
            if(remainingPairs.value === 0){
                return 'Player wins!'
            }else{
                return `Remaining Pairs: ${remainingPairs.value}`
            }
        })


        const remainingPairs = computed(() => {
            const remainingCards = cardList.value.filter(card => card.matched === false).length
            
            return remainingCards / 2
        })

        
        //restart game

        const restartGame = () =>{
            cardList.value = _.shuffle(cardList.value)

            cardList.value = cardList.value.map((card,index) =>{
                return{
                    ...card,
                    matched: false,
                    position:index,
                    visible: false
                }
            })
        }

        //Card values
        const cardItems = ['pineapple','pop-2','coconut','cuba-libre','watermelon','banana']

        cardItems.forEach(item => {
            cardList.value.push({
                value:item,
                variant:1,
                visible:false,
                position:null,
                matched:false,
            })
     
            cardList.value.push({
                value:item,
                variant:2,
                visible:true,
                position:null,
                matched:false,
            })
        })

        cardList.value = cardList.value.map((card,index) =>{
                return{
                    ...card,
                    position:index,
                }
        })
        const flipCard = (payload) =>{
            //must use '.value '
            cardList.value[payload.position].visible = true

            if(userSelection.value[0]){
                //ensures the same card cannot match itself
                if(userSelection.value[0].position === payload.position && userSelection.value[0].faceValue === payload.faceValue){
                    return
                }else{
                userSelection.value[1] = payload
            } }else{
                userSelection.value[0] = payload
            }
        }
        watch(remainingPairs, currentValue =>{
            if(currentValue === 0){
                launchConfetti();
            }
        })

        // calling the watch method to check userSelection values
        watch(userSelection,(currentValue) => {
            if(currentValue.length == 2){
                const cardOne = currentValue[0]
                const cardTwo = currentValue[1]

                if(cardOne.faceValue == cardTwo.faceValue){
                 
                    cardList.value[cardOne.position].matched=true
                    cardList.value[cardTwo.position].matched = true
                }else{
                    // fix cards matching too quickly
                    setTimeout(()=>{
                    cardList.value[cardOne.position].visible = false
                    cardList.value[cardTwo.position].visible = false
                    },500)
               
                        }

                userSelection.value.length = 0
                        }},{ deep: true})
// have to return all methods and functions here
        return{
            cardList,
            flipCard,
            userSelection,
            status,
            remainingPairs,
            restartGame
        }
    }
}
</script>
<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Fruktur:ital@0;1&display=swap');

.instructions{
  font-family: "Fruktur", system-ui;
    color:white;
    font-size:xx-large;
    padding-bottom:40px;



}



.application{
    
    text-align:center;
    color:white;
    font-family: "Fruktur", system-ui;
    background-image:url('../public/photos/WRAPPING\ PAPER\ 4.png');
    background-repeat:repeat;
    background-size:contain;
    background-repeat:repeat;
    height:180vh;
    overflow:none;
    
}

.game-board{

    display:grid;
    grid-template-columns: repeat(4,10rem);
    grid-template-rows: repeat(4,16rem);
    grid-column-gap:7%;
    grid-row-gap:10%;
    justify-content:center;
    height:50vh;
    
    
}
.title{
    height:20rem;
 
}
.sr-only{
    position:absolute;
    width:1px;
    height:1px;
    margin:-1px;
    overflow:hidden;
    clip:rect(0,0,0,0);
    border:0;
}
.button img{
    height:30px;
    padding:.5rem;
}
.button{
    position:absolute;
    margin-top:45vh;
    font-variant: small-caps;
    border:none;
    background-color:rgb(135, 204, 135);
    color:white;
    height:30px;
    font-size:large;
    
  
    
 
}
/* built in vue animation */
.shuffle-card-move{
    transition: transform .8s ease-in;
}
</style>