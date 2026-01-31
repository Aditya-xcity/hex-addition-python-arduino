/*
Question: Receive hexadecimal sum from Python and display it
Name - ADITYA BHARDWAJ
Section - D2
Roll No - 07
Course – B TECH
Branch – CSE
*/

void setup() {
  Serial.begin(9600);
  Serial.println("Waiting for sum from Python...");
}

void loop() {
  if (Serial.available()) {
    String sumHex = Serial.readString();
    Serial.print("Sum received in Hexadecimal: ");
    Serial.println(sumHex);
  }
}
