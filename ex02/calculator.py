#!/usr/bin/env python

def fmt(num):
    return int(num) if num == int(num) else num

a = float(input("Give me the first number: "))
b = float(input("Give me the second number: "))

print("Thank you!")
print(f"{fmt(a)} + {fmt(b)} = {fmt(a + b)}")
print(f"{fmt(a)} - {fmt(b)} = {fmt(a - b)}")
print(f"{fmt(a)} / {fmt(b)} = {fmt(a / b) if b != 0 else 'undefined'}")
print(f"{fmt(a)} * {fmt(b)} = {fmt(a * b)}")
