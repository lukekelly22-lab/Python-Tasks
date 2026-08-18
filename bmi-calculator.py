#!/usr/bin/env python3

weight = int(input())
height = int(input())

bmi = weight / (height * height) * 10000

if bmi <= 18.5:
   print("underweight")

if bmi > 18.5 and bmi < 25:
   print("normal")

if bmi > 25 and bmi < 29.9:
   print("overweight")

if bmi >= 30:
   print("obese")
