# 🌱 Missão 1 — Estufa Inteligente

## 🎯 Contexto
Uma empresa agrícola precisa automatizar uma estufa.

O sistema deve reagir à luminosidade e permitir controle remoto de irrigação.

---

## 🔌 Componentes (Wokwi)

- ESP32
- DHT22 → GPIO 4
- LDR → GPIO 34
- LED Vermelho → GPIO 19 (aquecimento)
- LED Azul → GPIO 5 (irrigação)

---

## ✅ Etapa 1 — Testar Hardware

👉 Rode o código base  
👉 Verifique:

- Temperatura sendo lida
- Luminosidade sendo lida
- LEDs respondendo

---

## 🧠 Etapa 2 — Automação

Implemente:

- Se estiver escuro → ligar aquecimento

---

## 🌐 Etapa 3 — MQTT

Criar comandos:

- IRRIGAR_ON
- IRRIGAR_OFF

---

## 💥 Objetivo Final

Seu sistema deve:

✔️ Reagir automaticamente à luz  
✔️ Permitir controle remoto  
✔️ Publicar dados via MQTT  

---

## 🏆 Extra

- Usar JSON
- Criar níveis de luminosidade