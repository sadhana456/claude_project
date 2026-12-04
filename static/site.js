{
  const EMAIL = 'techlab.classes@gmail.com';
  const copied = document.getElementById('copied');
  const copy = document.getElementById('copy');
  if (copy && copied) {
    copy.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(EMAIL); copied.textContent = 'Email copied. Paste it into your email app.'; }
      catch (e) { copied.textContent = 'Copy did not work here. The address is: ' + EMAIL; }
    });
  }
  document.addEventListener('click', e => {
    const a = e.target.closest('.ask-price');
    if (!a || !copied) return;
    copied.textContent = 'If your email app did not open, write to ' + EMAIL + ' and name the course: ' + a.dataset.course + '.';
  });
}
