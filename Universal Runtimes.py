Quero criar um sistema chamado Universal Runtimes onde possa baixar aplicativos como apk e execultaveis em qualquer sistema operacional um app de vdd crie uma ideia de como isso pode ser realizada o .unr
Universal Runtimes (.unr) - Conceito de Sistema Universal de Aplicações

Excelente ideia! Vou elaborar um conceito técnico completo para o Universal Runtimes (.unr).
Conceito Central

O .unr seria um formato de pacote universal que encapsula aplicações com suas dependências e um runtime adaptativo que detecta e executa em qualquer sistema operacional.
Arquitetura Proposta
1. Estrutura do Pacote .unr

aplicativo.unr
├── manifest.json          # Metadados e configurações
├── bytecode/             # Código intermediário (WASM ou bytecode próprio)
│   ├── app.wasm
│   └── modules/
├── assets/               # Recursos (imagens, sons, etc)
├── native/               # Binários nativos opcionais por plataforma
│   ├── linux-x64/
│   ├── windows-x64/
│   ├── macos-arm64/
│   └── android-arm/
├── runtime/              # Runtime específico da app
│   └── libs/
└── signature.unr         # Assinatura digital

2. Sistema de Camadas

┌─────────────────────────────────────┐
│     Aplicação .unr                  │
├─────────────────────────────────────┤
│  Universal Runtime Engine (URE)     │
│  - Interpretador/JIT                │
│  - Gerenciador de Recursos          │
│  - API Abstraction Layer            │
├─────────────────────────────────────┤
│  Platform Adapter                   │
│  - Linux → GTK/Wayland              │
│  - Windows → Win32/UWP              │
│  - macOS → Cocoa                    │
│  - Android → Android SDK            │
│  - iOS → UIKit                      │
├─────────────────────────────────────┤
│     Sistema Operacional Nativo      │
└─────────────────────────────────────┘

3. manifest.json Exemplo
json

{
  "unr_version": "1.0",
  "app": {
    "id": "com.example.myapp",
    "name": "Meu Aplicativo",
    "version": "1.0.0",
    "entry_point": "bytecode/app.wasm"
  },
  "runtime": {
    "engine": "wasm",
    "min_version": "1.0",
    "features": ["filesystem", "network", "gpu"]
  },
  "platforms": {
    "linux": { "native": "native/linux-x64/lib.so" },
    "windows": { "native": "native/windows-x64/lib.dll" },
    "android": { "native": "native/android-arm/lib.so" }
  },
  "permissions": [
    "storage.read",
    "network.http",
    "camera.access"
  ],
  "dependencies": [
    "unr://stdlib/ui@2.1",
    "unr://stdlib/crypto@1.5"
  ]
}

Componentes Principais
4. Universal Runtime Engine (URE)

Funções:

    Descompactar e validar o pacote .unr
    Detectar o sistema operacional e arquitetura
    Carregar o bytecode/WASM apropriado
    Prover APIs unificadas para:
        Interface gráfica (UI abstrata)
        Sistema de arquivos (sandboxed)
        Rede
        Hardware (câmera, GPS, sensores)
        Multimídia

5. Tecnologias Base

Opção A: WebAssembly (WASM)

    Código compilado para WASM
    Portável e performático
    Suporte crescente em todas as plataformas
    WASI para chamadas de sistema

Opção B: Bytecode Próprio

    JIT compilation para código nativo
    Controle total sobre otimizações
    Similar à JVM/CLR

Recomendação: Híbrido

    WASM como padrão
    Bytecode próprio para recursos avançados
    Fallback para binários nativos quando necessário

6. API Abstraction Layer
javascript

// Exemplo de API unificada
unr.ui.createWindow({
  title: "Meu App",
  width: 800,
  height: 600
})

unr.filesystem.readFile("/documents/file.txt")
  .then(content => console.log(content))

unr.network.fetch("https://api.example.com/data")
  .then(response => response.json())

7. Sistema de Instalação
bash

# Instalar o runtime UNR
curl -sSL https://unr.io/install | sh

# Instalar aplicação
unr install aplicativo.unr

# Executar
unr run com.example.myapp

# Ou associação de arquivo
./aplicativo.unr  # Executa automaticamente

Desafios e Soluções
Desafio 1: Performance

Solução: JIT compilation + caching de código nativo
Desafio 2: APIs Diferentes

Solução: Abstração de alto nível + adaptadores específicos
Desafio 3: Segurança

Solução:

    Sandboxing obrigatório
    Sistema de permissões granular
    Assinaturas digitais
    Store com verificação

Desafio 4: Tamanho dos Pacotes

Solução:

    Compartilhamento de runtimes comuns
    Compressão agressiva
    Download sob demanda de recursos

Roadmap de Implementação
Fase 1: MVP

    Runtime básico para Linux/Windows
    Suporte a WASM
    APIs fundamentais (UI, filesystem)
    Ferramenta de empacotamento

Fase 2: Expansão

    Suporte Android/iOS
    APIs completas
    Store de aplicações
    Developer tools

