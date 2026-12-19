"""
Problem: Q0.44 - Valid Triangle by Three Sides
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-19
Language: python
"""

a , b , c = map(int,input().split())
if(a+b>c and b+c>a and a+c>b):
    print ("Valid")
else:
    print("Not Valid")
