// -------------------------------
// Dispenser de comida para gatos
// Arduino Nano + L298N + Motor DC
// -------------------------------

// Pinos da L298N
const int IN1 = 2;
const int IN2 = 3;

// Tempo que o motor ficará ligado (em milissegundos)
const unsigned long TEMPO_MOTOR = 3000; // 3 segundos

void setup() {

  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);

  // Motor desligado
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);

  // Comunicação serial com o computador
  Serial.begin(9600);

  Serial.println("Arduino pronto.");
}

void loop() {

  // Verifica se chegou algum comando
  if (Serial.available() > 0) {

    char comando = Serial.read();

    // Se recebeu '1', libera comida
    if (comando == '1') {

      Serial.println("Liberando comida...");

      // Liga o motor
      digitalWrite(IN1, HIGH);
      digitalWrite(IN2, LOW);

      delay(TEMPO_MOTOR);

      // Desliga o motor
      digitalWrite(IN1, LOW);
      digitalWrite(IN2, LOW);

      Serial.println("Pronto.");
    }
  }
}