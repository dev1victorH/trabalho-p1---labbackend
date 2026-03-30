const express = require('express');
const app = express();
const port = 3000;

// Middleware para interpretar JSON
app.use(express.json());

// Armazenamento em memória para itens da agenda
let agenda = [
  { id: 1, title: 'Academia na manhã', description: 'Treino de musculação' },
  { id: 2, title: 'Horário de almoço', description: 'Almoço com colegas' },
  { id: 3, title: 'Reunião', description: 'Reunião de projeto' },
  { id: 4, title: 'Dentista', description: 'Consulta odontológica' },
  { id: 5, title: 'Basquete', description: 'Jogo de basquete' }
];

// Rotas

// Página inicial
app.get('/', (req, res) => {
  res.send('Bem-vindo à API de Agenda Pessoal! Use /agenda para gerenciar seus itens.');
});

// Listar todos os itens da agenda
app.get('/agenda', (req, res) => {
  res.json(agenda);
});

// Criar um novo item na agenda
app.post('/agenda', (req, res) => {
  const { title, description } = req.body;
  if (!title) {
    return res.status(400).json({ error: 'Título é obrigatório' });
  }
  const newItem = {
    id: agenda.length + 1,
    title,
    description: description || ''
  };
  agenda.push(newItem);
  res.status(201).json(newItem);
});

// Atualizar um item da agenda
app.put('/agenda/:id', (req, res) => {
  const { id } = req.params;
  const { title, description } = req.body;
  const item = agenda.find(i => i.id === parseInt(id));
  if (!item) {
    return res.status(404).json({ error: 'Item não encontrado' });
  }
  if (!title) {
    return res.status(400).json({ error: 'Título é obrigatório' });
  }
  item.title = title;
  item.description = description || item.description;
  res.json(item);
});

// Deletar um item da agenda
app.delete('/agenda/:id', (req, res) => {
  const { id } = req.params;
  const itemIndex = agenda.findIndex(i => i.id === parseInt(id));
  if (itemIndex === -1) {
    return res.status(404).json({ error: 'Item não encontrado' });
  }
  agenda.splice(itemIndex, 1);
  res.status(204).send();
});

// Iniciar o servidor
app.listen(port, () => {
  console.log(`Servidor rodando em http://localhost:${port}`);
});