Fase 3: Otimização

    JIT avançado
    GPU acceleration
    Hot reload
    Debugging tools

Ferramentas Desenvolvedor
bash

# CLI para desenvolvedores
unr-dev create myapp
unr-dev build --target all
unr-dev package myapp.unr
unr-dev sign myapp.unr --key private.key
unr-dev publish myapp.unr

Vantagens do .unr

✅ Write Once, Run Anywhere (real) ✅ Segurança por design (sandbox) ✅ Updates automáticos ✅ Menor custo de desenvolvimento ✅ Store unificada ✅ Menor fragmentação
Comparação com Tecnologias Existentes

Tecnologia	Portabilidade	Performance	Ecosistema
.unr	⭐⭐⭐⭐⭐	⭐⭐⭐⭐	🆕
Electron	⭐⭐⭐⭐	⭐⭐	⭐⭐⭐⭐⭐
Flutter	⭐⭐⭐⭐	⭐⭐⭐⭐	⭐⭐⭐⭐
Java/JVM	⭐⭐⭐⭐	⭐⭐⭐	⭐⭐⭐⭐⭐
Nativo	⭐	⭐⭐⭐⭐⭐	⭐⭐⭐⭐⭐

Este é um projeto ambicioso mas viável! A chave é começar simples (WASM + APIs básicas) e expandir gradualmente. Quer que eu elabore alguma parte específica, como a implementação do runtime engine ou o formato do bytecode?

crie os arquivos para pode rodar e cmd apra transformar po exemplo arquivoos pyhton java ou html em apps
unr-cli.py - Ferramenta CLI UNR
Código 

Agora vou criar exemplos de aplicações para testar:
exemplo_app.py - Aplicação Python de Exemplo
Código 

agora melhore para ele empocatr qualquer uma dessas linguagens em um pacote especifico que ao baixar em qualquer sistema operacinal ele baixe o app de vdd como se fosse um apk ou exe vc aperta no app e roda
Fazendo edições...
Código ∙ Versão 2 

Continuar
unr-cli.py - Ferramenta CLI UNR
Código ∙ Versão 3 

Agora vou criar um guia completo de instalação e uso:
GUIA_COMPLETO.md - Manual do Universal Runtimes
Documento 

Agora vou criar scripts de teste rápido:
teste_rapido.sh - Script de Teste Universal
Código 

1️⃣ Como vai funcionar
1. Você passa uma URL do app (por exemplo, um .zip, .unr, .py ou .jar).
2. O launcher baixa o arquivo para uma pasta temporária.
3. Extrai se for um pacote zip/unr.
4. Verifica dependências (Python, Node, Java, etc.).
5. Executa o app.
2️⃣ Requisitos
* Python 3.6+ (para ser o runtime universal).
* Internet disponível para baixar o arquivo.
* requests ou urllib para baixar o app.
* Permissões de escrita na pasta temporária do usuário.
3️⃣ Exemplo de launcher que baixa e executa

#!/usr/bin/env python3
import os
import sys
import platform
import zipfile
from pathlib import Path
import subprocess
import requests

def download_app(url, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    print(f"⬇️  Baixando app de {url}...")
    r = requests.get(url, stream=True)
    if r.status_code != 200:
        print(f"❌ Erro ao baixar: {r.status_code}")
        return False
    with open(dest, 'wb') as f:
        for chunk in r.iter_content(1024):
            f.write(chunk)
    print(f"✅ Baixado em {dest}")
    return True

def extract_zip(zip_path, extract_to):
    print(f"📦 Extraindo {zip_path}...")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_to)
    print(f"✅ Extraído em {extract_to}")

def run_app(app_path):
    ext = app_path.suffix.lower()
    if ext == ".py":
        subprocess.run([sys.executable, str(app_path)])
    elif ext == ".jar":
        subprocess.run(["java", "-jar", str(app_path)])
    elif ext in [".html", ".htm"]:
        import webbrowser
        webbrowser.open(app_path.absolute().as_uri())
    elif ext == ".unr":
        # Extrair e rodar UNR
        temp_dir = Path(".unr_runtime")
        if temp_dir.exists():
            import shutil
            shutil.rmtree(temp_dir)
        temp_dir.mkdir()
        with zipfile.ZipFile(app_path, 'r') as zipf:
            zipf.extractall(temp_dir)
        launcher = temp_dir / "run.py"
        if launcher.exists():
            subprocess.run([sys.executable, str(launcher)], cwd=temp_dir)
        else:
            print("❌ Launcher UNR não encontrado")
    else:
        print(f"❌ Tipo de app não suportado: {ext}")

def main():
    if len(sys.argv) < 2:
        print("Uso: python3 launcher.py <URL_DO_APP>")
        sys.exit(1)

    url = sys.argv[1]
    filename = url.split("/")[-1]
    temp_path = Path(".downloaded_apps") / filename

    if download_app(url, temp_path):
        run_app(temp_path)

if __name__ == "__main__":
    main()

✅ Como funciona
1. Salve o código acima como launcher.py.
2. Execute:

