#define ANALOG_PIN A0
#define DELAY 200


void setup() {
  // put your setup code here, to run once:
  Serial.begin(115200);
  pinMode(ANALOG_PIN, INPUT);
  Serial.print("Time");
  Serial.print(",");  
  Serial.println("Sensor Value");

}

void loop() {
  // put your main code here, to run repeatedly:
  int value = analogRead(ANALOG_PIN);
  Serial.print("Sensor Value:");
  Serial.println(value);

  Serial.print("\tLowerLimit:");
  Serial.print(0);

  Serial.print("\tUpperLimit:");
  Serial.println(1023);
  delay(DELAY);
}
