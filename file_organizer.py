#!/usr/bin/env python3
"""
Organiza arquivos de um diretório em subpastas por extensão.
Uso: python file_organizer.py <diretório> [--dry-run]
"""
import argparse
import shutil
import sys
from pathlib import Path


def organize(directory: Path, dry_run: bool = False) -> None:
    if not directory.is_dir():
        print(f"Erro: {directory} não é um diretório válido.", file=sys.stderr)
        sys.exit(1)

    moved = 0
    for item in directory.iterdir():
        if not item.is_file():
            continue
        suffix = item.suffix.lower().lstrip('.')
        if not suffix:
            suffix = "sem_extensao"
        target_dir = directory / suffix
        target_path = target_dir / item.name

        if dry_run:
            print(f"[dry-run] Moveria {item.name} -> {target_dir}/")
            continue

        target_dir.mkdir(exist_ok=True)
        if target_path.exists():
            stem = item.stem
            counter = 1
            while target_path.exists():
                target_path = target_dir / f"{stem}_{counter}{item.suffix}"
                counter += 1
        shutil.move(str(item), str(target_path))
        print(f"Movido: {item.name} -> {target_path.relative_to(directory)}")
        moved += 1

    if not dry_run:
        print(f"\nTotal de arquivos movidos: {moved}")


def main():
    parser = argparse.ArgumentParser(description="Organiza arquivos por extensão.")
    parser.add_argument("directory", type=Path, help="Diretório a ser organizado")
    parser.add_argument("--dry-run", action="store_true", help="Apenas mostra o que seria feito")
    args = parser.parse_args()
    organize(args.directory, args.dry_run)


if __name__ == "__main__":
    main()