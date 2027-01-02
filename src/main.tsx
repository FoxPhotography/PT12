import { createRoot } from 'react-dom/client';
import { BrowserRouter } from 'react-router-dom';
import './styles/pt-hub.css';
import App from './App';

const RELOAD_GUARD_KEY = 'pivot_reloaded_build';

async function clearStaleCaches() {
  try {
    if ('serviceWorker' in navigator) {
      const regs = await navigator.serviceWorker.getRegistrations();
      await Promise.all(regs.map(r => r.unregister()));
    }
  } catch {
    // ignore
  }
  try {
    if ('caches' in window) {
      const keys = await window.caches.keys();
      await Promise.all(keys.map(k => window.caches.delete(k)));
    }
  } catch {
    // ignore
  }
}

function forceFreshReload(targetBuildId: string) {
  try {
    if (sessionStorage.getItem(RELOAD_GUARD_KEY) === targetBuildId) return;
    sessionStorage.setItem(RELOAD_GUARD_KEY, targetBuildId);
  } catch {
    // ignore storage errors
  }
  clearStaleCaches().finally(() => {
    const url = new URL(window.location.href);
    url.searchParams.set('_v', targetBuildId);
    window.location.replace(url.toString());
  });
}

// Strip temporary cache-bust query parameter once the fresh build has loaded
try {
  const curUrl = new URL(window.location.href);
  if (curUrl.searchParams.has('_v')) {
    curUrl.searchParams.delete('_v');
    const clean = `${curUrl.pathname}${curUrl.search}${curUrl.hash}`;
    window.history.replaceState(window.history.state, '', clean);
  }
} catch {
  // ignore
}

let lastCheckAt = 0;
async function checkForNewDeploy(force = false) {
  if (import.meta.env.DEV) return;
  const now = Date.now();
  if (!force && now - lastCheckAt < 25000) return;
  lastCheckAt = now;
  try {
    const res = await fetch(`/version.json?t=${now}`, { cache: 'no-store' });
    if (!res.ok) return;
    const data = (await res.json()) as { buildId?: string };
    if (data.buildId && data.buildId !== __APP_BUILD_ID__) {
      forceFreshReload(data.buildId);
    }
  } catch {
    // offline or transient network error — keep current view working
  }
}

// Ensure any legacy Service Workers / caches are cleaned up and check for fresh deploy
clearStaleCaches();
checkForNewDeploy(true);

window.addEventListener('pageshow', evt => {
  if (evt.persisted) {
    checkForNewDeploy(true);
  }
});

document.addEventListener('visibilitychange', () => {
  if (document.visibilityState === 'visible') {
    checkForNewDeploy(false);
  }
});

// Auto-recover if an open older tab tries to load a lazy chunk replaced by a newer deploy
window.addEventListener('vite:preloadError', evt => {
  evt.preventDefault();
  forceFreshReload(`chunk_${Date.now().toString(36)}`);
});

const rootEl = document.getElementById('root');
if (rootEl) {
  createRoot(rootEl).render(
    <BrowserRouter>
      <App />
    </BrowserRouter>
  );
}
