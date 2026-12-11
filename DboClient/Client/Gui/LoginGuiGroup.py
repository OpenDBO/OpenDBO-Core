# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/LoginGuiGroup.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/LoginGuiGroup.cpp` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from LoginGuiGroup import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

from LogoGui import *  # noqa: F403 (it is fine)
from ContractGui import *  # noqa: F403 (it is fine)
from LoginGui import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pLogoGui(NULL)
    def m_pContractGui(arg0) -> ",":
        def m_pLogin(arg0) -> ",":
            pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CLogInGuiGroup::Create")

    # logo gui
    m_pLogoGui = NTL_NEW CLogoGui("LogoGui")
    if not m_pLogoGui.Create():
        m_pLogoGui.Destroy()
        NTL_DELETE(m_pLogoGui)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pLogoGui)

    # contract gui
    m_pContractGui = NTL_NEW CContractGui("ContractGui")
    if not m_pContractGui.Create():
        m_pContractGui.Destroy()
        NTL_DELETE(m_pContractGui)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pContractGui)

    # login gui
    m_pLogin = NTL_NEW CLogInGui("LogInGui")
    if not m_pLogin.Create():
        m_pLogin.Destroy()
        NTL_DELETE(m_pLogin)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pLogin)

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CLogInGuiGroup::Destroy")

    if m_pLogoGui:
        CNtlPLGuiManager.GetInstance().RemoveGui(m_pLogoGui)
        m_pLogoGui.Destroy()
        NTL_DELETE(m_pLogoGui)

    if m_pContractGui:
        CNtlPLGuiManager.GetInstance().RemoveGui(m_pContractGui)
        m_pContractGui.Destroy()
        NTL_DELETE(m_pContractGui)

    if m_pLogin:
        CNtlPLGuiManager.GetInstance().RemoveGui(m_pLogin)
        m_pLogin.Destroy()
        NTL_DELETE(m_pLogin)



    NTL_RETURNVOID()
