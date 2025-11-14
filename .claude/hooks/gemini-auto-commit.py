#!/usr/bin/env python3
"""
Script de auto-commit para Gemini CLI
Executa automaticamente após edições
"""

import subprocess
import sys
from datetime import datetime
from pathlib import Path

BRANCH = "claude/share-local-directories-01FAvuCQo7KEXAn8pjk99vxC"

def run_command(cmd, check=True):
    """Executa comando shell e retorna resultado"""
    result = subprocess.run(
        cmd,
        shell=True,
        capture_output=True,
        text=True,
        check=False
    )
    if check and result.returncode != 0:
        print(f"❌ Erro: {result.stderr}")
        return None
    return result

def main():
    # Verifica se está em um repositório Git
    repo_check = run_command("git rev-parse --show-toplevel", check=False)
    if repo_check.returncode != 0:
        print("⚠️  Não está em um repositório Git")
        return 0

    repo_dir = repo_check.stdout.strip()

    # Verifica se há mudanças
    status = run_command("git status -s", check=False)
    if not status.stdout.strip():
        print("✅ Nenhuma mudança para commitar")
        return 0

    print("🔄 Sincronizando com o repositório remoto...")
    run_command(f"git pull origin {BRANCH} --rebase")

    print("📝 Adicionando mudanças...")
    run_command("git add .")

    print("💾 Criando commit...")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    commit_msg = f"Auto-commit: Mudanças via Gemini CLI - {timestamp}"
    run_command(f'git commit -m "{commit_msg}"')

    print("🚀 Enviando para o GitHub...")
    push_result = run_command(f"git push -u origin {BRANCH}", check=False)

    if push_result.returncode == 0:
        print("✅ Commit e push realizados com sucesso!")
    else:
        print(f"❌ Erro ao fazer push. Execute manualmente: git push -u origin {BRANCH}")
        return 1

    return 0

if __name__ == "__main__":
    sys.exit(main())
