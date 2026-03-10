import os
import re

def replace_in_files(directory, replacements):
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith(('.tsx', '.ts', '.py', '.toml', '.sql', '.html', '.json')):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    new_content = content
                    for old, new in replacements.items():
                        new_content = new_content.replace(old, new)
                    
                    if content != new_content:
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(new_content)
                        print(f"Updated: {file_path}")
                except Exception as e:
                    print(f"Error processing {file_path}: {e}")

replacements = {
    'KortixLoader': 'ReqalyLoader',
    'kortix-loader': 'reqaly-loader',
    'KortixComputer': 'ReqalyComputer',
    'kortix-computer': 'reqaly-computer',
    'KortixLogo': 'ReqalyLogo',
    'Kortix': 'Reqaly',
    'kortix': 'reqaly',
    'Suna': 'Reqaly',
    'suna': 'reqaly'
}

base_dir = r'c:\Users\PC\Desktop\suna-main'
replace_in_files(os.path.join(base_dir, 'apps', 'mobile'), replacements)
replace_in_files(os.path.join(base_dir, 'backend'), replacements)
replace_in_files(os.path.join(base_dir, 'packages'), replacements)
replace_in_files(os.path.join(base_dir, 'sdk'), replacements)
