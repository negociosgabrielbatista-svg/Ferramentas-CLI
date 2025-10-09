"""Fixtures para testes E2E."""

from .project_factory import (
    create_fake_rag_project,
    create_fake_fullstack_project,
    create_fake_data_pipeline_project,
    cleanup_fake_project
)

__all__ = [
    "create_fake_rag_project",
    "create_fake_fullstack_project",
    "create_fake_data_pipeline_project",
    "cleanup_fake_project"
]
