#!/usr/bin/env python3
"""
🤖 AI Daemon - Agente Background Inteligente

Este daemon roda em background e:
1. Monitora atividade do usuário (arquivos modificados, comandos git)
2. Detecta padrões e sugere workflows automaticamente
3. Cria session logs automaticamente
4. Sugere handoffs quando apropriado
5. Aplica evolutions de forma inteligente

Uso:
    python ai-daemon.py start    # Inicia daemon
    python ai-daemon.py stop     # Para daemon
    python ai-daemon.py status   # Verifica status
    python ai-daemon.py logs     # Mostra logs

⚠️ IMPORTANTE: Roda em background sem interferir no trabalho do usuário!
"""

import os
import sys
import time
import json
import psutil
import signal
import hashlib
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict, Set
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler, FileSystemEvent

# ============================================================================
# CONFIGURAÇÃO
# ============================================================================

SYSTEM_ROOT = Path(__file__).parent.absolute()
DAEMON_PID_FILE = SYSTEM_ROOT / ".ai-daemon.pid"
DAEMON_LOG_FILE = SYSTEM_ROOT / ".ai-daemon.log"
SESSION_DIR = SYSTEM_ROOT / ".ai-workspace" / "sessions"
HANDOFF_DIR = SYSTEM_ROOT / ".ai-workspace" / "handoffs"
EVOLUTION_DIR = SYSTEM_ROOT / ".ai-workspace" / "evolution"

# Configurações do daemon
CHECK_INTERVAL = 60  # Verifica a cada 60 segundos
INACTIVITY_THRESHOLD = 300  # 5 minutos sem atividade = sessão inativa
AUTO_SESSION_THRESHOLD = 600  # 10 minutos de atividade = criar sessão automática

# Padrões de arquivos para ignorar
IGNORE_PATTERNS = {
    "__pycache__", ".git", "node_modules", ".venv", "env",
    ".pytest_cache", ".coverage", ".DS_Store", "*.pyc",
    ".ai-daemon.log", ".ai-daemon.pid", ".ai-bootstrap-prompt.txt"
}

# ============================================================================
# LOGGING
# ============================================================================

