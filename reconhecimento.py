import cv2
from deepface import DeepFace
import os

# --- Configurações ---
DB_PATH = "banco_de_dados"  # Pasta com fotos cadastradas
MODELO = "Facenet512"
DETECTOR = "opencv"
LIMIAR = 0.7

# --- Verificação inicial ---
if not os.path.exists(DB_PATH) or not os.listdir(DB_PATH):
    print(f"AVISO: A pasta '{DB_PATH}' está vazia ou não existe.")
    exit()

# --- Inicializa captura de vídeo ---
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Erro: Não foi possível abrir a câmera.")
    exit()

print("Reconhecimento facial iniciado. Pressione 'q' para sair.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    try:
        # Detecta e compara rostos
        dfs = DeepFace.find(
            img_path=frame,
            db_path=DB_PATH,
            model_name=MODELO,
            detector_backend=DETECTOR,
            enforce_detection=False,
            silent=True
        )

        if dfs and not dfs[0].empty:
            df = dfs[0]

            # Itera sobre todos os rostos encontrados
            for index, row in df.iterrows():
                identity = row['identity']
                distancia = row['distance']

                # Tenta pegar coordenadas do rosto, senão usa padrão
                x = row.get('source_x', 50)
                y = row.get('source_y', 50)
                w = row.get('source_w', 100)
                h = row.get('source_h', 100)

                # Decide cor e nome
                if distancia < LIMIAR:
                    nome = os.path.basename(identity).split('_')[0].capitalize()
                    cor = (0, 255, 0)  # Verde = conhecido
                else:
                    nome = "Desconhecido"
                    cor = (0, 0, 255)  # Vermelho = desconhecido

                # Desenha retângulo e escreve o nome
                cv2.rectangle(frame, (x, y), (x + w, y + h), cor, 2)
                cv2.putText(frame, f"{nome} ({distancia:.2f})", (x, y - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, cor, 2)

    except Exception:
        # Silencia erros quando nenhum rosto é detectado
        pass

    # Mostra o frame
    cv2.imshow("Reconhecimento Facial", frame)

    # Sai se apertar 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
