from ultralytics import YOLO
import cv2
import serial
import time

# ==========================
# CONFIGURAÇÕES
# ==========================

arduino = serial.Serial("/dev/ttyUSB0", 9600)

# Espera o Arduino inicializar
time.sleep(2)

# Carrega o modelo YOLO
model = YOLO("yolov8n.pt")

# Abre a webcam
camera = cv2.VideoCapture(0)

# Tempo mínimo entre alimentações
COOLDOWN = 30  # segundos

# Variáveis de controle
ultimo_dispensado = 0
gato_ja_detectado = False

print("Sistema iniciado.")

while True:

    ret, frame = camera.read()

    if not ret:
        break

    resultados = model(frame, verbose=False)

    encontrou_gato = False

    # Procura pela classe "cat"
    for r in resultados:
        for box in r.boxes:

            classe = int(box.cls[0])
            nome = model.names[classe]

            if nome == "cat":
                encontrou_gato = True

                # Desenha a caixa
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)
                cv2.putText(frame,
                            "GATO",
                            (x1, y1-10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.7,
                            (0,255,0),
                            2)

    agora = time.time()

    # Só dispara quando o gato APARECE
    if encontrou_gato and not gato_ja_detectado:

        # Verifica cooldown
        if (agora - ultimo_dispensado) >= COOLDOWN:

            print("🐱 Gato detectado!")
            print("🥣 Liberando comida...")

            arduino.write(b'1')

            ultimo_dispensado = agora

        # Marca que já existe um gato na cena
        gato_ja_detectado = True

    # Quando o gato sair da imagem,
    # o sistema fica pronto para detectar outro.
    elif not encontrou_gato:

        gato_ja_detectado = False

    cv2.imshow("Detector de Gatos", frame)

    tecla = cv2.waitKey(1)

    if tecla == 27:   # ESC
        break

camera.release()
cv2.destroyAllWindows()
arduino.close()