// A round owns its selection and timeout. Restart cancels the old round.
export function createRound(cards, win, timer = globalThis) {
  let first = null
  let pending = null
  return {
    flip(index) {
      const card = cards[index]
      if (!card || pending !== null || card.visible) return false
      card.visible = true
      if (!first) {
        first = card
        return false
      }
      const previous = first
      first = null
      if (previous.value === card.value) {
        previous.matched = card.matched = true
        if (cards.every(c => c.matched)) win()
      } else {
        pending = timer.setTimeout(() => {
          previous.visible = card.visible = false
          pending = null
        }, 850)
      }
      return true // one complete move
    },
    dispose() {
      if (pending !== null) timer.clearTimeout(pending)
      pending = first = null
    }
  }
}
