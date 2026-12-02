const katex = require('katex'); const fs = require('fs');
const xs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const out = xs.map(t => { try { return katex.renderToString(t, {throwOnError: true, output: 'html'}); } catch (e) { return 'ERR:' + e.message; } });
fs.writeFileSync(process.argv[3], JSON.stringify(out));
