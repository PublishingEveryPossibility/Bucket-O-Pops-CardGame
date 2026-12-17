import test from 'node:test'
import assert from 'node:assert/strict'
import {createRound} from './src/round.mjs'

function setup() {
  const cards = ['a','b','a','b'].map(value => ({value, visible:false, matched:false}))
  let wins = 0
  let callback
  const timer = {
    setTimeout(fn, delay) { assert.equal(delay,850); callback = fn; return 0 },
    clearTimeout(id) { assert.equal(id,0); callback = null }
  }
  return {cards, ...createRound(cards, () => wins++, timer),
    wins: () => wins, tick: () => callback?.(), pending: () => !!callback}
}

test('one card cannot match itself or spend a move', () => {
  const {cards,flip} = setup()
  assert.equal(flip(0),false)
  assert.equal(flip(0),false)
  assert.equal(cards[0].matched,false)
  assert.equal(flip(2),true)
  assert.equal(cards.filter(c=>c.matched).length,2)
})

test('mismatch locks input until both cards turn back', () => {
  const {cards,flip,tick} = setup()
  flip(0)
  assert.equal(flip(1),true)
  assert.equal(flip(2),false)
  assert.deepEqual(cards.map(c=>c.visible),[true,true,false,false])
  tick()
  assert.ok(cards.every(c=>!c.visible && !c.matched))
  flip(1)
  assert.equal(flip(3),true)
})

test('matched cards stay revealed and the win fires exactly once', () => {
  const {cards,flip,wins} = setup()
  flip(0); flip(2)
  assert.equal(wins(),0)
  flip(1); flip(2); flip(3)
  assert.ok(cards.every(c=>c.matched && c.visible))
  flip(3); flip(0)
  assert.equal(wins(),1)
})

test('leaving a round cancels an unresolved mismatch', () => {
  const {flip,pending,dispose} = setup()
  flip(1); flip(2)
  assert.ok(pending())
  dispose()
  assert.ok(!pending())
})
