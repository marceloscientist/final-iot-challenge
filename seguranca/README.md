# 🚨 Missão 2 — Sistema de Segurança

## 🎯 Contexto

Uma empresa precisa monitorar invasões fora do horário.

O sistema deve detectar movimento e permitir ativação remota.

---

## 🔌 Componentes

* ESP32
* PIR → GPIO 13
* LED Amarelo → GPIO 18
* Buzzer → GPIO 21

---

## 🚀 COMO COMEÇAR

```bash
git clone https://github.com/marceloscientist/final-iot-challenge
cd final-iot-challenge
git checkout -b grupo2-seguranca
```

---

## ✅ ETAPA 1 — VALIDAR HARDWARE

✔️ PIR detecta movimento
✔️ LED acende
✔️ Buzzer funciona

💥 Teste manual

---

## 🧠 ETAPA 2 — LÓGICA

Implementar:

👉 Se detectar movimento:

* ligar LED
* ativar buzzer

---

## 🌐 ETAPA 3 — MQTT (PUBLICAR)

Publicar eventos:

* `senai/iot/alerta` → "MOVIMENTO"

✔️ Verificar no MQTT Explorer

---

## 🎛️ ETAPA 4 — CONTROLE REMOTO

Criar comandos:

* `ARM` → ativa sistema
* `DISARM` → desativa sistema

💥 Quando DISARM:
👉 não dispara alarme

---

## 💥 OBJETIVO FINAL

✔️ Detectar movimento
✔️ Controlar sistema remotamente
✔️ Enviar alertas

---

## 📦 ENTREGA (GIT)

```bash
git add .
git commit -m "Missão Segurança - grupo 2"
git push origin grupo2-seguranca
```

👉 Criar Pull Request

---

## 🏆 EXTRA

* Contador de eventos
* Delay antes de ativar alarme
