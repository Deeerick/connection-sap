# SAP Connection Automation

Este projeto fornece uma solução automatizada para estabelecer conexões com sistemas SAP usando Python, integrando COM objects e automação de interface para facilitar operações SAP programáticas.

## 📋 Funcionalidades

- **Conexão Automática SAP**: Detecta e conecta automaticamente a instâncias SAP existentes
- **Fallback para SAP Logon**: Abre automaticamente o SAP Logon se nenhuma instância estiver ativa
- **Validação de Sessão**: Verifica se a sessão SAP está ativa e funcionando
- **Operações Seguras**: Wrapper para execução segura de operações SAP com tratamento de erros
- **Detecção de Interface**: Procura janelas do SAP Logon 800 abertas usando pywinauto

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **pywin32**: Para interação com COM objects do SAP
- **pywinauto**: Para automação de interface do usuário Windows
- **comtypes**: Suporte adicional para componentes COM

## 📦 Dependências

```bash
comtypes==1.4.11
pywin32==311
pywinauto==0.6.9
six==1.17.0
```

## ⚙️ Instalação

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/connection-sap.git
cd connection-sap
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Configure a string de conexão SAP no arquivo `config.py`:
```python
STRING_SAP = "sua_string_de_conexao_sap_aqui"
```

## 🚀 Uso

### Exemplo Básico

```python
from main import login_sap, validate_session, safe_sap_operation

# Estabelece conexão com SAP
session = login_sap()

if session:
    print("Conexão estabelecida com sucesso!")
    
    # Valida se a sessão está ativa
    if validate_session(session):
        print("Sessão SAP válida")
        
        # Exemplo de operação segura
        def minha_operacao():
            # Sua lógica SAP aqui
            return True
            
        resultado = safe_sap_operation(
            session, 
            minha_operacao, 
            "Erro ao executar operação"
        )
        
    else:
        print("Sessão SAP inválida")
else:
    print("Falha ao conectar com SAP")
```

### Principais Funções

#### `login_sap()`
Estabelece conexão com SAP. Primeiro tenta encontrar uma instância existente, caso contrário abre o SAP Logon e estabelece nova conexão.

**Retorno**: Objeto de sessão SAP ou `None` em caso de erro.

#### `validate_session(session)`
Valida se uma sessão SAP está ativa e funcionando.

**Parâmetros**:
- `session`: Objeto de sessão SAP

**Retorno**: `True` se a sessão for válida, `False` caso contrário.

#### `safe_sap_operation(session, operation_func, error_message)`
Executa operações SAP com tratamento seguro de erros.

**Parâmetros**:
- `session`: Objeto de sessão SAP
- `operation_func`: Função que contém a operação SAP a ser executada
- `error_message`: Mensagem personalizada de erro (opcional)

**Retorno**: Resultado da operação ou `False` em caso de erro.

## 📁 Estrutura do Projeto

```
connection-sap/
├── main.py              # Módulo principal com funções de conexão SAP
├── config.py            # Configurações de conexão
├── requirements.txt     # Dependências do projeto
└── README.md            # Documentação do projeto
```

## ⚡ Pré-requisitos

- **Sistema Operacional**: Windows (devido às dependências COM)
- **SAP GUI**: SAP Logon 800 ou superior instalado
- **Python**: 3.6 ou superior
- **Permissões**: Acesso para executar aplicações e scripts no Windows

## 🔧 Configuração

1. **String de Conexão SAP**: Edite o arquivo `config.py` com sua string de conexão SAP específica:
```python
STRING_SAP = "SNC_QOP=9 /M/seu_servidor.com/S/porta/G/SAPSCRIPT /UPDOWNLOAD_CP=2"
```

2. **Caminho do SAP Logon**: Se necessário, ajuste o caminho do executável SAP Logon no arquivo `main.py`:
```python
os.startfile(r"C:\Program Files\SAP\FrontEnd\SAPGUI\saplogon.exe")
```

## 🚨 Tratamento de Erros

O projeto inclui tratamento robusto de erros para:
- Instâncias SAP não encontradas
- Falhas na abertura do SAP Logon
- Problemas de conexão
- Sessões desconectadas ou inválidas
- Operações SAP com falha

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## ⚠️ Avisos Importantes

- Este projeto foi desenvolvido para ambientes Windows com SAP GUI instalado
- Certifique-se de ter as permissões adequadas para automação SAP em seu ambiente
- Teste sempre em ambiente de desenvolvimento antes de usar em produção
- As strings de conexão podem conter informações sensíveis - mantenha-as seguras

## 📞 Suporte

Para dúvidas, sugestões ou problemas, abra uma issue no repositório GitHub.
