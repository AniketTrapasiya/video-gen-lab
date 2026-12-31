// The app's top bar: one row of links to every screen, shown on each page that loads this module.
// Add a screen here and it appears everywhere. Pages that are driven headless (shots/, exports) do not load it.
const LINKS = [
  { href: '/', label: 'Studio', icon: '🎬' },
  { href: '/manga.html', label: 'Manga Studio', icon: '📖' },
  { href: '/src/library/library.html', label: 'Video Library', icon: '🎞️' },
  { href: '/src/publish/publish.html', label: 'Publish', icon: '🚀' },
  { href: '/src/song/song.html', label: 'Song preview', icon: '🎵' },
  { href: '/src/channel/channel.html', label: 'Channel', icon: '📊' },
  { href: '/src/schedule/schedule.html', label: 'Schedule', icon: '🗓️' },
];
const EXTRA = [{ href: '/shots/rank-zero/audition.html', label: 'Voice auditions' }];
// Screens that not every copy of the project includes: their link is removed when the page is absent.
const OPTIONAL = new Set(['/manga.html', '/src/song/song.html', '/src/schedule/schedule.html', ...EXTRA.map((e) => e.href)]);
const HEIGHT = 44;

const here = location.pathname === '/index.html' ? '/' : location.pathname;

const style = document.createElement('style');
style.textContent = `
  :root { --app-nav-h: ${HEIGHT}px; }
  body { padding-top: ${HEIGHT}px !important; }
  .app-nav {
    position: fixed; inset: 0 0 auto 0; height: ${HEIGHT}px; z-index: 1000;
    display: flex; align-items: center; gap: 4px; padding: 0 14px;
    background: rgba(10, 12, 17, 0.96); border-bottom: 1px solid #262b36;
    backdrop-filter: blur(8px);
    font: 13.5px/1 system-ui, sans-serif;
  }
  .app-nav .brand { font-weight: 700; color: #e9ecf2; margin-right: 14px; letter-spacing: .3px; white-space: nowrap; }
  .app-nav a {
    color: #a3abbc; text-decoration: none; padding: 7px 12px; border-radius: 8px;
    display: inline-flex; align-items: center; gap: 6px; white-space: nowrap;
  }
  .app-nav a:hover { color: #fff; background: #181c25; }
  .app-nav a.on { color: #fff; background: #1f2430; box-shadow: inset 0 -2px 0 #f5c84c; }
  .app-nav .gap { flex: 1; }
  .app-nav .extra a { font-size: 12.5px; }
  @media (max-width: 760px) { .app-nav .label { display: none; } .app-nav .brand { display: none; } }
`;
document.head.append(style);

const nav = document.createElement('nav');
nav.className = 'app-nav';
const link = ({ href, label, icon }) =>
  `<a href="${href}"${href === here ? ' class="on" aria-current="page"' : ''} title="${label}">${
    icon ? `<span>${icon}</span>` : ''
  }<span class="label">${label}</span></a>`;
nav.innerHTML = `<span class="brand">Video Gen Lab</span>${LINKS.map(link).join('')}<span class="gap"></span><span class="extra">${EXTRA.map(link).join('')}</span>`;
document.body.prepend(nav);

for (const a of nav.querySelectorAll('a')) {
  const href = a.getAttribute('href');
  if (!OPTIONAL.has(href) || href === here) continue;
  fetch(href, { method: 'HEAD' }).then(
    (res) => res.status === 404 && a.remove(),
    () => {}, // offline or blocked: keep the link
  );
}
