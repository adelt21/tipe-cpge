# Ultimate Tic-Tac-Toe — Game-Playing Algorithms

*TIPE, classes préparatoires (MP\*), 2023–24 — joint work with Paul Malaty*

Ultimate Tic-Tac-Toe is a nine-board variant of tic-tac-toe whose standard version is still unsolved. We implemented the game and several artificial players, then compared them in simulated matches.

## Players
- **Random** player (baseline).
- **Minimax** with a hand-crafted evaluation function (fixed and variable weights on cells, potential alignments on small and large grids), then **alpha–beta pruning**.
- **Pure Monte Carlo** search with a time budget.
- **UCT** (Upper Confidence Bounds applied to Trees), balancing exploration and exploitation.

## Usage
```python
import ultimate_tictactoe as u
u.aleatoire_vs_aleatoire(4, 4)              # random vs random, first move in grid 4, cell 4
u.AlphaBeta_vs_aleatoire(0, 2, 1, 2, 3)     # alpha-beta (depth 2; weights side/corner/centre) vs random
u.UCT_vs_aleatoire(0.1, 0, 1.4)             # UCT (0.1 s per move, c = 1.4) vs random
u.AB_vs_UCT(0, 0.1, 2, 1, 2, 3, 1.4)        # alpha-beta vs UCT
```
Each match returns the winner (0, 1 or "Nulle" for a draw) and the number of moves. Requires NumPy.

## Files
- `ultimate_tictactoe.py` — full implementation (comments in French)
- `TIPE_Ultimate_TicTacToe_FR.pdf` — report with results
