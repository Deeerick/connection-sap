import os
import win32com.client as win32

from time import sleep
from config import STRING_SAP
from pywinauto import Desktop


def login_sap():
    try:
        # Tenta obter uma instância existente do SAP
        sap = win32.GetObject("SAPGUI").GetScriptingEngine
        connection = sap.Children(0)
        session = connection.Children(0)
        print('Procurando pelo SAP...')
        sleep(1)
        return session

    except Exception:
        print("SAP não encontrado, procurando pelo SAP Logon...")
        try:
            # Procura por uma janela do SAP Logon 800 aberta
            windows = Desktop(backend="uia").windows()
            sap800_window = None
            for w in windows:
                if "SAP Logon 800" in w.window_text():
                    sap800_window = w
                    break

            if sap800_window:
                print("SAP Logon já está aberto.")
                
            else:
                print("Abrindo SAP Logon...")
                os.startfile(r"C:\Program Files\SAP\FrontEnd\SAPGUI\saplogon.exe")
                sleep(10)

            print("Estabelecendo conexão com SAP...")
            SapGuiAuto = win32.GetObject("SAPGUI")
            application = SapGuiAuto.GetScriptingEngine
            connection = application.OpenConnectionByConnectionString(STRING_SAP, True)
            session = connection.Children(0)
            print('SAP iniciado e conectado com sucesso.')
            return session

        except Exception as e:
            print("Não foi possível abrir ou conectar ao SAP:", e)
            return None


def validate_session(session):
    """
    Valida se a sessão SAP está ativa e funcionando
    """
    try:
        if session is None:
            return False
        # Tenta acessar uma propriedade básica da sessão para verificar se está ativa
        session.Info.Transaction
        return True
    except Exception:
        return False


def safe_sap_operation(session, operation_func, error_message="Erro na operação SAP"):
    """
    Executa uma operação SAP com tratamento de erro seguro
    """
    try:
        if not validate_session(session):
            print("Sessão SAP inválida ou desconectada")
            return False
        return operation_func()
    except Exception as e:
        print(f"{error_message}: {e}")
        return False
