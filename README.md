# Auto_Email

Projeto simples de automação de envio de e-mails em Python utilizando o servidor SMTP do Gmail.

## Funcionalidades

- Monta uma mensagem em HTML.
- Envia a mensagem por meio do SMTP do Gmail.
- Lê remetente, destinatário e senha de variáveis de ambiente, sem armazenar credenciais no código.

## Tecnologias

- Python 3
- Bibliotecas padrão: `smtplib`, `email` e `os`

Não é necessário instalar dependências externas.

## Configuração

Antes de executar, configure estas variáveis de ambiente no seu sistema:

- `EMAIL_REMETENTE`: endereço Gmail usado para enviar.
- `EMAIL_DESTINATARIO`: endereço que receberá a mensagem.
- `EMAIL_SENHA`: senha de aplicativo do Gmail.

Para usar o Gmail, a Conta Google precisa estar configurada para permitir o método de autenticação utilizado e pode ser necessário criar uma senha de aplicativo. Nunca coloque senhas diretamente no arquivo Python ou no GitHub.

No Windows PowerShell, as variáveis podem ser definidas apenas para a sessão atual:

```powershell
$env:EMAIL_REMETENTE="seuemail@gmail.com"
$env:EMAIL_DESTINATARIO="destino@gmail.com"
$env:EMAIL_SENHA="sua-senha-de-aplicativo"
python emails.py
```

Substitua os valores de exemplo pelos seus dados. Evite compartilhar capturas de tela ou registros que mostrem a senha.

## Como executar

1. Instale o Python 3.
2. Configure as três variáveis de ambiente.
3. Abra o terminal na pasta do projeto.
4. Execute:

```bash
python emails.py
```

## Estrutura

```text
Auto_Email/
├── .gitignore
├── README.md
└── emails.py
```

## Segurança

Se uma senha ou token já foi enviado ao GitHub, revogue-o no serviço correspondente e gere outro. Apagar o segredo do arquivo atual não remove automaticamente versões antigas do histórico Git; a revogação é a medida imediata para invalidá-lo.
