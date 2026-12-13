// The benchmark's guard, shared by realistic-mix.js and its test
// (node --test guard.test.mjs). Every request's address must be https, name
// a host on the allow list (the drill server's names) and carry no user,
// query or fragment; backbar.run and its subdomains are refused whatever
// the list says. A dry run may use http to a local machine only.
const LOCAL = ['localhost', '127.0.0.1', 'host.docker.internal'];
const URL_RE = /^(https?):\/\/([a-z0-9.-]+)(?::(\d{1,5}))?(\/[A-Za-z0-9._~\/%-]*)?$/;

export function hostOf(address, allow, dryRun) {
  const m = URL_RE.exec(String(address));
  if (!m) throw new Error('refused: the address must be a plain https URL with no user, query or fragment');
  const scheme = m[1];
  const host = m[2].replace(/\.+$/, '');
  if (host === 'backbar.run' || host.endsWith('.backbar.run')) {
    throw new Error('refused: this benchmark never runs against backbar.run; use a disposable drill server');
  }
  if (dryRun && LOCAL.includes(host)) return host;
  if (scheme !== 'https') throw new Error('refused: only https is allowed outside a local dry run');
  const list = (allow || []).map((h) => String(h).trim().toLowerCase().replace(/\.+$/, '')).filter(Boolean);
  if (!list.includes(host)) throw new Error("refused: the host is not on ALLOW_HOSTS, the drill server's names");
  return host;
}
