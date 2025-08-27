<script>
import { computed } from 'vue'
export default {
  props: { 
    matched:{
        type:Boolean,
        default: false
    },
    position:{
        type:Number,
        required:true,
    },
    value: {
      type: String,
      required: true,
    },
    visible: {
      type: Boolean,
      default: false,
    }
   
  },
  setup(props,context){
    // eslint-disable-next-line vue/return-in-computed-property
    const flippedStyles = computed(()=>{
      if(props.visible){
        return 'is-flipped'
      }
    })


    
    const selectCard = () =>{
        context.emit('select-card',{
            position: props.position,
            faceValue: props.value
        })
    }
    return{
       
        selectCard,
        flippedStyles
        
    }
  }
  };
</script>

<template>
  <div class="card" :class="flippedStyles" @click="selectCard">
    <div  class="card-face is-front" >
      <img :src="`photos/${value}.png`" :alt="value" class="icon-cards"/>
      <img v-if="matched" src="../../public/photos/checkmark.png" class="icon-checkmark"/>
    </div>
    <div class="card-face is-back" ></div>
  </div>
</template>

<style scoped>
.card {
  position:relative;
  transition:.5s transform ease-in;
  /*for card animation */
  transform-style:preserve-3d;
  border:none;

}

.card.is-flipped{
  transform: rotateY(180deg);

}


.card-face {
  width: 100%;
  height: 100%;
  position: absolute;
  display:flex;
  align-items:center;
  justify-content:center;
  /* for card animation */
  backface-visibility: hidden;



}

.is-front {
  
  background-image:url('../../public/photos/lime.png');
  background-size:cover;
  background-repeat:no-repeat;
  transform:rotateY(180deg);

   
}

.is-back {
  background-image:url('../../public/photos/logo.png');
  background-size:9rem;
  background-position:center;
  background-repeat:no-repeat;
  background-color:rgb(183, 223, 189);

}
.icon-checkmark{

  height:15%;
  position:absolute;
  left:0;
  bottom:0;
  

}
  /* Change this after changing icons */
.icon-cards{
  height:10rem;
  justify-items:center;
}

</style>