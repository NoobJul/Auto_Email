# Auto_Email

Projeto simples de automação de envio de e-mails em Python utilizando o servidor SMTP do Gmail.

## Funcionalidades

- Monta uma mensagem em HTML.
- Envia a mensagem por meio do SMTP do Gmail.
- Solicita o e-mail remetente e o destinatário durante a execução.
- Solicita a senha de aplicativo sem exibi-la enquanto é digitada.
- Não mantém e-mails ou senhas gravados no código.

## Tecnologias

- Python 3
- Bibliotecas padrão: `smtplib`, `email` e `getpass`

Não é necessário instalar dependências externas.

## Como executar

1. Instale o Python 3.
2. Abra o terminal na pasta do projeto.
3. Execute:

```bash
python emails.py
```

4. Informe o e-mail Gmail que enviará a mensagem.
5. Informe o endereço que receberá a mensagem.
6. Digite a senha de aplicativo do Gmail. Ela não será exibida no terminal enquanto você digita.

Para usar o Gmail, pode ser necessário ativar a verificação em duas etapas e criar uma senha de aplicativo na Conta Google. Não use a senha normal da sua conta.

## Estrutura

```text
Auto_Email/
├── .gitignore
├── README.md
└── emails.py
```

## Segurança

As credenciais são solicitadas somente durante a execução e não são salvas pelo programa. Nunca coloque senhas diretamente no arquivo Python ou no GitHub.

Se uma senha ou token já foi enviado ao GitHub, revogue-o no serviço correspondente. Apagar o segredo do arquivo atual não remove automaticamente versões antigas do histórico Git; a revogação é a medida imediata para invalidá-lo.
