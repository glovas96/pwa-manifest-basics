const status = document.getElementById('status');
const installBtn = document.getElementById('install');

let deferredPrompt;

window.addEventListener('beforeinstallprompt', (event) => {
  event.preventDefault();
  deferredPrompt = event;
  installBtn.hidden = false;
  status.textContent = 'beforeinstallprompt пойман — можно вызвать prompt()';
});

installBtn.addEventListener('click', async () => {
  if (!deferredPrompt) return;
  deferredPrompt.prompt();
  const { outcome } = await deferredPrompt.userChoice;
  status.textContent = `userChoice: ${outcome}`;
  deferredPrompt = null;
  installBtn.hidden = true;
});

window.addEventListener('appinstalled', () => {
  status.textContent = 'appinstalled event';
});

if ('serviceWorker' in navigator) {
  navigator.serviceWorker.register('/sw.js').catch(() => {
    status.textContent += ' (sw optional — для install нужен https/localhost)';
  });
}