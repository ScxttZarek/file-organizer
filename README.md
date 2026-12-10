<div align="center">

<img src="https://img.shields.io/badge/Automa%C3%A7%C3%A3o%20%C2%B7%20Arquivos-F97316?style=for-the-badge" alt="Automação · Arquivos">

# File Organizer

**Organização de arquivos por extensão com modo de simulação.**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org/)

[Portfólio de ScxttZarek](https://github.com/ScxttZarek) · [Código-fonte](https://github.com/ScxttZarek/file-organizer)

</div>

---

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

## ⚠️ Antes de organizar

Execute primeiro com `--dry-run` e confira a lista de arquivos. Depois, repita o comando sem esse argumento apenas se concordar com a movimentação. Mantenha um backup dos arquivos importantes: o script move os arquivos em vez de copiá-los.

O organizador atua somente nos arquivos do primeiro nível da pasta, não percorre subpastas, ignora links simbólicos de origem e recusa pastas de destino que sejam links simbólicos. Arquivos sem extensão vão para `sem_extensao`.

## 📄 Licença

MIT

---

<div align="center">Projeto de <a href="https://github.com/ScxttZarek">ScxttZarek</a></div>
