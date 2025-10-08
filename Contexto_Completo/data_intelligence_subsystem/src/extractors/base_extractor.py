"""
Base Extractor - Interface abstrata para todos os extractors
"""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Dict, List, Optional
import hashlib
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BaseExtractor(ABC):
    """
    Classe base abstrata para extractors de documentação
    """

    def __init__(self, source_id: int, tool_name: str):
        """
        Inicializa o extractor

        Args:
            source_id: ID da fonte de documentação no banco
            tool_name: Nome da ferramenta (langchain, langgraph, etc.)
        """
        self.source_id = source_id
        self.tool_name = tool_name
        self.supported_extensions = []

    @abstractmethod
    def can_extract(self, file_path: Path) -> bool:
        """
        Verifica se o extractor pode processar o arquivo

        Args:
            file_path: Caminho do arquivo

        Returns:
            True se pode extrair, False caso contrário
        """
        pass

    @abstractmethod
    def extract(self, file_path: Path) -> Dict:
        """
        Extrai conteúdo do arquivo

        Args:
            file_path: Caminho do arquivo

        Returns:
            Dicionário com conteúdo extraído
        """
        pass

    def compute_hash(self, content: str) -> str:
        """
        Calcula hash MD5 do conteúdo para deduplicação

        Args:
            content: Conteúdo textual

        Returns:
            Hash MD5 hexadecimal
        """
        return hashlib.md5(content.encode('utf-8')).hexdigest()

    def count_words(self, text: str) -> int:
        """
        Conta palavras em um texto

        Args:
            text: Texto

        Returns:
            Número de palavras
        """
        return len(text.split())

    def classify_content_type(self, file_path: Path, content: str) -> str:
        """
        Classifica tipo de conteúdo baseado em heurísticas

        Args:
            file_path: Caminho do arquivo
            content: Conteúdo do arquivo

        Returns:
            Tipo de conteúdo (concept, howto, api_reference, tutorial, example)
        """
        path_lower = str(file_path).lower()
        content_lower = content.lower()

        # Heurísticas baseadas no caminho
        if 'how-to' in path_lower or 'howto' in path_lower:
            return 'howto'
        elif 'tutorial' in path_lower:
            return 'tutorial'
        elif 'example' in path_lower or 'sample' in path_lower:
            return 'example'
        elif 'api' in path_lower or 'reference' in path_lower:
            return 'api_reference'
        elif 'concept' in path_lower:
            return 'concept'
        elif 'guide' in path_lower:
            return 'guide'

        # Heurísticas baseadas no conteúdo
        if 'how to' in content_lower[:500]:
            return 'howto'
        elif 'class ' in content_lower or 'def ' in content_lower:
            return 'api_reference'
        elif 'example' in content_lower[:500]:
            return 'example'
        elif 'tutorial' in content_lower[:500]:
            return 'tutorial'

        # Default
        return 'concept'

    def extract_title(self, content: str, file_path: Path) -> str:
        """
        Extrai título do conteúdo

        Args:
            content: Conteúdo do arquivo
            file_path: Caminho do arquivo

        Returns:
            Título extraído
        """
        # Tentar extrair primeira linha como título
        lines = content.split('\n')
        for line in lines:
            line = line.strip()
            if line:
                # Remover markdown heading
                if line.startswith('#'):
                    return line.lstrip('#').strip()
                return line

        # Fallback: usar nome do arquivo
        return file_path.stem.replace('_', ' ').replace('-', ' ').title()

    def calculate_importance_score(self, content: str, file_path: Path) -> float:
        """
        Calcula score de importância do documento (0-10)

        Args:
            content: Conteúdo do documento
            file_path: Caminho do arquivo

        Returns:
            Score de 0.0 a 10.0
        """
        score = 5.0  # Base score

        path_lower = str(file_path).lower()
        content_lower = content.lower()

        # Boost por keywords no caminho
        if 'quickstart' in path_lower or 'getting-started' in path_lower:
            score += 2.0
        elif 'overview' in path_lower or 'introduction' in path_lower:
            score += 1.5
        elif 'concept' in path_lower:
            score += 1.0
        elif 'advanced' in path_lower:
            score += 0.5

        # Boost por tamanho (documentos mais completos)
        word_count = self.count_words(content)
        if word_count > 2000:
            score += 1.0
        elif word_count > 1000:
            score += 0.5

        # Boost por presença de code blocks
        code_blocks = content.count('```')
        if code_blocks >= 5:
            score += 1.0
        elif code_blocks >= 2:
            score += 0.5

        # Penalidade por documentos muito curtos
        if word_count < 100:
            score -= 2.0

        # Garantir range 0-10
        return max(0.0, min(10.0, score))

    def clean_content(self, content: str) -> str:
        """
        Limpa e normaliza conteúdo

        Args:
            content: Conteúdo bruto

        Returns:
            Conteúdo limpo
        """
        # Remover múltiplas linhas vazias
        lines = content.split('\n')
        cleaned_lines = []
        prev_empty = False

        for line in lines:
            is_empty = not line.strip()
            if is_empty and prev_empty:
                continue
            cleaned_lines.append(line)
            prev_empty = is_empty

        return '\n'.join(cleaned_lines)

    def extract_section_hierarchy(self, content: str) -> List[str]:
        """
        Extrai hierarquia de seções (para navegação)

        Args:
            content: Conteúdo do documento

        Returns:
            Lista de seções hierárquicas
        """
        hierarchy = []
        lines = content.split('\n')

        for line in lines:
            stripped = line.strip()
            if stripped.startswith('#'):
                # Contar nível de heading
                level = len(stripped) - len(stripped.lstrip('#'))
                text = stripped.lstrip('#').strip()
                hierarchy.append(f"{'  ' * (level-1)}{text}")

        return hierarchy

    def validate_extracted_data(self, data: Dict) -> bool:
        """
        Valida dados extraídos

        Args:
            data: Dicionário de dados extraídos

        Returns:
            True se válido, False caso contrário
        """
        required_fields = ['title', 'cleaned_content', 'content_type']

        for field in required_fields:
            if field not in data or not data[field]:
                logger.warning(f"Campo obrigatório ausente: {field}")
                return False

        return True

    def get_metadata(self, file_path: Path) -> Dict:
        """
        Extrai metadados do arquivo

        Args:
            file_path: Caminho do arquivo

        Returns:
            Dicionário de metadados
        """
        stat = file_path.stat()

        return {
            'file_size': stat.st_size,
            'created_at': stat.st_ctime,
            'modified_at': stat.st_mtime,
            'extension': file_path.suffix,
            'filename': file_path.name
        }
