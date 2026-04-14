# 🌱 Missão 1 — Estufa Inteligente

## 🎯 Contexto

Uma empresa agrícola precisa automatizar uma estufa.

O sistema deve:

* reagir automaticamente à luminosidade
* permitir controle remoto de irrigação via internet

---

## 🔌 Componentes (Wokwi)

* ESP32
* DHT22 → GPIO 4
* LDR → GPIO 34
* LED Vermelho → GPIO 19 (aquecimento)
* LED Azul → GPIO 5 (irrigação)

---

## 🚀 COMO COMEÇAR (OBRIGATÓRIO)

### 1. Clonar o projeto

```bash
git clone https://github.com/marceloscientist/final-iot-challenge
cd final-iot-challenge
```

---

### 2. Criar sua branch (NÃO usar main)

```bash
git checkout -b grupo1-estufa
```

---

## ✅ ETAPA 1 — VALIDAR HARDWARE (SEM INTERNET)

👉 Rode o código base

### ✔️ Deve funcionar:

* Temperatura sendo exibida
* Luminosidade sendo lida
* LEDs respondendo

💥 Se NÃO funcionar:
👉 debug
👉 ajuste
👉 peça ajuda
👉 use IA

---

## 🧠 ETAPA 2 — AUTOMAÇÃO

Implemente:

👉 Se estiver escuro → ligar LED vermelho (aquecimento)

💡 Dica:

* Use valor do LDR como base
* Defina um limite (threshold)

---

## 🌐 ETAPA 3 — MQTT (PUBLICAR)

👉 Conectar Wi-Fi
👉 Conectar MQTT

Publicar:

* temperatura → `senai/iot/temp`
* luminosidade → `senai/iot/luz`

✔️ Verifique no MQTT Explorer

---

## 🎛️ ETAPA 4 — CONTROLE REMOTO

Criar comandos via MQTT:

* `IRRIGAR_ON` → liga LED azul
* `IRRIGAR_OFF` → desliga LED azul

💥 Teste via MQTT Explorer

---

## 💥 OBJETIVO FINAL

Seu sistema deve:

✔️ Reagir automaticamente à luz
✔️ Permitir irrigação remota
✔️ Publicar dados continuamente

---

## 📦 ENTREGA (GIT)

```bash
git add .
git commit -m "Missão Estufa - grupo 1"
git push origin grupo1-estufa
```

👉 Depois:

* Abrir GitHub
* Criar Pull Request

---

## 🏆 EXTRA (NÍVEL PRO)

* Usar JSON nos comandos
* Criar níveis (baixo / médio / alto) de luz
