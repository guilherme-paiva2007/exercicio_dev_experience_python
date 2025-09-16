#include <Servo.h>
#include <DHT.h>

int buzzer = 12;
#define button 6
#define buttonModo 3

#define DHTPIN A1
#define DHTTYPE DHT11

DHT dht(DHTPIN, DHTTYPE);
Servo servo;

int anguloServo = 0;
enum Modo { MANUAL, AUTO };
Modo estadoModo = AUTO;

bool ultimoEstadoBotaoModo = HIGH;
unsigned long ultimoDebounce = 0;

void setup() {
  pinMode(buzzer, OUTPUT);
  pinMode(button, INPUT_PULLUP);
  pinMode(buttonModo, INPUT_PULLUP);
  servo.attach(9);
  servo.write(0);

  dht.begin();
  Serial.begin(9600);
}

void loop() {
  int leituraModo = digitalRead(buttonModo);

  if (leituraModo == LOW && ultimoEstadoBotaoModo == HIGH && (millis() - ultimoDebounce > 200)) {
    if (estadoModo == AUTO) {
      estadoModo = MANUAL;
      Serial.println("Modo MANUAL");
    } else {
      estadoModo = AUTO;
      Serial.println("Modo AUTO");
    }
    ultimoDebounce = millis();
  }
  ultimoEstadoBotaoModo = leituraModo;
  if (estadoModo == AUTO) {
    float temp = dht.readTemperature();
    Serial.print("Temperatura: ");
    Serial.println(temp);

    if (temp > 32.00) {
      tone(buzzer, 1200);
      delay(200);
      noTone(buzzer);
      delay(200);
    } else {
      noTone(buzzer);
    }

    if (temp > 30.00) {
      servo.write(180);
      anguloServo = 180;
    } else if (temp > 28.00) {
      servo.write(90);
      anguloServo = 90;
    } else if (temp > 25.00) {
      servo.write(45);
      anguloServo = 45;
    } else {
      servo.write(0);
      anguloServo = 0;
    }

    delay(500);

  } else if (estadoModo == MANUAL) {
    int estadoBotao = digitalRead(button);

    if (estadoBotao == LOW) {
      if (anguloServo == 0) {
        servo.write(180);
        anguloServo = 180;
      } else {
        servo.write(0);
        anguloServo = 0;
      }
      delay(300);
    }
  }
}