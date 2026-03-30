# Personal Agenda API

Oi! Este é um projeto simples de uma API para gerenciar sua agenda pessoal. Feito com Node.js e Express, serve para criar, listar, atualizar e deletar itens da agenda. Tudo fica guardado na memória, então ao reiniciar o servidor, os itens somem. Já vem com alguns itens pré-carregados, como academia, almoço, reunião, dentista e basquete.

## Como usar

1. Primeiro, instale as dependências:
   ```
   npm install
   ```

2. Depois, rode o servidor:
   ```
   node index.js
   ```

3. Abra o navegador e vá para `http://localhost:3000/`. Você verá uma mensagem de boas-vindas.

## Rotas disponíveis

- **GET /agenda**: Mostra todos os itens da agenda.
- **POST /agenda**: Cria um novo item. Envie um JSON como `{"title": "Meu compromisso", "description": "Detalhes aqui"}`.
- **PUT /agenda/:id**: Atualiza um item. Mude o título ou descrição enviando `{"title": "Novo título", "description": "Nova descrição"}`.
- **DELETE /agenda/:id**: Apaga um item pelo ID.

Use ferramentas como Postman ou até o terminal com curl para testar. Por exemplo:
```
curl http://localhost:3000/agenda
```

É isso! Bem simples, né? Se quiser melhorar ou adicionar mais coisas, é só mexer no código.