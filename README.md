# Hexadecimal Addition Using Python & Arduino

## 📌 Project Overview

This project demonstrates how **Python** and **Arduino** can communicate using **serial communication** to perform a simple arithmetic task. The Python program accepts two hexadecimal numbers from the user, adds them, and sends the result to the Arduino board, which then displays the output via the Serial Monitor.

This project helps in understanding:

* Hexadecimal number system
* Type conversion in Python
* Serial communication
* Python–Arduino integration

---

## 🧠 How It Works

1. User enters two hexadecimal numbers in Python.
2. Python converts them to decimal, adds them, and converts the result back to hexadecimal.
3. The hexadecimal sum is sent to Arduino via serial port.
4. Arduino receives the data and displays it on the Serial Monitor.

---

## 🛠️ Technologies Used

* Python 3
* Arduino UNO
* pySerial library
* Arduino IDE

---

## 📂 File Structure

```
hexAdditionToArduino.py   # Python code to add hex numbers and send result
receiveHexSum.ino        # Arduino code to receive and display result
README.md                # Project documentation
```

---

## 🐍 Python Code Description

* Takes two hexadecimal inputs from the user
* Converts them to decimal using `int(hex, 16)`
* Adds the numbers
* Converts the result back to hexadecimal using `hex()`
* Sends the result to Arduino using serial communication

---

## 🔌 Arduino Code Description

* Initializes serial communication at 9600 baud rate
* Listens for incoming data from Python
* Reads the hexadecimal sum
* Displays it on the Serial Monitor

---

## ▶️ How to Run the Project

1. Connect Arduino to your system
2. Upload the Arduino code using Arduino IDE
3. Close Arduino Serial Monitor
4. Install pySerial (if not installed):

   ```
   pip install pyserial
   ```
5. Update the correct COM port in Python code
6. Run the Python script
7. Open Arduino Serial Monitor to view the result

---

## 🎯 Learning Outcomes

* Understanding hexadecimal number operations
* Practical use of serial communication
* Hands-on experience with Python–Arduino interaction
* Foundation for IoT and embedded system projects

---

## 👨‍🎓 Author

**Name:** Aditya Bhardwaj
**Course:** B.Tech (CSE)
**Section:** D2
**Roll No:** 07

---

## 🚀 Future Enhancements

* Display output on LCD (16x2)
* Add subtraction and multiplication operations
* Create a Python GUI interface
* Wireless communication using Bluetooth/WiFi

---

✨ This project is a simple yet powerful step towards mastering embedded systems and real-world device communication.
