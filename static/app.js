function qs(sel) { return document.querySelector(sel); }
function qsa(sel) { return [...document.querySelectorAll(sel)]; }

qsa('.tab').forEach(btn => {
  btn.addEventListener('click', () => {
    qsa('.tab').forEach(b => b.classList.remove('active'));
    qsa('.panel').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    qs('#' + btn.dataset.tab).classList.add('active');
  });
});

function formToObject(formId) {
  const fd = new FormData(document.getElementById(formId));
  return Object.fromEntries(fd.entries());
}

function baixarJSON(nomeArquivo, dados) {
  const blob = new Blob([JSON.stringify(dados, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = nomeArquivo;
  a.click();
  URL.revokeObjectURL(a.href);
}

function salvarLocal(tipo) {
  const dados = tipo === 'individual' ? formToObject('formIndividual') : formToObject('formColetiva');
  dados.tipo = tipo;
  dados.salvo_em = new Date().toISOString();
  localStorage.setItem('tutoria_' + tipo, JSON.stringify(dados));
  baixarJSON(`tutoria_${tipo}.json`, dados);
  alert('Salvo no PC e no navegador.');
}

async function salvarMongo(tipo) {
  const dados = tipo === 'individual' ? formToObject('formIndividual') : formToObject('formColetiva');
  const resp = await fetch(`${window.APP_CONFIG.salvarBase}/${tipo}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(dados)
  });
  const json = await resp.json();
  if (!resp.ok) {
    alert(json.erro || 'Erro ao salvar no MongoDB.');
    return;
  }
  alert('Salvo no MongoDB. ID: ' + json.id);
}

async function listarMongo(tipo) {
  const lista = qs('#listaRegistros');
  lista.innerHTML = 'Carregando...';
  const resp = await fetch(`${window.APP_CONFIG.salvarBase}/${tipo}`);
  const dados = await resp.json();
  if (!Array.isArray(dados) || dados.length === 0) {
    lista.innerHTML = '<div class="card-registro">Nenhum registro encontrado.</div>';
    return;
  }
  lista.innerHTML = dados.map(item => `
    <div class="card-registro">
      <strong>${tipo === 'individual' ? (item.nome || 'Sem nome') : (item.tema || 'Sem tema')}</strong><br>
      <small>ID: ${item._id}</small><br>
      <small>Criado em: ${item.criado_em || '-'}</small>
    </div>
  `).join('');
}

(async function carregarStatus() {
  try {
    const resp = await fetch(window.APP_CONFIG.statusUrl);
    const json = await resp.json();
    qs('#mongoStatus').textContent = json.mongo_status;
  } catch (e) {
    qs('#mongoStatus').textContent = 'não verificado';
  }
})();
