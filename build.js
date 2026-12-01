const fs = require('fs');
fs.mkdirSync('dist', { recursive: true });
const html = fs.readFileSync('src/index.html', 'utf8');
fs.writeFileSync('dist/index.html', html);
console.log('Built dist/index.html successfully');
