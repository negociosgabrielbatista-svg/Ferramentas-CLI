"""
Markdown Extractor - Extrai conteúdo de arquivos Markdown (.md)
"""

from pathlib import Path
from typing import Dict, List, Optional
import re
import json
import logging

from .base_extractor import BaseExtractor

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MarkdownExtractor(BaseExtractor):
    """
    Extrator especializado para arquivos Markdown
    """

    def __init__(self, source_id: int, tool_name: str):
        super().__init__(source_id, tool_name)
        self.supported_extensions = ['.md', '.markdown']

    def can_extract(self, file_path: Path) -> bool:
        """Verifica se pode extrair arquivo Markdown"""
        return file_path.suffix.lower() in self.supported_extensions

    def extract(self, file_path: Path) -> Dict:
        """
        Extrai conteúdo completo de arquivo Markdown

        Returns:
            Dict com:
            - title: Título do documento
            - content: Conteúdo bruto
            - cleaned_content: Conteúdo limpo
            - content_type: Tipo de conteúdo
            - section_hierarchy: Hierarquia de seções
            - code_samples: Code blocks extraídos
            - links: Links externos
            - metadata: Metadados frontmatter
            - importance_score: Score de importância
            - word_count: Contagem de palavras
        """

        try:
            # Ler arquivo
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                raw_content = f.read()

            # Extrair frontmatter (metadados YAML no topo)
            frontmatter, content_without_frontmatter = self._extract_frontmatter(raw_content)

            # Limpar conteúdo
            cleaned_content = self.clean_content(content_without_frontmatter)

            # Extrair título
            title = self._extract_title_from_markdown(cleaned_content, file_path)

            # Classificar tipo de conteúdo
            content_type = self.classify_content_type(file_path, cleaned_content)

            # Extrair code samples
            code_samples = self._extract_code_blocks(cleaned_content)

            # Extrair links
            links = self._extract_links(cleaned_content)

            # Extrair seções
            section_hierarchy = self._extract_sections(cleaned_content)

            # Calcular scores
            importance_score = self.calculate_importance_score(cleaned_content, file_path)
            word_count = self.count_words(cleaned_content)

            # Calcular hash para deduplicação
            content_hash = self.compute_hash(cleaned_content)

            # Extrair estruturas específicas
            howto_structure = self.extract_howto_structure(cleaned_content)
            api_structure = self.extract_api_structure(cleaned_content)
            concepts = self.extract_concepts(cleaned_content)
            design_patterns = self.extract_design_patterns(cleaned_content)

            extracted_data = {
                'source_id': self.source_id,
                'file_path': str(file_path.relative_to(file_path.parents[2])) if len(file_path.parents) > 2 else str(file_path),
                'title': title,
                'content': raw_content,
                'cleaned_content': cleaned_content,
                'content_type': content_type,
                'section_hierarchy': json.dumps(section_hierarchy),
                'code_samples': code_samples,
                'links': links,
                'frontmatter': frontmatter,
                'importance_score': importance_score,
                'word_count': word_count,
                'content_hash': content_hash,
                'howto_structure': howto_structure,
                'api_structure': api_structure,
                'concepts': concepts,
                'design_patterns': design_patterns
            }

            # Validar
            if not self.validate_extracted_data(extracted_data):
                logger.warning(f"Dados inválidos extraídos de: {file_path}")
                return None

            logger.debug(f"✅ Extraído: {title} ({word_count} palavras, {len(code_samples)} code blocks)")

            return extracted_data

        except Exception as e:
            logger.error(f"Erro ao extrair {file_path}: {e}")
            return None

    def _extract_frontmatter(self, content: str) -> tuple[Dict, str]:
        """
        Extrai frontmatter YAML do topo do arquivo

        Args:
            content: Conteúdo bruto

        Returns:
            Tupla (frontmatter_dict, content_sem_frontmatter)
        """
        frontmatter = {}

        # Padrão para frontmatter YAML (entre ---)
        pattern = r'^---\s*\n(.*?)\n---\s*\n'
        match = re.match(pattern, content, re.DOTALL)

        if match:
            yaml_content = match.group(1)
            content_without_frontmatter = content[match.end():]

            # Parse simples de YAML (key: value)
            for line in yaml_content.split('\n'):
                if ':' in line:
                    key, value = line.split(':', 1)
                    frontmatter[key.strip()] = value.strip()

            return frontmatter, content_without_frontmatter

        return {}, content

    def _extract_title_from_markdown(self, content: str, file_path: Path) -> str:
        """
        Extrai título de Markdown (primeiro # heading)

        Args:
            content: Conteúdo do arquivo
            file_path: Caminho do arquivo

        Returns:
            Título
        """
        lines = content.split('\n')

        for line in lines:
            stripped = line.strip()
            if stripped.startswith('# '):
                return stripped.lstrip('# ').strip()

        # Fallback
        return self.extract_title(content, file_path)

    def _extract_code_blocks(self, content: str) -> List[Dict]:
        """
        Extrai code blocks do Markdown

        Args:
            content: Conteúdo do arquivo

        Returns:
            Lista de dicionários com code blocks
        """
        code_blocks = []

        # Padrão para code blocks (```)
        pattern = r'```(\w*)\n(.*?)```'
        matches = re.finditer(pattern, content, re.DOTALL)

        for i, match in enumerate(matches, 1):
            language = match.group(1) or 'unknown'
            code = match.group(2).strip()

            # Contar linhas
            line_count = len(code.split('\n'))

            code_blocks.append({
                'index': i,
                'language': language,
                'code': code,
                'line_count': line_count
            })

        return code_blocks

    def _extract_links(self, content: str) -> List[Dict]:
        """
        Extrai links Markdown

        Args:
            content: Conteúdo do arquivo

        Returns:
            Lista de dicionários com links
        """
        links = []

        # Padrão para links [text](url)
        pattern = r'\[([^\]]+)\]\(([^\)]+)\)'
        matches = re.finditer(pattern, content)

        for match in matches:
            text = match.group(1)
            url = match.group(2)

            # Classificar tipo de link
            link_type = 'external'
            if url.startswith('#'):
                link_type = 'anchor'
            elif url.startswith('/') or url.startswith('./') or url.startswith('../'):
                link_type = 'internal'
            elif not url.startswith('http'):
                link_type = 'relative'

            links.append({
                'text': text,
                'url': url,
                'type': link_type
            })

        return links

    def _extract_sections(self, content: str) -> List[Dict]:
        """
        Extrai seções hierárquicas do Markdown

        Args:
            content: Conteúdo do arquivo

        Returns:
            Lista de seções com hierarquia
        """
        sections = []
        lines = content.split('\n')

        for line_num, line in enumerate(lines, 1):
            stripped = line.strip()
            if stripped.startswith('#'):
                # Contar nível
                level = len(line) - len(line.lstrip('#'))
                text = stripped.lstrip('#').strip()

                sections.append({
                    'level': level,
                    'title': text,
                    'line_number': line_num
                })

        return sections

    def extract_concepts(self, content: str) -> List[Dict]:
        """
        Extrai conceitos técnicos do conteúdo.
        Heurística: Procura por termos em negrito ou definições.
        """
        concepts = []
        # Regex para encontrar termos em negrito (e.g., **Conceito**) e suas definições
        pattern = r"\*\*([A-Z][\w\s]+)\*\*[:\s-]*((?:.|\n)*?)(?=\n\n|\Z)"
        matches = re.finditer(pattern, content)
        for match in matches:
            concept_name = match.group(1).strip()
            definition = match.group(2).strip().split('\n\n')[0]
            if len(definition) > 20: # Evitar falsos positivos
                concepts.append({
                    'concept_name': concept_name,
                    'definition': definition,
                })
        return concepts

    def extract_design_patterns(self, content: str) -> List[Dict]:
        """
        Extrai padrões de design do conteúdo.
        Heurística: Procura por seções que mencionam "pattern".
        """
        patterns = []
        # Regex para encontrar seções de padrões
        pattern = r"##\s*(\w+\s*Pattern)\s*\n((?:.|\n)*?)(?=## |\Z)"
        matches = re.finditer(pattern, content, re.IGNORECASE)
        for match in matches:
            pattern_name = match.group(1).strip()
            problem_solution = match.group(2).strip()
            # Simplificado: extrai problema e solução se presentes
            problem = re.search(r"Problem:((?:.|\n)*?)(?=Solution:)", problem_solution, re.IGNORECASE)
            solution = re.search(r"Solution:((?:.|\n)*)", problem_solution, re.IGNORECASE)
            patterns.append({
                'pattern_name': pattern_name,
                'problem_statement': problem.group(1).strip() if problem else None,
                'solution': solution.group(1).strip() if solution else None,
            })
        return patterns


    def extract_howto_structure(self, content: str) -> Optional[Dict]:
        """
        Extrai estrutura de How-To se detectado

        Args:
            content: Conteúdo do documento

        Returns:
            Dicionário estruturado ou None
        """
        content_lower = content.lower()

        # Detectar se é How-To
        if 'how to' not in content_lower[:1000] and 'how-to' not in content_lower[:1000]:
            return None

        # Tentar extrair estrutura
        structure = {
            'objective': None,
            'prerequisites': [],
            'steps': [],
            'outcome': None
        }

        lines = content.split('\n')
        current_section = None

        for line in lines:
            line_lower = line.lower()

            # Detectar seções
            if 'prerequisite' in line_lower or 'requirement' in line_lower:
                current_section = 'prerequisites'
            elif 'step' in line_lower or 'instruction' in line_lower:
                current_section = 'steps'
            elif 'outcome' in line_lower or 'result' in line_lower:
                current_section = 'outcome'

            # Extrair conteúdo
            if current_section and line.strip():
                if current_section == 'prerequisites':
                    if line.strip().startswith('-') or line.strip().startswith('*'):
                        structure['prerequisites'].append(line.strip().lstrip('-*').strip())
                elif current_section == 'steps':
                    if line.strip().startswith('-') or line.strip().startswith('*') or line.strip()[0].isdigit():
                        structure['steps'].append(line.strip())

        return structure if structure['steps'] else None

    def extract_api_structure(self, content: str) -> Optional[Dict]:
        """
        Extrai estrutura de API Reference se detectado

        Args:
            content: Conteúdo do documento

        Returns:
            Dicionário estruturado ou None
        """
        # Detectar padrões de API documentation
        api_patterns = [
            r'class\s+(\w+)',
            r'def\s+(\w+)\(',
            r'function\s+(\w+)\(',
            r'`(\w+)\(`',  # Markdown code style
        ]

        apis_found = []

        for pattern in api_patterns:
            matches = re.finditer(pattern, content)
            for match in matches:
                apis_found.append(match.group(1))

        if not apis_found:
            return None

        return {
            'api_count': len(apis_found),
            'api_names': list(set(apis_found))[:10]  # Top 10
        }


