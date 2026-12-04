
#define TRIG_PIN 5
#define ECHO_PIN 6
#define BAUD_RATE 115200
#define TIME_OUT 30000UL
#define DELAY 100

unsigned long previousTime = 0;

float convertedCm(unsigned long duration) {
  return duration * 0.0343f / 2.0f;
}

void setup() {
  Serial.begin(BAUD_RATE);

  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  digitalWrite(TRIG_PIN, LOW);
  Serial.println("Time_s,Distance_cm");
}

void loop() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);

  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  unsigned long duration =
      pulseIn(ECHO_PIN, HIGH, TIME_OUT);

  unsigned long elapsedTime = millis();

  Serial.print(elapsedTime / 1000.0);
  Serial.print(",");

  if (duration == 0) {
    Serial.println("-1");
  } else {
    Serial.println(convertedCm(duration));
  }

  delay(DELAY);
}
