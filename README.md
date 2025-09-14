# Projeto Simples de Youtube Downloader

Este é um projeto simples para baixar vídeos do YouTube usando a biblioteca pytubefix. Com ele, você pode facilmente baixar qualquer vídeo do YouTube na mais alta resolução disponível.

### Instalação e execução

Siga os passos abaixo para clonar o projeto e executá-lo em sua máquina local.

**1. Clonar o repositório**

Abra o seu terminal ou prompt de comando e execute.

```Bash
git clone https://github.com/imdarkcode/youtube_downloader
```

**2. Configurar o ambiente**

É uma boa prática usar um ambiente virtual para isolar as dependências do projeto.

```Bash
# Criar ambiente virtual
python -m venv .venv

# Ativar ambiente virtual
.venv\Scripts\activate
```

**3. Baixar bibliotecas**

Com o ambiente virtual ativado, instale todas as bibliotecas necessárias listadas no arquivo `requirements.txt`.

```Bash
pip install -r requirements.txt
```

**4. Execute o programa**

Com todas as configurações prontas, execute o script principal.

```Bash
python main.py
```

**5. Insira a URL do vídeo**

O vídeo será salvo na pasta `videos` dentro do diretório do projeto.

### Tecnologias utilizadas

- **Python:** Linguagem de programação.
- **Pytubefix:** Biblioteca para interagir com o YouTube.

