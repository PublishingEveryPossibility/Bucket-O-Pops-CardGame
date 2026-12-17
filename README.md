# Bucket O’ Pops

A Vue 3 memory game. Flip two popsicles at a time to uncover matching flavors. The remaining-pairs counter tracks progress, and a confetti animation celebrates the last match.

## How the board works

[App.vue](src/App.vue) keeps the deck and current selection in Vue refs. A watcher handles pairs, while a computed property counts unmatched cards and divides by two. [CardValue.vue](src/components/CardValue.vue) reports each selection to the board. Restarting shuffles the cards with Lodash.

## Run locally

Install Node.js and npm, then run these commands from the repository root.

```sh
npm ci
npm run serve
```

Open the local address printed by Vue CLI. Use `npm run build` for production and `npm run lint` to check the source.

## Quick check

Flip a mismatched pair, then a matched pair. Only the match should reduce the counter. Choose Refresh midway through a round and check that every pair is available again.

Try another Vue project · [Anagram Hunt and Math Facts](https://github.com/PublishingEveryPossibility/MathFacts_Vue3)

## Front-end applications

[Anagram Hunt and Math Facts](https://github.com/PublishingEveryPossibility/MathFacts_Vue3) · [Vue Game Center · personal copy](https://github.com/NotApplicable-lab/AnagamHunt-MathGame-Vue3)
