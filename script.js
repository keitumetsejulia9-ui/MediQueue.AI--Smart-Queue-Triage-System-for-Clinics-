async function getAffirmation() {
  const res = await fetch('/api/affirmation');
  const data = await res.json();
  document.getElementById('message').innerText = data.affirmation;
}

async function getTip() {
  const res = await fetch('/api/tip');
  const data = await res.json();
  document.getElementById('message').innerText = data.tip;
}

