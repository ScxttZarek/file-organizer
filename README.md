<div align="center">

<img src="https://img.shields.io/badge/Automa%C3%A7%C3%A3o%20%C2%B7%20Arquivos-F97316?style=for-the-badge" alt="Automação · Arquivos">

# File Organizer

**Organização de arquivos por extensão com modo de simulação.**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org/)

[Portfólio de OHenrique](https://github.com/ScxttZarek) · [Código-fonte](https://github.com/ScxttZarek/file-organizer)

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

## 📄 Licença

MIT

---

<div align="center">Projeto de <a href="https://github.com/ScxttZarek">OHenrique / ScxttZarek</a></div>
