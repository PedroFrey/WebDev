# 🔧 Configuração de Dependências Python - WebDev

## ⚠️ Problema Identificado (19/12/2026)

Python 3.14.2 foi usado automaticamente, mas **Pandas não tinha wheels** (binários pré-compilados) para essa versão. Resultado:
- **GCC compilava do zero** 
- **100% CPU consumido**
- Durava horas sem terminar

## ✅ Solução Implementada

### 1. **Downgrade de Versões** (requirements.txt)
Alterado para versões com wheels garantidos:
- `pandas==2.2.3` ← (era 2.3.1)
- `numpy==1.26.4` ← (era 2.3.1)
- `streamlit==1.40.0` ← (era 1.41.1)
- `matplotlib==3.9.3` ← (era 3.10.3)

### 2. **.python-version**
```
3.11.11
```
Força Python 3.11 (versão LTS estável com suporte completo a wheels).

### 3. **.oryx**
Configuração para o buildpack Oryx sempre usar Python 3.11.

### 4. **.devcontainer/devcontainer.json**
Configuração do Dev Container para Python 3.11 oficial.

## 📋 Versões Compatíveis

| Pacote | Versão | Python | Status |
|--------|--------|--------|--------|
| pandas | 2.2.3 | 3.8-3.12 | ✅ Wheels |
| numpy | 1.26.4 | 3.9-3.12 | ✅ Wheels |
| streamlit | 1.40.0 | 3.8-3.11 | ✅ Wheels |

## 🚀 Como Usar

1. **Local Development:**
   ```bash
   # Instalar dependências (rápido, sem compilação)
   pip install -r requirements.txt
   ```

2. **GitHub Codespaces:**
   - Será usado Python 3.11 automaticamente (devcontainer.json)
   - Oryx respeitará .python-version e .oryx

3. **Docker/CI:**
   ```dockerfile
   FROM python:3.11
   COPY requirements.txt .
   RUN pip install -r requirements.txt  # Rápido! Apenas extrai wheels
   ```

## ⏱️ Tempo de Instalação

- **Antes (Python 3.14 + compilação):** 30+ minutos, 100% CPU
- **Depois (Python 3.11 + wheels):** 2-3 minutos, <10% CPU

## 📌 Se Precisar Atualizar

Antes de atualizar versões:
1. Verificar em https://pypi.org/project/pandas/ se há wheels para Python X.Y
2. Testar localmente antes de fazer commit
3. Atualizar .python-version se mudar versão Python

---
**Última atualização:** 19/12/2026