python3 launcher.py https://meusite.com/meu_app.unr

    O script vai:
        Baixar o arquivo.
        Extrair se for .zip ou .unr.
        Rodar dependendo da extensão (.py, .jar, .html, .unr). Se você quiser, eu posso adaptar isso direto para o UNR original, de forma que ele consiga baixar apps .unr e rodar em qualquer sistema automaticamente, e sem depender de qualquer que seja lingaugem d eporgramaço quero que ele transforma em uma lingaugem de qualuqe sistema entende e vira um app comum e tbm coloca para o c e c++ tbm poerem ser unr

Fazendo edições...
Código ∙ Versão 4 

Continuar
unr-cli.py - Ferramenta CLI UNR
Código ∙ Versão 5 

Agora vou criar exemplos de código C e C++ para teste:
exemplo.c - Aplicação C de Exemplo
Código 

Agora vou criar um guia de uso completo atualizado:
GUIA_COMPLETO_v2.md - Manual Completo Universal Runtimes
Documento 

Vejo os problemas! Vou corrigir todos os erros de encoding do Windows e o problema de extração. Vou criar uma versão corrigida:
Fazendo edições...
Código ∙ Versão 6 

Continuar
unr-cli.py - Ferramenta CLI UNR
Código 

Perfeito! Agora vou criar um guia rápido de como usar no Windows:
GUIA_WINDOWS.md - Guia Rápido para Windows
Documento 


#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Universal Runtimes CLI - Sistema completo para criar e executar aplicações universais .unr
Baixa, compila e executa apps de qualquer linguagem em qualquer sistema operacional
"""

import os
import sys
import json
import zipfile
import argparse
import hashlib
import shutil
import platform
import subprocess
import urllib.request
import tempfile
from pathlib import Path
from datetime import datetime

VERSION = "2.0.1"

# Template do launcher universal com download
LAUNCHER_SCRIPT = """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Universal Runtime Launcher com Download Automatico
import os
import sys
import json
import zipfile
import platform
import subprocess
import urllib.request
import tempfile
from pathlib import Path

