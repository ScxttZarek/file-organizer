# File Organizer

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org/)

Organiza arquivos de um diretório em subpastas por extensão.

## 🚀 Funcionalidades

- Move arquivos para pastas com nome da extensão
- Modo `--dry-run` para simulação
- Evita sobrescrita com sufixo numérico
- Suporte a arquivos sem extensão

## 📦 Como rodar

```bash
python file_organizer.py /caminho/para/pasta
python file_organizer.py /caminho/para/pasta --dry-run
```

## 🧪 Exemplo

Antes:
```
pasta/
  ├── foto.jpg
  ├── musica.mp3
  └── documento.pdf
```

Depois:
```
pasta/
  ├── jpg/
  │   └── foto.jpg
  ├── mp3/
  │   └── musica.mp3
  └── pdf/
      └── documento.pdf
```

## 📄 Licença

MIT
