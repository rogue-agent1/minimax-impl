#!/usr/bin/env python3
"""Minimax with alpha-beta pruning for game AI."""
import sys

class TicTacToe:
    def __init__(self): self.board = [0]*9  # 0=empty, 1=X, 2=O
    def moves(self): return [i for i in range(9) if self.board[i] == 0]
    def make(self, pos, player): b = self.board[:]; b[pos] = player; t = TicTacToe(); t.board = b; return t
    def winner(self):
        lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        for a,b,c in lines:
            if self.board[a] == self.board[b] == self.board[c] != 0: return self.board[a]
        return 0
    def terminal(self): return self.winner() != 0 or not self.moves()
    def display(self):
        syms = {0:"·", 1:"X", 2:"O"}
        for i in range(3): print("  " + " ".join(syms[self.board[i*3+j]] for j in range(3)))

def minimax(game, depth, alpha, beta, maximizing):
    w = game.winner()
    if w == 1: return 10-depth
    if w == 2: return depth-10
    if game.terminal(): return 0
    if maximizing:
        val = -100
        for m in game.moves():
            val = max(val, minimax(game.make(m, 1), depth+1, alpha, beta, False))
            alpha = max(alpha, val)
            if beta <= alpha: break
        return val
    else:
        val = 100
        for m in game.moves():
            val = min(val, minimax(game.make(m, 2), depth+1, alpha, beta, True))
            beta = min(beta, val)
            if beta <= alpha: break
        return val

def best_move(game, player):
    best_val = -100 if player == 1 else 100; best_m = -1
    for m in game.moves():
        val = minimax(game.make(m, player), 0, -100, 100, player == 2)
        if (player == 1 and val > best_val) or (player == 2 and val < best_val):
            best_val, best_m = val, m
    return best_m

def main():
    g = TicTacToe()
    for turn in range(9):
        player = 1 if turn % 2 == 0 else 2
        m = best_move(g, player)
        g = g.make(m, player)
    print("Perfect play (both minimax):"); g.display()
    print(f"Winner: {g.winner()} (0=draw)")

if __name__ == "__main__": main()
