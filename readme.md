# Dispenser Inteligente de Petiscos para Gatos :3

Sistema automatizado de dispenser de petiscos para gatos utilizando **visão computacional com YOLO**, um **Arduino Nano**, uma **ponte H L298N** e um **motor DC**.

O sistema utiliza uma câmera para detectar a presença de um gato em tempo real. Quando um gato é identificado, o computador envia um comando para o Arduino, que controla o motor responsável por liberar o alimento.

---

# Visão geral do projeto

O projeto é dividido em duas partes principais:

## 1. Sistema de visão computacional (Python)

Responsável por:

- Capturar imagens da webcam;
- Detectar gatos utilizando YOLO;
- Controlar o intervalo entre dispensamentos;
- Enviar comandos para o Arduino via comunicação serial.

Tecnologias utilizadas:

- Python
- OpenCV
- Ultralytics YOLO
- PySerial

---

## 2. Sistema embarcado (Arduino)

Responsável por:

- Receber comandos enviados pelo computador;
- Controlar a ponte H L298N;
- Acionar o motor DC;
- Realizar o movimento de ida e volta para liberar o petisco.

Componentes:

- Arduino Nano
- Ponte H L298N
- Motor DC

---

# Link para vídeo do projeto

https://drive.google.com/file/d/11PFb8ClTG0bmlXuPCHjB8q7h_Qoc6re-/view?usp=drive_link

---

# Arquitetura do sistema

O funcionamento geral segue o fluxo:

```
             Webcam
                |
                ↓
        Python + YOLO
                |
        Detecta o gato
                |
                ↓
      Comunicação Serial USB
                |
                ↓
          Arduino Nano
                |
                ↓
          Ponte H L298N
                |
                ↓
            Motor DC
                |
                ↓
        Liberação do petisco
```

---

# Materiais necessários

| Componente | Quantidade |
|------------|------------|
| Arduino Nano | 1 |
| Ponte H L298N | 1 |
| Motor DC | 1 |
| Webcam USB | 1 |
| Fonte ou bateria para motor | 1 |
| Cabos jumper | diversos |
| Protoboard (opcional) | 1 |

| Arduino Nano | L298N |
|---|---|
| D2 | IN1 |
| D3 | IN2 |
| GND | GND |

## L298N → Motor DC

Conectar os terminais do motor nas saídas:

```
OUT1 ---- Motor DC ---- OUT2
```

## Alimentação

O motor deve ser alimentado pela entrada de potência da L298N.

Exemplo:

```
Fonte/Bateria +
        |
       +12V
        |
       L298N


Fonte/Bateria -
        |
       GND
        |
       L298N


Arduino GND
        |
       GND L298N
```

⚠️ É necessário conectar o **GND do Arduino ao GND da L298N**, criando uma referência comum.

---

# Instalação do software

## Requisitos

- Python 3.10+
- Arduino IDE
- Webcam
- Cabo USB para Arduino

---

# Configuração do ambiente Python

Crie um ambiente virtual:

```bash
python3 -m venv .venv
```

Ative o ambiente:

## Linux

```bash
source .venv/bin/activate
```

## Windows

```bash
.venv\Scripts\activate
```

---

Instale as bibliotecas necessárias:

```bash
pip install ultralytics opencv-python pyserial
```

---

# Modelo YOLO

O projeto utiliza o modelo:

```
yolov8n.pt
```

Ele é carregado através da biblioteca Ultralytics:

```python
model = YOLO("yolov8n.pt")
```

O modelo possui diversas classes de objetos treinadas, incluindo:

```
cat
```

O programa verifica continuamente se essa classe aparece na imagem capturada pela webcam.

---

# Funcionamento da detecção

A cada frame capturado:

1. A webcam envia uma imagem para o Python;
2. O YOLO analisa a imagem;
3. O modelo procura objetos conhecidos;
4. Caso encontre um objeto da classe:

```
cat
```

o sistema identifica um gato.

Depois disso, o Python envia o comando:

```
1
```

para o Arduino através da porta serial:

```python
arduino.write(b'1')
```

---

# Sistema de controle de alimentação

Para evitar que o gato receba comida infinitamente enquanto permanece na frente da câmera, existem dois controles.

---

## Detecção de entrada

O sistema só dispara quando o gato aparece:

```python
if encontrou_gato and not gato_ja_detectado:
```

Funcionamento:

| Situação | Ação |
|-|-|
| Gato aparece | Libera comida |
| Gato continua parado | Não libera novamente |
| Gato sai | Sistema fica pronto novamente |

---

## Tempo mínimo entre alimentações