class UNRLauncher:
    def __init__(self, url=None):
        self.base_dir = Path(__file__).parent
        self.temp_dir = self.base_dir / ".unr_runtime"
        self.os_type = platform.system().lower()
        self.arch = platform.machine().lower()
        self.url = url
        
    def download_app(self, url):
        print(f"Baixando aplicacao de: {url}")
        filename = url.split('/')[-1]
        dest = self.base_dir / filename
        
        try:
            urllib.request.urlretrieve(url, dest, reporthook=self.download_progress)
            print(f"\\nDownload concluido: {dest}")
            return dest
        except Exception as e:
            print(f"\\nErro ao baixar: {e}")
            return None
    
    def download_progress(self, count, block_size, total_size):
        percent = int(count * block_size * 100 / total_size)
        sys.stdout.write(f"\\rProgresso: {percent}% ")
        sys.stdout.flush()
    
    def extract_package(self, package_file=None):
        if package_file is None:
            package_file = self.base_dir / "app.unr"
        
        if not package_file.exists():
            return False
            
        with zipfile.ZipFile(package_file, 'r') as zipf:
            zipf.extractall(self.temp_dir)
        return True
    
    def load_manifest(self):
        manifest_file = self.temp_dir / "manifest.json"
        with open(manifest_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def check_dependencies(self, app_type):
        checks = {
            'python': lambda: subprocess.run([sys.executable, '--version'], capture_output=True).returncode == 0,
            'java': lambda: subprocess.run(['java', '-version'], capture_output=True, stderr=subprocess.DEVNULL).returncode == 0,
            'node': lambda: subprocess.run(['node', '--version'], capture_output=True).returncode == 0,
            'c': lambda: subprocess.run(['gcc', '--version'], capture_output=True).returncode == 0,
            'cpp': lambda: subprocess.run(['g++', '--version'], capture_output=True).returncode == 0,
            'html': lambda: True
        }
        
        if app_type in checks:
            return checks[app_type]()
        return False
    
    def install_dependencies(self, app_type):
        print(f"Instalando dependencias para {app_type}...")
        
        if self.os_type == 'linux':
            if app_type == 'python':
                os.system('sudo apt-get install -y python3 python3-pip || sudo yum install -y python3 python3-pip')
            elif app_type == 'java':
                os.system('sudo apt-get install -y default-jre default-jdk || sudo yum install -y java-devel')
            elif app_type == 'node':
                os.system('sudo apt-get install -y nodejs npm || sudo yum install -y nodejs npm')
            elif app_type in ['c', 'cpp']:
                os.system('sudo apt-get install -y build-essential || sudo yum groupinstall -y "Development Tools"')
        
        elif self.os_type == 'darwin':
            if app_type == 'python':
                os.system('brew install python3')
            elif app_type == 'java':
                os.system('brew install openjdk')
            elif app_type == 'node':
                os.system('brew install node')
            elif app_type in ['c', 'cpp']:
                os.system('xcode-select --install')
        
        elif self.os_type == 'windows':
            print("Por favor, instale manualmente:")
            urls = {
                'python': 'https://www.python.org/downloads/',
                'java': 'https://www.java.com/download/',
                'node': 'https://nodejs.org/download/',
                'c': 'https://www.mingw-w64.org/',
                'cpp': 'https://www.mingw-w64.org/'
            }
            if app_type in urls:
                print(f"   {urls[app_type]}")
    
    def compile_c_app(self, manifest):
        print("Compilando codigo C...")
        src_dir = self.temp_dir / "app"
        output_name = "app.exe" if self.os_type == 'windows' else "app"
        output_path = src_dir / output_name
        
        c_files = list(src_dir.glob("*.c"))
        if not c_files:
            print("Nenhum arquivo .c encontrado")
            return None
        
        cmd = ['gcc'] + [str(f) for f in c_files] + ['-o', str(output_path)]
        
        if 'compiler_flags' in manifest.get('build', {}):
            cmd.extend(manifest['build']['compiler_flags'])
        
        result = subprocess.run(cmd, cwd=src_dir, capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"Erro na compilacao:\\n{result.stderr}")
            return None
        
        print(f"Compilado: {output_path}")
        return output_path
    
    def compile_cpp_app(self, manifest):
        print("Compilando codigo C++...")
        src_dir = self.temp_dir / "app"
        output_name = "app.exe" if self.os_type == 'windows' else "app"
        output_path = src_dir / output_name
        
        cpp_files = list(src_dir.glob("*.cpp")) + list(src_dir.glob("*.cc"))
        if not cpp_files:
            print("Nenhum arquivo .cpp encontrado")
            return None
        
        cmd = ['g++'] + [str(f) for f in cpp_files] + ['-o', str(output_path)]
        
        if 'compiler_flags' in manifest.get('build', {}):
            cmd.extend(manifest['build']['compiler_flags'])
        else:
            cmd.extend(['-std=c++17'])
        
        result = subprocess.run(cmd, cwd=src_dir, capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"Erro na compilacao:\\n{result.stderr}")
            return None
        
        print(f"Compilado: {output_path}")
        return output_path
    
    def run_python_app(self, manifest):
        entry = manifest['app']['entry_point']
        app_dir = self.temp_dir / "app"
        
        req_file = app_dir / "requirements.txt"
        if req_file.exists():
            print("Instalando dependencias Python...")
            subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '-r', str(req_file)])
        
        entry_file = self.temp_dir / entry
        subprocess.run([sys.executable, str(entry_file)], cwd=app_dir)
    
    def run_java_app(self, manifest):
        entry = manifest['app']['entry_point']
        
        if entry.endswith('.jar'):
            jar_file = self.temp_dir / entry
            subprocess.run(['java', '-jar', str(jar_file)], cwd=self.temp_dir)
        else:
            main_class = manifest['app'].get('main_class', 'Main')
            class_path = self.temp_dir / entry
            subprocess.run(['java', '-cp', str(class_path), main_class], cwd=self.temp_dir)
    
    def run_html_app(self, manifest):
        import webbrowser
        entry = manifest['app']['entry_point']
        html_file = self.temp_dir / entry
        webbrowser.open(html_file.absolute().as_uri())
    
    def run_node_app(self, manifest):
        entry = manifest['app']['entry_point']
        
        package_json = self.temp_dir / "app" / "package.json"
        if package_json.exists():
            print("Instalando dependencias Node.js...")
            subprocess.run(['npm', 'install'], cwd=self.temp_dir / "app", 
                         capture_output=True)
        
        entry_file = self.temp_dir / entry
        subprocess.run(['node', str(entry_file)], cwd=self.temp_dir / "app")
    
    def run_c_app(self, manifest):
        executable = self.compile_c_app(manifest)
        if executable is None:
            return False
        
        if self.os_type != 'windows':
            os.chmod(executable, 0o755)
        subprocess.run([str(executable)], cwd=executable.parent)
        return True
    
    def run_cpp_app(self, manifest):
        executable = self.compile_cpp_app(manifest)
        if executable is None:
            return False
        
        if self.os_type != 'windows':
            os.chmod(executable, 0o755)
        subprocess.run([str(executable)], cwd=executable.parent)
        return True
    
    def launch(self, package_file=None):
        print("Universal Runtime Launcher v2.0")
        print("=" * 50)
        
        if self.url:
            package_file = self.download_app(self.url)
            if package_file is None:
                return False
        
        if not self.extract_package(package_file):
            print("Erro ao extrair pacote")
            return False
        
        try:
            manifest = self.load_manifest()
        except Exception as e:
            print(f"Erro ao ler manifest: {e}")
            return False
        
        app_name = manifest['app']['name']
        app_type = manifest['app']['type']
        
        print(f"Aplicacao: {app_name}")
        print(f"Tipo: {app_type}")
        print(f"Sistema: {self.os_type} ({self.arch})")
        print("=" * 50)
        print()
        
        if not self.check_dependencies(app_type):
            print(f"Runtime {app_type} nao encontrado!")
            response = input("Deseja instalar automaticamente? (s/n): ")
            if response.lower() == 's':
                self.install_dependencies(app_type)
            else:
                print("Instalacao cancelada")
                return False
        
        runners = {
            'python': self.run_python_app,
            'java': self.run_java_app,
            'html': self.run_html_app,
            'javascript': self.run_html_app,
            'node': self.run_node_app,
            'c': self.run_c_app,
            'cpp': self.run_cpp_app
        }
        
        if app_type in runners:
            print(f"Executando {app_name}...")
            print()
            try:
                runners[app_type](manifest)
            except Exception as e:
                print(f"Erro ao executar: {e}")
                import traceback
                traceback.print_exc()
                return False
        else:
            print(f"Tipo nao suportado: {app_type}")
            return False
        
        return True

