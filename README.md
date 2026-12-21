
# Gestor de Tareas

Aplicación de consola desarrollada en Python.

## Arquitectura

El proyecto utiliza Clean Architecture y principios SOLID.

## Tecnologías

- Python 3.12+
- SQLite
- Pytest
- Ruff
- Mypy

## Instalación

Crear entorno virtual:

    python -m venv .venv

Activar entorno virtual:

    source .venv\Scripts\Activate.ps1

Instalar dependencias:

    python -m pip install -e ".[dev]"

## Ejecución

    python -m gestor_tareas.main

## Pruebas

    pytest

