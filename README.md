# Reconhecimento Facial com Cadastro de Usuários

Este projeto realiza **reconhecimento facial em tempo real** utilizando a webcam, com possibilidade de **cadastrar múltiplos usuários** e salvar seus rostos para identificação futura.

## 🚀 Funcionalidades
- Captura de imagem para cadastro de novos usuários.
- Associação do rosto com o nome informado.
- Reconhecimento facial em tempo real pela webcam.
- Suporte para múltiplos usuários cadastrados.
- Comparação baseada em distância vetorial usando DeepFace.

## 📂 Estrutura de Pastas


> **Importante:** A pasta `banco_de_dados/` **não é enviada para o repositório** por motivos de privacidade.  
> Você deve criar esta pasta manualmente na primeira vez que rodar o projeto.

## 🛠 Tecnologias Utilizadas
- Python 3.11+
- [DeepFace](https://github.com/serengil/deepface)
- OpenCV (cv2)
- TensorFlow
- NumPy

## 📋 Pré-requisitos
Certifique-se de ter o Python instalado.  
Para verificar:
```bash
python --version

📦 Instalação

Clone este repositório:

git clone https://github.com/Barbaralampert97/Reconhecimento-facial.git
cd Reconhecimento-facial

Crie um ambiente virtual (opcional, mas recomendado):
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

Instale as dependências:

pip install -r requirements.txt

Crie a pasta para salvar os rostos cadastrados:

mkdir banco_de_dados

Para cadastrar um usuário:

python reconhecimento.py --cadastrar

Digite o nome quando solicitado e a foto será salva na pasta banco_de_dados/.

Para rodar o reconhecimento facial:

python reconhecimento.py

O sistema irá identificar rostos conhecidos e exibir o nome na tela.

🔒 Privacidade

Este projeto não envia fotos para a internet.
Todas as imagens ficam armazenadas localmente na pasta banco_de_dados/, que é ignorada pelo GitHub através do .gitignore.

📄 Licença

Este projeto está sob a licença MIT.