O sistema possui um cooldown:

```python
COOLDOWN = 30
```

Isso significa que após liberar comida, o sistema espera 30 segundos antes de permitir uma nova alimentação.

Esse valor pode ser alterado:

```python
COOLDOWN = 60
```

---

# Funcionamento do Arduino

O Arduino recebe comandos pela porta serial.

Quando recebe:

```
1
```

ele inicia a sequência de movimentação do motor.

---

# Controle da ponte H L298N

A ponte H controla o sentido do motor utilizando dois pinos:

```
IN1
IN2
```

---

## Motor girando para frente

```cpp
IN1 = HIGH;
IN2 = LOW;
```

---

## Motor parado

```cpp
IN1 = LOW;
IN2 = LOW;
```

---

## Motor girando para trás

```cpp
IN1 = LOW;
IN2 = HIGH;
```

---

# Sequência de liberação

Ao receber o comando:

```
1
```

o Arduino executa:

```
Motor frente
      |
      | 500 ms
      ↓
Motor parado
      |
      | 3 segundos
      ↓
Motor reverso
      |
      | 500 ms
      ↓
Motor parado
```

Essa movimentação permite:

1. Empurrar/liberar o alimento;
2. Aguardar o mecanismo estabilizar;
3. Retornar o mecanismo à posição inicial.

---

# Configuração da porta serial

No código Python existe:

```python
arduino = serial.Serial("/dev/ttyUSB0", 9600)
```

Essa porta deve ser alterada conforme o computador utilizado.

---

## Linux

Verifique as portas disponíveis:

```bash
ls /dev/tty*
```

Exemplo:

```
/dev/ttyUSB0
```

---

## Windows

Abra:

```
Gerenciador de Dispositivos
        ↓
Portas (COM e LPT)
```

Exemplo:

```
COM3
```

Altere:

```python
arduino = serial.Serial("COM3",9600)
```

---

# Executando o projeto

## 1. Fazer upload do código Arduino

Abra a Arduino IDE:

```
Arduino IDE
    ↓
Selecionar placa:
Arduino Nano
    ↓
Selecionar porta
    ↓
Upload
```

---

## 2. Conectar o hardware

Verifique:

- Arduino conectado via USB;
- L298N alimentada;
- Motor conectado;
- GND compartilhado.

---

## 3. Executar o Python

Na pasta do projeto:

```bash
python main.py
```

Será aberta uma janela:

```
Detector de Gatos
```

Quando um gato for detectado:

```
🐱 Gato detectado!
🥣 Liberando comida...
```

O motor será acionado.

---

# Ajustes do sistema

## Tempo que o motor gira para frente

No Arduino:

```cpp
const unsigned long TEMPO_FRENTE = 500;
```

Aumentar:

```cpp
TEMPO_FRENTE = 1000;
```

faz o motor liberar mais comida.

---

## Tempo de retorno

Alterar:

```cpp
const unsigned long TEMPO_RE = 500;
```

---

## Pausa entre movimentos

Alterar:

```cpp
const unsigned long PAUSA = 3000;
```

---

# Problemas comuns

## Arduino não conecta

No Linux:

```bash
sudo chmod a+rw /dev/ttyUSB0
```

---

## Motor não gira

Verifique:

- alimentação da L298N;
- conexão dos fios do motor;
- GND comum entre Arduino e L298N;
- pinos IN1 e IN2.

---

## Arduino reinicia ao ligar o motor

Isso ocorre normalmente por falta de corrente.

Possíveis soluções:

- Alimentar o motor separadamente;
- Não usar a alimentação do Arduino para o motor;
- Utilizar capacitor próximo ao motor;
- Garantir GND comum.

---

## YOLO não detecta o gato

Possíveis melhorias:

- Melhorar iluminação;
- Aproximar a câmera;
- Utilizar modelo maior:

```python
YOLO("yolov8s.pt")
```

ou:

```python
YOLO("yolov8m.pt")
```

Modelos maiores possuem maior precisão, porém exigem mais processamento.

---

# Estrutura do projeto

```
dispenser-gatos/

│
├── python/
│   └── main.py
│
├── arduino/
│   └── dispenser.ino
│
├── yolov8n.pt
│
└── README.md
```

---

# Melhorias futuras

Possíveis melhorias:

- Sensor de peso para controlar quantidade liberada;
- Aplicativo para acompanhar alimentações;
- Banco de dados com histórico;
- Uso de Raspberry Pi para funcionamento independente;
- Modelo YOLO treinado especificamente para o ambiente;
- Sensor de nível de comida;
- Controle remoto via internet.

---
