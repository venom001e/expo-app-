const fs = require('fs');
const path = require('path');

const replacements = {
    'KortixLoader': 'ReqalyLoader',
    'kortix-loader': 'reqaly-loader',
    'KortixComputer': 'ReqalyComputer',
    'kortix-computer': 'reqaly-computer',
    'KortixLogo': 'ReqalyLogo',
    'Kortix': 'Reqaly',
    'kortix': 'reqaly',
    'Suna': 'Reqaly',
    'suna': 'reqaly'
};

function replaceInFile(filePath) {
    try {
        const content = fs.readFileSync(filePath, 'utf8');
        let newContent = content;
        for (const [oldStr, newStr] of Object.entries(replacements)) {
            newContent = newContent.split(oldStr).join(newStr);
        }
        if (content !== newContent) {
            fs.writeFileSync(filePath, newContent, 'utf8');
            console.log(`Updated: ${filePath}`);
        }
    } catch (err) {
        console.error(`Error processing ${filePath}: ${err}`);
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
            if (['.tsx', '.ts', '.py', '.toml', '.sql', '.html', '.json'].includes(ext)) {
                replaceInFile(filePath);
            }
        }
    });
}

const baseDir = 'c:\\Users\\PC\\Desktop\\suna-main';
['apps/mobile', 'backend', 'packages', 'sdk'].forEach(subDir => {
    const fullPath = path.join(baseDir, subDir);
    if (fs.existsSync(fullPath)) {
        walkDir(fullPath);
    }
});
