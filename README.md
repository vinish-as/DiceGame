\# 🎲 Dice Rolling Game with Leaderboard Management System



A Python-based dice game that demonstrates custom sorting algorithm implementation.



\## 📋 Description

This project implements a Dice Rolling Game where multiple players can participate in a dice game. 

Each player rolls a virtual dice five times, and their scores are sorted using a custom 

Algorithm A1 (O(n²) complexity) to generate a leaderboard.



\## 🎯 Features

\- Multiple player support (1-6 players)

\- Animated dice rolling with visual feedback

\- Custom sorting algorithm (Algorithm A1)

\- Real-time leaderboard generation

\- Top 3 players with medals (🥇🥈🥉)

\- Player search functionality

\- Match history tracking

\- Auto-save feature

\- Load previous game data



\## 🎮 How to Play

1\. Run `python main.py`

2\. Add players (Option 1)

3\. Start the game (Option 2)

4\. Each player rolls dice 5 times

5\. View leaderboard (Option 3)

6\. Save your progress (Option 7)



\## 🔧 Algorithm A1 Implementation

```python

def algorithm\_A1(self, lst):

&nbsp;   """

&nbsp;   Pre: list ≠ ∅

&nbsp;   Custom sorting algorithm - O(n²) complexity

&nbsp;   """

&nbsp;   list\_copy = lst.copy()

&nbsp;   for i in range(len(list\_copy)):

&nbsp;       for j in range(len(list\_copy)):

&nbsp;           if list\_copy\[i] < list\_copy\[j]:

&nbsp;               list\_copy\[i], list\_copy\[j] = list\_copy\[j], list\_copy\[i]

&nbsp;   return list\_copy