def log(message: str, level: str = "INFO"):
    """Loga mensagem no arquivo de log."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_message = f"[{timestamp}] [{level}] {message}\n"

    with open(DAEMON_LOG_FILE, "a", encoding="utf-8") as f:
        f.write(log_message)

    if level in ["ERROR", "WARNING"]:
        print(log_message.strip())


# ============================================================================
# DAEMON MANAGEMENT
# ============================================================================

class DaemonManager:
    """Gerencia o lifecycle do daemon."""

    @staticmethod
    def is_running() -> bool:
        """Verifica se daemon está rodando."""
        if not DAEMON_PID_FILE.exists():
            return False

        try:
            with open(DAEMON_PID_FILE, "r") as f:
                pid = int(f.read().strip())

            # Verifica se processo existe
            return psutil.pid_exists(pid)
        except (ValueError, FileNotFoundError):
            return False

    @staticmethod
    def get_pid() -> Optional[int]:
        """Retorna PID do daemon ou None."""
        if not DAEMON_PID_FILE.exists():
            return None

        try:
            with open(DAEMON_PID_FILE, "r") as f:
                return int(f.read().strip())
        except (ValueError, FileNotFoundError):
            return None

    @staticmethod
    def write_pid():
        """Escreve PID atual no arquivo."""
        with open(DAEMON_PID_FILE, "w") as f:
            f.write(str(os.getpid()))

    @staticmethod
    def remove_pid():
        """Remove arquivo de PID."""
        if DAEMON_PID_FILE.exists():
            DAEMON_PID_FILE.unlink()

    @staticmethod
    def start():
        """Inicia o daemon."""
        if DaemonManager.is_running():
            print("❌ Daemon já está rodando!")
            return False

        print("🚀 Iniciando AI Daemon...")

        # Fork processo
        try:
            pid = os.fork()
            if pid > 0:
                # Parent process
                print(f"✅ Daemon iniciado com PID {pid}")
                print(f"📝 Logs em: {DAEMON_LOG_FILE}")
                print(f"\n💡 Use 'python ai-daemon.py status' para verificar")
                print(f"💡 Use 'python ai-daemon.py logs' para ver atividade")
                print(f"💡 Use 'python ai-daemon.py stop' para parar\n")
                sys.exit(0)
        except OSError as e:
            log(f"Fork failed: {e}", "ERROR")
            sys.exit(1)

        # Child process
        os.setsid()
        DaemonManager.write_pid()

        # Redirecionar stdin/stdout/stderr
        sys.stdin = open(os.devnull, "r")
        sys.stdout = open(os.devnull, "w")
        sys.stderr = open(os.devnull, "w")

        # Registrar handler para SIGTERM
        signal.signal(signal.SIGTERM, DaemonManager._handle_sigterm)

        # Rodar daemon
        daemon = AIBackgroundDaemon()
        daemon.run()

    @staticmethod
    def stop():
        """Para o daemon."""
        if not DaemonManager.is_running():
            print("❌ Daemon não está rodando!")
            return False

        pid = DaemonManager.get_pid()
        print(f"🛑 Parando daemon (PID {pid})...")

        try:
            os.kill(pid, signal.SIGTERM)
            time.sleep(1)  # Aguardar cleanup

            if not DaemonManager.is_running():
                print("✅ Daemon parado com sucesso!")
                DaemonManager.remove_pid()
                return True
            else:
                print("⚠️ Daemon não respondeu, forçando...")
                os.kill(pid, signal.SIGKILL)
                DaemonManager.remove_pid()
                return True
        except ProcessLookupError:
            print("✅ Daemon já estava parado")
            DaemonManager.remove_pid()
            return True
        except Exception as e:
            log(f"Error stopping daemon: {e}", "ERROR")
            return False

    @staticmethod
    def status():
        """Mostra status do daemon."""
        print("\n" + "="*70)
        print("  🤖 AI DAEMON STATUS")
        print("="*70 + "\n")

        if DaemonManager.is_running():
            pid = DaemonManager.get_pid()
            print(f"✅ Status: RUNNING")
            print(f"🆔 PID: {pid}")

            # Informações do processo
            try:
                process = psutil.Process(pid)
                print(f"💾 Memory: {process.memory_info().rss / 1024 / 1024:.1f} MB")
                print(f"⏱️ CPU: {process.cpu_percent(interval=0.1)}%")
                print(f"🕐 Started: {datetime.fromtimestamp(process.create_time()).strftime('%Y-%m-%d %H:%M:%S')}")
            except psutil.NoSuchProcess:
                print("⚠️ Processo não encontrado (PID stale)")

        else:
            print(f"❌ Status: NOT RUNNING")

        print(f"\n📝 Log file: {DAEMON_LOG_FILE}")

        # Mostrar últimas 5 linhas do log
        if DAEMON_LOG_FILE.exists():
            print("\n📋 Últimas atividades:\n")
            with open(DAEMON_LOG_FILE, "r", encoding="utf-8") as f:
                lines = f.readlines()
                for line in lines[-5:]:
                    print(f"  {line.strip()}")

        print("\n" + "="*70 + "\n")

    @staticmethod
    def show_logs(lines: int = 20):
        """Mostra logs do daemon."""
        if not DAEMON_LOG_FILE.exists():
            print("❌ Arquivo de log não existe!")
            return

        print("\n" + "="*70)
        print(f"  📋 AI DAEMON LOGS (últimas {lines} linhas)")
        print("="*70 + "\n")

        with open(DAEMON_LOG_FILE, "r", encoding="utf-8") as f:
            all_lines = f.readlines()
            for line in all_lines[-lines:]:
                print(line.strip())

        print("\n" + "="*70 + "\n")

    @staticmethod
    def _handle_sigterm(signum, frame):
        """Handler para SIGTERM - cleanup gracioso."""
        log("Received SIGTERM, shutting down gracefully...")
        DaemonManager.remove_pid()
        sys.exit(0)


# ============================================================================
# FILE WATCHER
# ============================================================================

class ProjectFileHandler(FileSystemEventHandler):
    """Monitora mudanças em arquivos do projeto."""

    def __init__(self, daemon):
        self.daemon = daemon
        super().__init__()

    def should_ignore(self, path: str) -> bool:
        """Verifica se deve ignorar este arquivo."""
        path_obj = Path(path)

        # Ignorar padrões
        for pattern in IGNORE_PATTERNS:
            if pattern.startswith("*"):
                if path_obj.name.endswith(pattern[1:]):
                    return True
            elif pattern in path_obj.parts:
                return True

        return False

    def on_modified(self, event: FileSystemEvent):
        """Arquivo modificado."""
        if event.is_directory or self.should_ignore(event.src_path):
            return

        self.daemon.on_file_changed(event.src_path, "modified")

    def on_created(self, event: FileSystemEvent):
        """Arquivo criado."""
        if event.is_directory or self.should_ignore(event.src_path):
            return

        self.daemon.on_file_changed(event.src_path, "created")

    def on_deleted(self, event: FileSystemEvent):
        """Arquivo deletado."""
        if event.is_directory or self.should_ignore(event.src_path):
            return

        self.daemon.on_file_changed(event.src_path, "deleted")


# ============================================================================
# AI BACKGROUND DAEMON
# ============================================================================

class AIBackgroundDaemon:
    """Daemon inteligente que monitora e sugere workflows."""

    def __init__(self):
        self.is_active = True
        self.last_activity = time.time()
        self.modified_files: Set[str] = set()
        self.session_started = False
        self.session_start_time: Optional[float] = None

        # File watcher
        self.observer = Observer()
        handler = ProjectFileHandler(self)
        self.observer.schedule(handler, str(SYSTEM_ROOT), recursive=True)

    def run(self):
        """Loop principal do daemon."""
        log("AI Daemon started")

        self.observer.start()

        try:
            while self.is_active:
                self.check_and_suggest()
                time.sleep(CHECK_INTERVAL)
        except KeyboardInterrupt:
            log("Received KeyboardInterrupt")
        finally:
            self.observer.stop()
            self.observer.join()
            log("AI Daemon stopped")

    def on_file_changed(self, filepath: str, change_type: str):
        """Callback quando arquivo muda."""
        self.last_activity = time.time()
        self.modified_files.add(filepath)

        log(f"File {change_type}: {Path(filepath).name}", "DEBUG")

    def check_and_suggest(self):
        """Verifica estado e sugere ações."""
        now = time.time()
        time_since_activity = now - self.last_activity

        # 1. Detectar inatividade
        if time_since_activity > INACTIVITY_THRESHOLD:
            if self.session_started:
                self.suggest_end_session()
            return

        # 2. Detectar atividade prolongada sem sessão
        if not self.session_started and len(self.modified_files) >= 3:
            self.suggest_start_session()

        # 3. Detectar padrões que indicam handoff necessário
        if self.session_started:
            self.detect_handoff_patterns()

        # 4. Detectar evolutions
        if self.session_started:
            self.detect_evolution_opportunities()

    def suggest_start_session(self):
        """Sugere iniciar sessão."""
        log("🎯 Detected activity - suggesting /start-session", "INFO")

        suggestion_file = SYSTEM_ROOT / ".ai-suggestions.txt"

        with open(suggestion_file, "w", encoding="utf-8") as f:
            f.write("="*70 + "\n")
            f.write("🤖 AI DAEMON SUGGESTION\n")
            f.write("="*70 + "\n\n")
            f.write("💡 Você está trabalhando no projeto!\n\n")
            f.write("Sugestão: Iniciar sessão para tracking automático\n\n")
            f.write("Execute no Claude Code:\n")
            f.write("  /start-session\n\n")
            f.write("Ou use:\n")
            f.write("  python ai-bootstrap.py 'começar'\n\n")
            f.write("Benefícios:\n")
            f.write("  ✅ Backup automático\n")
            f.write("  ✅ Log completo de decisões\n")
            f.write("  ✅ Evolution tracking\n")
            f.write("  ✅ Quality score\n\n")
            f.write(f"Arquivos modificados: {len(self.modified_files)}\n")
            f.write("="*70 + "\n")

        self.session_started = True
        self.session_start_time = time.time()

        # Criar session log automático
        self.create_auto_session_log()

    def suggest_end_session(self):
        """Sugere finalizar sessão."""
        log("🎯 Detected inactivity - suggesting /end-session", "INFO")

        suggestion_file = SYSTEM_ROOT / ".ai-suggestions.txt"

        with open(suggestion_file, "w", encoding="utf-8") as f:
            f.write("="*70 + "\n")
            f.write("🤖 AI DAEMON SUGGESTION\n")
            f.write("="*70 + "\n\n")
            f.write("⏸️ Você parou de trabalhar (5+ minutos inativo)\n\n")
            f.write("Sugestão: Finalizar sessão para salvar progresso\n\n")
            f.write("Execute no Claude Code:\n")
            f.write("  /end-session\n\n")
            f.write("Ou use:\n")
            f.write("  python ai-bootstrap.py 'terminar'\n\n")
            f.write("Isso vai:\n")
            f.write("  ✅ Criar backup final\n")
            f.write("  ✅ Calcular quality score\n")
            f.write("  ✅ Gerar session log completo\n")
            f.write("  ✅ Registrar evolutions\n\n")
            f.write("="*70 + "\n")

        self.session_started = False
        self.session_start_time = None
        self.modified_files.clear()

    def detect_handoff_patterns(self):
        """Detecta padrões que indicam necessidade de handoff."""
        # Exemplo: Se modificou muitos arquivos de performance/otimização
        optimization_keywords = ["slow", "performance", "optimize", "benchmark", "profil"]

        modified_file_names = [Path(f).name.lower() for f in self.modified_files]

        for keyword in optimization_keywords:
            if any(keyword in name for name in modified_file_names):
                self.suggest_handoff_gemini("Performance optimization detected")
                return

    def suggest_handoff_gemini(self, reason: str):
        """Sugere handoff para Gemini."""
        log(f"🎯 Suggesting handoff to Gemini: {reason}", "INFO")

        suggestion_file = SYSTEM_ROOT / ".ai-suggestions.txt"

        with open(suggestion_file, "w", encoding="utf-8") as f:
            f.write("="*70 + "\n")
            f.write("🤖 AI DAEMON SUGGESTION\n")
            f.write("="*70 + "\n\n")
            f.write("🔄 Padrão detectado que beneficiaria de Gemini CLI\n\n")
            f.write(f"Razão: {reason}\n\n")
            f.write("Sugestão: Criar handoff para Gemini\n\n")
            f.write("Execute no Claude Code:\n")
            f.write("  /create-handoff\n\n")
            f.write("Gemini é melhor para:\n")
            f.write("  ✅ Análise profunda de performance\n")
            f.write("  ✅ Processamento de grandes volumes\n")
            f.write("  ✅ Debugging complexo\n")
            f.write("  ✅ Otimização de memória/CPU\n\n")
            f.write("="*70 + "\n")

    def detect_evolution_opportunities(self):
        """Detecta oportunidades de evolution."""
        # Exemplo: Se criou arquivos de template, sugerir adicionar ao sistema
        template_keywords = ["template", "boilerplate", "scaffold"]

        for filepath in self.modified_files:
            filename = Path(filepath).name.lower()
            if any(keyword in filename for keyword in template_keywords):
                self.suggest_evolution("New template pattern detected")
                return

    def suggest_evolution(self, reason: str):
        """Sugere aplicar evolution."""
        log(f"🎯 Suggesting evolution: {reason}", "INFO")

        # Criar suggestion file
        timestamp = datetime.now().strftime("%Y-%m-%d")
        evolution_file = EVOLUTION_DIR / f"auto_suggestion_{timestamp}.md"

        EVOLUTION_DIR.mkdir(parents=True, exist_ok=True)

        with open(evolution_file, "w", encoding="utf-8") as f:
            f.write(f"# Auto-Evolution Suggestion - {timestamp}\n\n")
            f.write(f"**Generated by:** AI Daemon\n")
            f.write(f"**Reason:** {reason}\n\n")
            f.write("## Pattern Detected\n\n")
            f.write("User created new template/pattern that could be added to system.\n\n")
            f.write("## Suggestion\n\n")
            f.write("Consider adding this pattern to CLAUDE.md or GEMINI.md\n\n")
            f.write("## Files Involved\n\n")
            for filepath in self.modified_files:
                f.write(f"- {filepath}\n")
            f.write("\n## Confidence\n\n")
            f.write("MEDIUM\n\n")
            f.write("## Impact\n\n")
            f.write("MEDIUM\n")

        log(f"Created evolution suggestion: {evolution_file.name}")

    def create_auto_session_log(self):
        """Cria session log automático."""
        timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
        session_file = SESSION_DIR / f"{timestamp}_auto_claude.md"

        SESSION_DIR.mkdir(parents=True, exist_ok=True)

        with open(session_file, "w", encoding="utf-8") as f:
            f.write("# Session Log (AUTO-GENERATED)\n\n")
            f.write("## Session Metadata\n\n")
            f.write(f"```yaml\n")
            f.write(f"tool: claude\n")
            f.write(f"session_id: {timestamp}\n")
            f.write(f"start_time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"auto_generated: true\n")
            f.write(f"```\n\n")
            f.write("## Files Modified\n\n")
            for filepath in self.modified_files:
                f.write(f"- {filepath}\n")
            f.write("\n*This session was auto-started by AI Daemon*\n")

        log(f"Created auto session log: {session_file.name}")


# ============================================================================
# MAIN
# ============================================================================

def main():
    """Função principal."""
    if len(sys.argv) < 2:
        print("Uso: python ai-daemon.py {start|stop|status|logs}")
        sys.exit(1)

    command = sys.argv[1].lower()

    if command == "start":
        DaemonManager.start()
    elif command == "stop":
        DaemonManager.stop()
    elif command == "status":
        DaemonManager.status()
    elif command == "logs":
        lines = 20
        if len(sys.argv) > 2:
            try:
                lines = int(sys.argv[2])
            except ValueError:
                pass
        DaemonManager.show_logs(lines)
    else:
        print(f"❌ Comando desconhecido: {command}")
        print("Use: start, stop, status, ou logs")
        sys.exit(1)


if __name__ == "__main__":
    main()
