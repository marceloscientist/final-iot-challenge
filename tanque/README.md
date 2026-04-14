# 🏭 Missão 3 — Tanque Industrial

## 🎯 Contexto
Uma indústria precisa monitorar nível de tanque químico.

---

## 🔌 Componentes

- ESP32
- Potenciômetro → GPIO 34
- DHT22 → GPIO 4
- LED Vermelho → GPIO 19 (alerta)
- LED Verde → GPIO 5 (bomba)

---

## ✅ Etapa 1 — Testar Hardware

👉 Verifique:

- Nível varia ao mexer no potenciômetro
- Temperatura funciona
- LEDs respondem

---

## 🧠 Etapa 2 — Lógica

- Se nível > 90% → ALERTA

---

## 🌐 Etapa 3 — MQTT

Comandos:

- BOMBA_ON
- BOMBA_OFF

---

## 💥 Objetivo

✔️ Monitorar nível  
✔️ Controlar bomba  
✔️ Gerar alerta  

---

## 🏆 Extra

- Faixa crítica de temperatura
- Log de eventos