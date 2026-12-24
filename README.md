# Jump force trace

**Finds the difference between two players who jump the same height, so their training can differ too.**

![Two players with the same jump height and different force curves](jumps.png)

## What it helps staff decide

- **How to train a player.** Both players jump about 42 cm. A does it with a short, sharp push. B takes a third longer. Height alone says they're the same.
- **What changed.** When height holds steady and the push gets longer, something is worth a look.

## How it works

1. Reads body weight from the quiet stand.
2. Finds the start, the bottom of the dip, take-off and landing.
3. Works out height from impulse, then checks it against flight time. The two should agree.
4. Splits the jump into braking and pushing, with time and peak force.

## Run it

```
pip install -r requirements.txt
python demo.py
python -m pytest
```

## Data

Every player and number here is made up by the code in this repo.

More projects: [live portfolio](https://toginky.github.io/sports-science-portfolio/)

<sub>Directed by Kit, built with AI coding tools.</sub>