if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else None
    launcher = UNRLauncher(url)
    try:
        success = launcher.launch()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\\nExecucao interrompida")
        sys.exit(1)
    except Exception as e:
        print(f"Erro fatal: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
"""


class UNRBuilder:
    def __init__(self):
        self.supported_types = {
            'python': self.build_python,
            'java': self.build_java,
            'html': self.build_html,
            'javascript': self.build_javascript,
            'node': self.build_node,
            'c': self.build_c,
            'cpp': self.build_cpp
        }
    
    def create_manifest(self, app_name, app_type, entry_point, version="1.0.0", **kwargs):
        """Cria manifest.json"""
        manifest = {
            "unr_version": "2.0",
            "app": {
                "id": f"com.unr.{app_name.lower().replace(' ', '_')}",
                "name": app_name,
                "version": version,
                "type": app_type,
                "entry_point": entry_point,
                "created": datetime.now().isoformat()
            },
            "runtime": {
                "engine": self.get_engine_for_type(app_type),
                "min_version": "2.0",
                "features": ["filesystem", "network"]
            },
            "platforms": {
                "linux": {"supported": True},
                "windows": {"supported": True},
                "macos": {"supported": True},
                "android": {"supported": app_type in ["html", "javascript"]},
                "ios": {"supported": app_type in ["html", "javascript"]}
            },
            "permissions": [
                "storage.read",
                "network.http"
            ],
            "dependencies": []
        }
        
        if kwargs:
            manifest.update(kwargs)
        
        return manifest
    
    def get_engine_for_type(self, app_type):
        engines = {
            'python': 'python3',
            'java': 'jvm',
            'html': 'webview',
            'javascript': 'webview',
            'node': 'nodejs',
            'c': 'native-gcc',
            'cpp': 'native-g++'
        }
        return engines.get(app_type, 'native')
    
    def build_python(self, source_path, output_dir, app_name):
        """Empacotar Python"""
        print(f"Empacotando aplicacao Python: {app_name}")
        
        source_path = Path(source_path)
        app_dir = output_dir / "app"
        app_dir.mkdir(parents=True, exist_ok=True)
        
        if source_path.is_file():
            entry_file = source_path.name
            shutil.copy2(source_path, app_dir / entry_file)
        else:
            entry_file = "main.py"
            for item in source_path.rglob("*"):
                if item.is_file() and not item.name.startswith('.'):
                    rel_path = item.relative_to(source_path)
                    dest = app_dir / rel_path
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(item, dest)
        
        return self.create_manifest(app_name, "python", f"app/{entry_file}")
    
    def build_java(self, source_path, output_dir, app_name):
        """Empacotar Java"""
        print(f"Empacotando aplicacao Java: {app_name}")
        
        source_path = Path(source_path)
        app_dir = output_dir / "app"
        app_dir.mkdir(parents=True, exist_ok=True)
        
        if source_path.suffix == ".jar":
            shutil.copy2(source_path, app_dir / "app.jar")
            entry_point = "app/app.jar"
        else:
            for ext in ["*.class", "*.java", "*.jar"]:
                for item in source_path.rglob(ext):
                    rel_path = item.relative_to(source_path)
                    dest = app_dir / rel_path
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(item, dest)
            entry_point = "app"
        
        manifest = self.create_manifest(app_name, "java", entry_point)
        manifest["app"]["main_class"] = "Main"
        return manifest
    
    def build_html(self, source_path, output_dir, app_name):
        """Empacotar HTML"""
        print(f"Empacotando aplicacao HTML: {app_name}")
        
        source_path = Path(source_path)
        app_dir = output_dir / "app"
        app_dir.mkdir(parents=True, exist_ok=True)
        
        if source_path.is_file():
            entry_file = source_path.name
            shutil.copy2(source_path, app_dir / entry_file)
        else:
            entry_file = "index.html"
            for item in source_path.rglob("*"):
                if item.is_file() and not item.name.startswith('.'):
                    rel_path = item.relative_to(source_path)
                    dest = app_dir / rel_path
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(item, dest)
        
        return self.create_manifest(app_name, "html", f"app/{entry_file}")
    
    def build_javascript(self, source_path, output_dir, app_name):
        return self.build_html(source_path, output_dir, app_name)
    
    def build_node(self, source_path, output_dir, app_name):
        """Empacotar Node.js"""
        print(f"Empacotando aplicacao Node.js: {app_name}")
        
        source_path = Path(source_path)
        app_dir = output_dir / "app"
        app_dir.mkdir(parents=True, exist_ok=True)
        
        if source_path.is_file():
            entry_file = source_path.name
            shutil.copy2(source_path, app_dir / entry_file)
        else:
            entry_file = "index.js"
            for item in source_path.rglob("*"):
                if item.is_file() and 'node_modules' not in str(item):
                    rel_path = item.relative_to(source_path)
                    dest = app_dir / rel_path
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(item, dest)
        
        return self.create_manifest(app_name, "node", f"app/{entry_file}")
    
    def build_c(self, source_path, output_dir, app_name):
        """Empacotar C"""
        print(f"Empacotando aplicacao C: {app_name}")
        
        source_path = Path(source_path)
        app_dir = output_dir / "app"
        app_dir.mkdir(parents=True, exist_ok=True)
        
        if source_path.is_file():
            shutil.copy2(source_path, app_dir / source_path.name)
        else:
            for ext in ["*.c", "*.h"]:
                for item in source_path.rglob(ext):
                    rel_path = item.relative_to(source_path)
                    dest = app_dir / rel_path
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(item, dest)
        
        makefile = source_path / "Makefile" if source_path.is_dir() else source_path.parent / "Makefile"
        if makefile.exists():
            shutil.copy2(makefile, app_dir / "Makefile")
        
        manifest = self.create_manifest(app_name, "c", "app")
        manifest["build"] = {
            "compiler": "gcc",
            "compiler_flags": ["-O2", "-Wall"]
        }
        
        return manifest
    
    def build_cpp(self, source_path, output_dir, app_name):
        """Empacotar C++"""
        print(f"Empacotando aplicacao C++: {app_name}")
        
        source_path = Path(source_path)
        app_dir = output_dir / "app"
        app_dir.mkdir(parents=True, exist_ok=True)
        
        if source_path.is_file():
            shutil.copy2(source_path, app_dir / source_path.name)
        else:
            for ext in ["*.cpp", "*.cc", "*.hpp", "*.h"]:
                for item in source_path.rglob(ext):
                    rel_path = item.relative_to(source_path)
                    dest = app_dir / rel_path
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(item, dest)
        
        for build_file in ["CMakeLists.txt", "Makefile"]:
            bf = source_path / build_file if source_path.is_dir() else source_path.parent / build_file
            if bf.exists():
                shutil.copy2(bf, app_dir / build_file)
        
        manifest = self.create_manifest(app_name, "cpp", "app")
        manifest["build"] = {
            "compiler": "g++",
            "compiler_flags": ["-std=c++17", "-O2", "-Wall"]
        }
        
        return manifest
    
    def create_executable_package(self, temp_dir, output_file, manifest):
        """Cria pacote .unr executavel"""
        print(f"Criando pacote: {output_file}")
        
        # Salvar manifest
        manifest_file = temp_dir / "manifest.json"
        with open(manifest_file, 'w', encoding='utf-8') as f:
            json.dump(manifest, f, indent=2, ensure_ascii=False)
        
        # Criar .unr interno
        internal_unr = temp_dir / "app.unr"
        with zipfile.ZipFile(internal_unr, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(temp_dir):
                for file in files:
                    if file == 'app.unr':
                        continue
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, temp_dir)
                    zipf.write(file_path, arcname)
        
        # Criar launcher
        launcher_file = temp_dir / "run.py"
        with open(launcher_file, 'w', encoding='utf-8') as f:
            f.write(LAUNCHER_SCRIPT)
        
        # Criar README
        readme = self.create_readme(manifest)
        with open(temp_dir / "README.txt", 'w', encoding='utf-8') as f:
            f.write(readme)
        
        # Empacotar final
        with zipfile.ZipFile(output_file, 'w', zipfile.ZIP_DEFLATED) as zipf:
            zipf.write(internal_unr, "app.unr")
            zipf.write(launcher_file, "run.py")
            zipf.write(temp_dir / "README.txt", "README.txt")
        
        # Hash
        with open(output_file, 'rb') as f:
            file_hash = hashlib.sha256(f.read()).hexdigest()
        
        # Scripts de plataforma
        self.create_platform_scripts(output_file, manifest)
        
        size_kb = os.path.getsize(output_file) / 1024
        print(f"Pacote criado!")
        print(f"Arquivo: {output_file}")
        print(f"Tamanho: {size_kb:.2f} KB")
        print(f"SHA256: {file_hash[:32]}...")
        
        return file_hash
    
    def create_readme(self, manifest):
        app_name = manifest['app']['name']
        app_type = manifest['app']['type']
        
        return f"""
Universal Runtime - {app_name}

Aplicacao: {app_name}
Tipo: {app_type}
Runtime: Universal Runtime v{VERSION}

EXECUTAR:

1. Extraia este .unr
2. Execute:

   Windows:      py run.py
   Linux/macOS:  python3 run.py

   OU use os scripts:
   snake_game.bat   (Windows)
   ./snake_game.sh  (Linux/macOS)

EXECUTAR DE URL:

python3 run.py https://exemplo.com/app.unr

Baixa e executa automaticamente!

Universal Runtime - Write Once, Run Anywhere!
"""
    
    def create_platform_scripts(self, unr_file, manifest):
        base_name = Path(unr_file).stem
        unr_dir = Path(unr_file).parent
        
        # Linux/macOS
        sh_script = unr_dir / f"{base_name}.sh"
        sh_content = f"""#!/bin/bash
SCRIPT_DIR="$( cd "$( dirname "${{BASH_SOURCE[0]}}" )" && pwd )"
cd "$SCRIPT_DIR"

if [ ! -d ".unr_temp" ]; then
    unzip -q "{base_name}.unr" -d .unr_temp
fi

cd .unr_temp
python3 run.py "$@"
"""
        with open(sh_script, 'w', encoding='utf-8', newline='\n') as f:
            f.write(sh_content)
        if platform.system() != 'Windows':
            os.chmod(sh_script, 0o755)
        
        # Windows - Corrigido para usar ZIP
        bat_script = unr_dir / f"{base_name}.bat"
        bat_content = f"""@echo off
chcp 65001 >nul
cd /d "%~dp0"

if not exist ".unr_temp" (
    echo Extraindo pacote...
    py -m zipfile -e "{base_name}.unr" .unr_temp
)

cd .unr_temp
py run.py %*
"""
        with open(bat_script, 'w', encoding='utf-8', newline='\r\n') as f:
            f.write(bat_content)
        
        print(f"  Scripts: {sh_script.name}, {bat_script.name}")
    
    def build(self, source, app_type, app_name, output):
        if app_type not in self.supported_types:
            print(f"Tipo '{app_type}' nao suportado!")
            print(f"Tipos: {', '.join(self.supported_types.keys())}")
            return False
        
        print("Universal Runtime Builder v2.0")
        print("=" * 60)
        
        temp_dir = Path("temp_unr_build")
        if temp_dir.exists():
            shutil.rmtree(temp_dir)
        temp_dir.mkdir()
        
        try:
            build_func = self.supported_types[app_type]
            manifest = build_func(source, temp_dir, app_name)
            
            output_file = output if output.endswith('.unr') else f"{output}.unr"
            self.create_executable_package(temp_dir, output_file, manifest)
            
            print()
            print("=" * 60)
            print("SUCESSO!")
            print("=" * 60)
            print(f"Execute: {Path(output_file).stem}.bat")
            print(f"Ou: py run.py (apos extrair)")
            print()
            
            return True
        finally:
            if temp_dir.exists():
                shutil.rmtree(temp_dir)


class UNRRunner:
    def run(self, unr_file_or_url):
        """Executa .unr local ou de URL"""
        print("Universal Runtime v2.0")
        print("=" * 60)
        
        # Se for URL, baixar
        if unr_file_or_url.startswith('http://') or unr_file_or_url.startswith('https://'):
            print(f"Baixando de: {unr_file_or_url}")
            
            try:
                filename = unr_file_or_url.split('/')[-1]
                temp_file = Path(tempfile.gettempdir()) / filename
                
                urllib.request.urlretrieve(unr_file_or_url, temp_file)
                print(f"Download concluido")
                unr_file = temp_file
            except Exception as e:
                print(f"Erro ao baixar: {e}")
                return False
        else:
            unr_file = Path(unr_file_or_url)
            if not unr_file.exists():
                print(f"Arquivo nao encontrado: {unr_file}")
                return False
        
        # Extrair e executar
        extract_dir = Path(".unr_runtime")
        if extract_dir.exists():
            shutil.rmtree(extract_dir)
        extract_dir.mkdir()
        
        try:
            print(f"Extraindo {unr_file}...")
            with zipfile.ZipFile(unr_file, 'r') as zipf:
                zipf.extractall(extract_dir)
            
            launcher_script = extract_dir / "run.py"
            if launcher_script.exists():
                subprocess.run([sys.executable, str(launcher_script)], cwd=extract_dir)
            else:
                print("Launcher nao encontrado")
                return False
            
            return True
        except Exception as e:
            print(f"Erro: {e}")
            import traceback
            traceback.print_exc()
            return False
        finally:
            if extract_dir.exists():
                shutil.rmtree(extract_dir)


def main():
    # Configurar encoding UTF-8 no Windows
    if platform.system() == 'Windows':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
            sys.stderr.reconfigure(encoding='utf-8')
        except:
            pass
    
    parser = argparse.ArgumentParser(
        description="Universal Runtimes CLI v2.0 - Apps universais",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
EXEMPLOS DE USO:

Criar aplicacoes:
  py UNR.py build -s app.py -t python -n "Meu App" -o app.unr
  py UNR.py build -s App.jar -t java -n "Java App" -o app.unr
  py UNR.py build -s ./webapp -t html -n "Web App" -o webapp.unr
  py UNR.py build -s main.c -t c -n "App C" -o app.unr
  py UNR.py build -s main.cpp -t cpp -n "App C++" -o app.unr

Executar aplicacoes:
  py UNR.py run app.unr
  app.bat (Windows)
  
De URL:
  py UNR.py run https://exemplo.com/app.unr

Informacoes:
  py UNR.py info app.unr
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Comandos')
    
    # Build
    build_parser = subparsers.add_parser('build', help='Criar pacote .unr')
    build_parser.add_argument('-s', '--source', required=True, help='Arquivo ou pasta fonte')
    build_parser.add_argument('-t', '--type', required=True, 
                             choices=['python', 'java', 'html', 'javascript', 'node', 'c', 'cpp'],
                             help='Tipo da aplicacao')
    build_parser.add_argument('-n', '--name', required=True, help='Nome da aplicacao')
    build_parser.add_argument('-o', '--output', required=True, help='Arquivo de saida')
    build_parser.add_argument('-v', '--version', default='1.0.0', help='Versao')
    
    # Run
    run_parser = subparsers.add_parser('run', help='Executar .unr (local ou URL)')
    run_parser.add_argument('file', help='Arquivo .unr ou URL')
    
    # Info
    info_parser = subparsers.add_parser('info', help='Mostrar informacoes do .unr')
    info_parser.add_argument('file', help='Arquivo .unr')
    
    # Version
    version_parser = subparsers.add_parser('version', help='Mostrar versao')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    if args.command == 'version':
        print(f"Universal Runtimes CLI v{VERSION}")
        print("Write Once, Run Anywhere - For Real!")
        print()
        print("Linguagens suportadas:")
        print("  - Python")
        print("  - Java")
        print("  - HTML/JavaScript")
        print("  - Node.js")
        print("  - C (compilacao automatica)")
        print("  - C++ (compilacao automatica)")
        return
    
    if args.command == 'info':
        show_unr_info(args.file)
        return
    
    if args.command == 'build':
        builder = UNRBuilder()
        success = builder.build(args.source, args.type, args.name, args.output)
        sys.exit(0 if success else 1)
    
    elif args.command == 'run':
        runner = UNRRunner()
        success = runner.run(args.file)
        sys.exit(0 if success else 1)


def show_unr_info(unr_file):
    """Mostra informacoes do .unr"""
    print("Informacoes do Pacote UNR")
    print("=" * 60)
    
    # Baixar se for URL
    if unr_file.startswith('http://') or unr_file.startswith('https://'):
        print(f"Baixando informacoes de: {unr_file}")
        try:
            temp_file = Path(tempfile.gettempdir()) / 'temp_info.unr'
            urllib.request.urlretrieve(unr_file, temp_file)
            unr_file = temp_file
        except Exception as e:
            print(f"Erro ao baixar: {e}")
            return
    
    if not os.path.exists(unr_file):
        print(f"Arquivo nao encontrado: {unr_file}")
        return
    
    try:
        with zipfile.ZipFile(unr_file, 'r') as zipf:
            if 'app.unr' in zipf.namelist():
                with zipf.open('app.unr') as inner_zip_data:
                    with zipfile.ZipFile(inner_zip_data) as inner_zip:
                        if 'manifest.json' in inner_zip.namelist():
                            manifest_data = inner_zip.read('manifest.json')
                            manifest = json.loads(manifest_data.decode('utf-8'))
                        else:
                            print("Manifest nao encontrado")
                            return
            else:
                print("Estrutura invalida")
                return
        
        app = manifest['app']
        runtime = manifest['runtime']
        
        print(f"Nome: {app['name']}")
        print(f"ID: {app['id']}")
        print(f"Versao: {app['version']}")
        print(f"Tipo: {app['type']}")
        print(f"Engine: {runtime['engine']}")
        print(f"Criado: {app.get('created', 'N/A')}")
        print(f"Entry Point: {app['entry_point']}")
        print()
        
        print("Plataformas:")
        for platform_name, info in manifest['platforms'].items():
            status = "Sim" if info['supported'] else "Nao"
            print(f"  {platform_name.capitalize()}: {status}")
        print()
        
        print("Permissoes:")
        for perm in manifest['permissions']:
            print(f"  - {perm}")
        print()
        
        # Info de compilacao para C/C++
        if 'build' in manifest:
            print("Configuracao de Build:")
            print(f"  Compilador: {manifest['build']['compiler']}")
            print(f"  Flags: {' '.join(manifest['build']['compiler_flags'])}")
            print()
        
        size = os.path.getsize(unr_file)
        print(f"Tamanho: {size / 1024:.2f} KB")
        
        with open(unr_file, 'rb') as f:
            file_hash = hashlib.sha256(f.read()).hexdigest()
        print(f"SHA256: {file_hash}")
        
    except Exception as e:
        print(f"Erro ao ler arquivo: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

