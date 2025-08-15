import cv2
import os

DB_PATH = "banco_de_dados"
os.makedirs(DB_PATH, exist_ok=True)

nome = input("Digite o nome do usuário: ").strip().capitalize()
quantidade = int(input("Quantas fotos deseja capturar? "))

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Erro: não foi possível abrir a câmera.")
    exit()

print("Posicione-se na câmera. Pressione 's' para salvar a foto, 'q' para sair.")

contador = 1
while contador <= quantidade:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Cadastro de Usuário", frame)
    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'):
        filename = f"{nome}_{contador}.jpg"
        cv2.imwrite(os.path.join(DB_PATH, filename), frame)
        print(f"Foto salva: {filename}")
        contador += 1
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("Cadastro concluído.")