def main():
    """Teste do extrator"""

    print("="*80)
    print("MARKDOWN EXTRACTOR - TESTE")
    print("="*80)

    # Criar extrator
    extractor = MarkdownExtractor(source_id=1, tool_name='test')

    # Testar com arquivo de exemplo
    test_file = Path("docs/langgraph_docs/README.md")

    if test_file.exists():
        print(f"\n📄 Extraindo: {test_file}")
        print("-"*80)

        data = extractor.extract(test_file)

        if data:
            print(f"\n✅ Extração bem-sucedida!")
            print(f"  Título: {data['title']}")
            print(f"  Tipo: {data['content_type']}")
            print(f"  Palavras: {data['word_count']}")
            print(f"  Code blocks: {len(data['code_samples'])}")
            print(f"  Links: {len(data['links'])}")
            print(f"  Seções: {len(json.loads(data['section_hierarchy']))}")
            print(f"  Importância: {data['importance_score']:.1f}/10")

            # Mostrar primeiras seções
            if data['section_hierarchy']:
                sections = json.loads(data['section_hierarchy'])
                print(f"\n📋 Hierarquia de Seções:")
                for section in sections[:5]:
                    print(f"  {section['level']}. {section['title']}")

            # Mostrar code blocks
            if data['code_samples']:
                print(f"\n💻 Code Samples:")
                for sample in data['code_samples'][:3]:
                    print(f"  [{sample['language']}] {sample['line_count']} linhas")
        else:
            print("❌ Falha na extração")
    else:
        print(f"⚠️  Arquivo de teste não encontrado: {test_file}")

    print("\n" + "="*80)


if __name__ == "__main__":
    main()
