const fs = require('fs');
const path = require('path');

function replaceInFile(filePath) {
    try {
        const content = fs.readFileSync(filePath, 'utf8');
        let newContent = content.split('@agentpress/shared').join('@reqaly/shared');
        if (content !== newContent) {
            fs.writeFileSync(filePath, newContent, 'utf8');
            console.log(`Updated: ${filePath}`);
        }
    } catch (err) {
        console.error(`Error: ${filePath}: ${err.message}`);
    }
}

function walkDir(dir) {
    const list = fs.readdirSync(dir);
    list.forEach(file => {
        const filePath = path.join(dir, file);
        const stats = fs.statSync(filePath);
        if (stats.isDirectory()) {
            if (file !== 'node_modules' && file !== '.git') {
                walkDir(filePath);
            }
        } else {
            const ext = path.extname(file);
            if (['.tsx', '.ts', '.js', '.json'].includes(ext)) {
                replaceInFile(filePath);
            }
        }
    });
}

walkDir(path.join('c:\\Users\\PC\\Desktop\\suna-main', 'apps', 'mobile'));
