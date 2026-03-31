# API de Agenda Pessoal - Django REST

Uma API REST para gerenciar itens de uma agenda pessoal, desenvolvida com Django e Django REST Framework.

## Tema do Sistema

**Agenda Pessoal** - Sistema para gerenciar compromissos e atividades do dia a dia como academia, almoço, reuniões, consultas dentárias e esportes.

## Funcionalidades Esperadas

- Listar todos os itens da agenda em formato JSON.
- Filtrar itens por status (Pendente ou Concluído).
- Acessar o painel administrativo (Django Admin) para gerenciar itens.
- Visualizar informações detalhadas de cada item.

## Dados Armazenados

Cada item da agenda contém:
- **Título**: Identificação do compromisso (CharField, até 200 caracteres).
- **Descrição**: Detalhes adicionais (TextField, opcional).
- **Categoria**: Tipo de compromisso com opções (CharField com choices):
  - Academia
  - Almoço
  - Reunião
  - Dentista
  - Basquete
- **Status**: Situação do item (CharField com choices):
  - Pendente (padrão)
  - Concluído
- **Data de criação**: Timestamp automático.
- **Data de atualização**: Timestamp automático.

## Tecnologias Utilizadas

- Django 6.0.3
- Django REST Framework 3.17.1
- SQLite
- Python 3.13

## Como Executar

### Pré-requisitos
- Python 3.8 ou superior

### Instalação

1. Navegue até o diretório do projeto:
   ```bash
   cd trabalho-p1-backend
   ```

2. Crie um ambiente virtual:
   ```bash
   python -m venv venv
   ```

3. Ative o ambiente virtual:
   - Windows: `venv\Scripts\activate.bat`
   - Linux/macOS: `source venv/bin/activate`

4. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

5. Execute as migrações:
   ```bash
   python manage.py migrate
   ```

6. Crie um superuser:
   ```bash
   python manage.py createsuperuser
   ```

7. Inicie o servidor:
   ```bash
   python manage.py runserver
   ```

O servidor estará disponível em `http://127.0.0.1:8000/`.

## Django Admin

Acesse `http://127.0.0.1:8000/admin/` para gerenciar os itens da agenda.

**Credenciais**:
- **Usuário**: `admin`
- **Senha**: `admin123`

## Rotas da API

### GET - Listar todos os itens
**Endpoint**: `/api/agenda/`

Retorna todos os itens em formato JSON usando o ORM do Django.

```bash
curl http://127.0.0.1:8000/api/agenda/
```

### GET - Filtrar por status
**Endpoint**: `/api/agenda/filtrada/?status=pendente`

Filtra itens por status específico (pendente ou concluido).

```bash
curl "http://127.0.0.1:8000/api/agenda/filtrada/?status=pendente"
```

## Autor

Desenvolvido como trabalho prático da Universidade de Vassouras.
