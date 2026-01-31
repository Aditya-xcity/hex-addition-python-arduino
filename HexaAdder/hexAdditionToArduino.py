# Question: Write a Python program to add two hexadecimal numbers entered by the user and send the result to Arduino
# Name - ADITYA BHARDWAJ
# Section - D2
# Roll No - 07
# Course – B TECH
# Branch – CSE

import serial
import time

hex1 = input("Enter first hexadecimal number: ")
hex2 = input("Enter second hexadecimal number: ")

# Convert hexadecimal to decimal
num1 = int(hex1, 16)
num2 = int(hex2, 16)

# Add the numbers
sumDecimal = num1 + num2

# Convert back to hexadecimal
sumHex = hex(sumDecimal)

print("Sum in Decimal:", sumDecimal)
print("Sum in Hexadecimal:", sumHex)

# Serial communication with Arduino
arduino = serial.Serial('COM3', 9600)  # Change COM3 if needed
time.sleep(2)

arduino.write(sumHex.encode())
arduino.close()
