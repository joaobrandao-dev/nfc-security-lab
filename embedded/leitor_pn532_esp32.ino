/*
 * Leitor NFC com PN532 + ESP32 (estudo educacional)
 * ---------------------------------------------------
 * Le o UID de tags proprias e imprime no monitor serial.
 * Proximo passo do roadmap: sair do simulador em Python
 * e ler tag real em bancada.
 *
 * Ligacao (I2C):
 *   PN532 SDA -> ESP32 GPIO 21
 *   PN532 SCL -> ESP32 GPIO 22
 *   PN532 VCC -> 3V3 | GND -> GND
 *
 * Biblioteca: Adafruit PN532 (instalar pelo gerenciador do Arduino IDE)
 */

#include <Wire.h>
#include <Adafruit_PN532.h>

#define PN532_IRQ   (2)
#define PN532_RESET (3)

Adafruit_PN532 nfc(PN532_IRQ, PN532_RESET);

void setup() {
  Serial.begin(115200);
  Serial.println("NFC Security Lab - leitor PN532");

  nfc.begin();

  uint32_t versao = nfc.getFirmwareVersion();
  if (!versao) {
    Serial.println("PN532 nao encontrado. Confere a ligacao I2C.");
    while (true) delay(100);
  }

  Serial.print("PN532 firmware: ");
  Serial.println((versao >> 16) & 0xFF, DEC);

  nfc.SAMConfig();  // configura o modulo para ler tags
  Serial.println("Aproxime uma tag sua do leitor...");
}

void loop() {
  uint8_t uid[7] = {0};
  uint8_t uidLength = 0;

  bool achou = nfc.readPassiveTargetID(
      PN532_MIFARE_ISO14443A, uid, &uidLength);

  if (achou) {
    Serial.print("Tag encontrada! UID (");
    Serial.print(uidLength);
    Serial.print(" bytes): ");

    for (uint8_t i = 0; i < uidLength; i++) {
      Serial.print(" 0x");
      Serial.print(uid[i], HEX);
    }
    Serial.println();

    // UID sozinho NAO e autenticacao: qualquer leitor le esse numero.
    // Autenticacao de verdade exige desafio-resposta com criptografia.
    delay(1000);
  }
}
