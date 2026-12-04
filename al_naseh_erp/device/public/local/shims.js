// v17.7: the in-browser edition. The tier's own modules (src/server.js, src/db.js, src/fingerprint.js) run
// UNCHANGED in the page; the few Node modules they import are answered here, by the import map of
// local/index.html. Nothing here knows the ERP: it is a file system of the version's files, a SHA-256, a
// Buffer, and an HTTP server whose requests come from the page's own fetch (local/boot.js).

// ---------------------------------------------------------------- the files (node:fs)
// filled by boot.js before the tier is imported: '/app/versions/<v>/manifest.json' -> text
export const FILES = new Map();
const dirsOf = p => { const out = []; let d = p; while ((d = d.slice(0, d.lastIndexOf('/'))) && d) out.push(d); return out; };
export const fs = {
  existsSync: p => FILES.has(p) || [...FILES.keys()].some(k => dirsOf(k).includes(p)),
  readFileSync: (p, enc) => {
    if (!FILES.has(p)) throw Object.assign(new Error('ENOENT: ' + p), { code: 'ENOENT' });
    return FILES.get(p);
  },
  readdirSync: d => [...new Set([...FILES.keys()].filter(k => k.startsWith(d + '/'))
    .map(k => k.slice(d.length + 1).split('/')[0]))].sort(),
  mkdirSync: () => undefined,
};

// ---------------------------------------------------------------- paths (node:path, node:url)
// posix only; an engine address like idb://name keeps its double slash
const norm = p => {
  const scheme = /^[a-z]+:\/\//.exec(p);
  const head = scheme ? scheme[0] : (p.startsWith('/') ? '/' : '');
  const out = [];
  for (const s of p.slice(head.length).split('/')) {
    if (!s || s === '.') continue;
    if (s === '..') out.pop(); else out.push(s);
  }
  return head + out.join('/');
};
export const path = {
  sep: '/',
  join: (...ps) => norm(ps.filter(x => x !== '').join('/')),
  resolve: (...ps) => { let p = ''; for (const x of ps) p = x.startsWith('/') ? x : p + '/' + x; return norm(p); },
  dirname: p => { const n = norm(p); const i = n.lastIndexOf('/'); return i <= 0 ? '/' : n.slice(0, i); },
  basename: p => norm(p).split('/').pop(),
};
// every tier module is filed under /app/src, whatever URL served it (ROOT is /app)
export const url = { fileURLToPath: u => '/app/src/' + new URL(u).pathname.split('/').pop() };

// ---------------------------------------------------------------- Buffer and node:crypto
const enc = new TextEncoder(), dec = new TextDecoder();
export class Buffer extends Uint8Array {
  static from(x) { const u = typeof x === 'string' ? enc.encode(x) : x; const out = new Buffer(u.length); out.set(u); return out; }
  static concat(list) {
    const n = list.reduce((a, b) => a + b.length, 0), out = new Buffer(n);
    let at = 0;
    for (const b of list) { out.set(b, at); at += b.length; }
    return out;
  }
  toString() { return dec.decode(this); }
}
// SHA-256 (FIPS 180-4), synchronous, as createHash('sha256') is: the tier checks every file's hash
const K = new Uint32Array([
  0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5, 0xd807aa98,
  0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174, 0xe49b69c1, 0xefbe4786,
  0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da, 0x983e5152, 0xa831c66d, 0xb00327c8,
  0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967, 0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13,
  0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85, 0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819,
  0xd6990624, 0xf40e3585, 0x106aa070, 0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a,
  0x5b9cca4f, 0x682e6ff3, 0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7,
  0xc67178f2]);
export function sha256Hex(bytes) {
  const len = bytes.length, total = ((len + 9 + 63) >> 6) << 6;
  const m = new Uint8Array(total);
  m.set(bytes);
  m[len] = 0x80;
  const dv = new DataView(m.buffer);
  dv.setUint32(total - 8, Math.floor(len / 0x20000000));
  dv.setUint32(total - 4, (len << 3) >>> 0);
  const H = new Uint32Array([0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab,
                             0x5be0cd19]);
  const W = new Uint32Array(64);
  const r = (x, n) => (x >>> n) | (x << (32 - n));
  for (let o = 0; o < total; o += 64) {
    for (let i = 0; i < 16; i++) W[i] = dv.getUint32(o + 4 * i);
    for (let i = 16; i < 64; i++) {
      const s0 = r(W[i - 15], 7) ^ r(W[i - 15], 18) ^ (W[i - 15] >>> 3);
      const s1 = r(W[i - 2], 17) ^ r(W[i - 2], 19) ^ (W[i - 2] >>> 10);
      W[i] = (W[i - 16] + s0 + W[i - 7] + s1) >>> 0;
    }
    let [a, b, c, d, e, f, g, h] = H;
    for (let i = 0; i < 64; i++) {
      const t1 = (h + (r(e, 6) ^ r(e, 11) ^ r(e, 25)) + ((e & f) ^ (~e & g)) + K[i] + W[i]) >>> 0;
      const t2 = ((r(a, 2) ^ r(a, 13) ^ r(a, 22)) + ((a & b) ^ (a & c) ^ (b & c))) >>> 0;
      h = g; g = f; f = e; e = (d + t1) >>> 0; d = c; c = b; b = a; a = (t1 + t2) >>> 0;
    }
    H[0] += a; H[1] += b; H[2] += c; H[3] += d; H[4] += e; H[5] += f; H[6] += g; H[7] += h;
  }
  return [...H].map(x => x.toString(16).padStart(8, '0')).join('');
}
export const crypto = {
  createHash: algo => {
    if (algo !== 'sha256') throw new Error('only sha256 here');
    const parts = [];
    const h = { update: x => { parts.push(typeof x === 'string' ? enc.encode(x) : x); return h; },
                digest: form => { if (form !== 'hex') throw new Error('hex only'); return sha256Hex(Buffer.concat(parts)); } };
    return h;
  },
  timingSafeEqual: (a, b) => {
    if (a.length !== b.length) throw new RangeError('lengths differ');
    let d = 0;
    for (let i = 0; i < a.length; i++) d |= a[i] ^ b[i];
    return d === 0;
  },
};

// ---------------------------------------------------------------- node:http: the page is the client
export let HANDLER = null;
export const http = {
  createServer: handler => { const srv = { listen: (port, cb) => { HANDLER = handler; if (cb) cb(); return srv; } }; return srv; },
};
// one request through the tier's own handler; resolves with { status, headers, body }
export function request(method, url, headers = {}, body = null) {
  if (!HANDLER) return Promise.reject(new Error('the tier has not started'));
  const bytes = body === null || body === undefined ? [] : [enc.encode(typeof body === 'string' ? body : JSON.stringify(body))];
  const req = { method, url, socket: { remoteAddress: 'this-device' }, headers: Object.fromEntries(Object.entries(headers).map(([k, v]) => [k.toLowerCase(), v])),
                async *[Symbol.asyncIterator]() { for (const b of bytes) yield b; } };
  return new Promise(resolve => {
    let status = 200, head = {};
    const res = { writeHead: (s, h) => { status = s; head = h || {}; }, end: data => resolve({ status, headers: head, body: data ?? '' }) };
    HANDLER(req, res);
  });
}

// ---------------------------------------------------------------- pg: never used here (the engine is PGlite)
export const pg = { types: { setTypeParser: () => undefined },
                    Pool: class { constructor() { throw new Error('no PostgreSQL server in the in-browser edition'); } } };
