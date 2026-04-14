# 🏭 Missão 3 — Tanque Industrial

## 🎯 Contexto

Uma indústria precisa monitorar o nível de um tanque químico.

O sistema deve evitar transbordo e permitir controle da bomba.

---

## 🔌 Componentes

* ESP32
* Potenciômetro → GPIO 34 (nível)
* DHT22 → GPIO 4
* LED Vermelho → GPIO 19 (alerta)
* LED Verde → GPIO 5 (bomba)

---

## 🚀 COMO COMEÇAR

```bash
git clone https://github.com/marceloscientist/final-iot-challenge
cd final-iot-challenge
git checkout -b grupo3-tanque
```

---

## ✅ ETAPA 1 — VALIDAR HARDWARE

✔️ Potenciômetro varia nível
✔️ Temperatura funciona
✔️ LEDs respondem

---

## 🧠 ETAPA 2 — LÓGICA

Implementar:

👉 Se nível > 90%:

* ligar LED vermelho
* (simular alerta)

---

## 🌐 ETAPA 3 — MQTT (PUBLICAR)

Publicar:

* nível → `senai/iot/nivel`
* temperatura → `senai/iot/temp`

---

## 🎛️ ETAPA 4 — CONTROLE REMOTO

Comandos:

* `BOMBA_ON` → liga LED verde
* `BOMBA_OFF` → desliga LED verde

---

## 💥 OBJETIVO FINAL

✔️ Monitorar nível
✔️ Controlar bomba
✔️ Evitar transbordo
✔️ Publicar dados

---

## 📦 ENTREGA (GIT)

```bash
git add .
git commit -m "Missão Tanque - grupo 3"
git push origin grupo3-tanque
```

👉 Criar Pull Request

---

## 🏆 EXTRA

* Faixa crítica de temperatura
* Log de eventos

---

# 💥 O QUE VOCÊ ACABOU DE FAZER (IMPORTANTE PRA VOCÊ)

Agora seus READMEs:

✔️ Guiam sozinho
✔️ Reduzem perguntas repetidas
✔️ Forçam autonomia
✔️ Ensinaram Git sem aula de Git
