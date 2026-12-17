# Bucket O’ Pops

[![Game checks](https://github.com/PublishingEveryPossibility/Bucket-O-Pops-CardGame/actions/workflows/game.yml/badge.svg?branch=main)](https://github.com/PublishingEveryPossibility/Bucket-O-Pops-CardGame/actions/workflows/game.yml)

[Play the live game](https://publishingeverypossibility.com/projects/bucket-o-pops/) · [Explore more projects](https://publishingeverypossibility.com/projects/)

Match six pairs of frozen treats in a shuffled Vue 3 memory game. Tap a card or use Tab and Enter. A move counts when you choose a second distinct card. Six moves is a perfect round.

## How it works

[App.vue](src/App.vue) shuffles twelve cards with Lodash and tracks moves and remaining pairs. [CardValue.vue](src/components/CardValue.vue) renders each card as a button and announces its state. The [round logic](src/round.mjs) locks input for 850 ms after a mismatch. Restart cancels the timer so an earlier round cannot change the new board.

## Run locally

Use Node.js 24 and npm. Run `npm ci` and then `npm run serve`. Open the local URL printed by Vue CLI.

## Verify a release

Use Python 3.12 in a virtual environment for the browser tests.

```sh
npm run lint -- --no-fix src
npm test
npm run build
python -m pip install playwright==1.55.0
python -m playwright install chromium
python test_game.py
```

Four [unit tests](round.test.mjs) cover duplicate choices, mismatches, the win callback and timer cancellation. The [browser suite](test_game.py) serves the production build locally and plays a full round with mobile touch and desktop keyboard input. It checks image loading, horizontal overflow, moves, restart and victory.

GitHub Actions runs the checks on pushes and pull requests. A successful run makes the built site available as the **bucket-o-pops** artifact for 14 days. Hosting remains a separate manual step. Extract the artifact contents into the existing `projects/bucket-o-pops/` directory.

[Try Anagram Hunt and Math Facts](https://github.com/PublishingEveryPossibility/MathFacts_Vue3)
