document.getElementById('btnDocs').addEventListener('click', () => {
  alert('Tu as cliqué sur Voir documentation !');
  // Or open the docs in a new tab:
  window.open('https://example.com/docs', '_blank');
});

document.getElementById('btnAsk').addEventListener('click', () => {
  alert('Tu peux poser ta question dans le chatbot à droite.');
});

document.getElementById('btnSupport').addEventListener('click', () => {
  alert('Contacte support@jesa.com ou appelle le +212 5 00 00 00 00.');
});
