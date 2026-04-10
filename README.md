# Tutoria Digital PEI

Projeto em Flask + HTML/CSS/JS com layout do banner PEI no topo.

## Como usar

1. Crie o ambiente:

```bash
python -m venv .venv
```

2. Ative no PowerShell:

```bash
.\.venv\Scripts\Activate.ps1
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Crie um arquivo `.env` na pasta do projeto:

```env
MONGODB_URI=mongodb+srv://BICUDO:SENHA@bicudovps.xp8w91y.mongodb.net/tutoria_digital?retryWrites=true&w=majority&appName=BICUDOVPS
MONGODB_DB=tutoria_digital
```

5. Rode:

```bash
python app.py
```

6. Abra:

```text
http://127.0.0.1:5000
```

## O que já faz

- Banner igual ao layout enviado no topo
- Aba de Tutoria Individual
- Aba de Tutoria Coletiva
- Impressão pelo navegador
- Salvar JSON no PC
- Salvar no MongoDB
- Listar registros salvos do MongoDB

## Próxima melhoria sugerida

- login professor / gestão
- PDF mais fiel ao formulário original
- edição de registro salvo
- assinatura digital
