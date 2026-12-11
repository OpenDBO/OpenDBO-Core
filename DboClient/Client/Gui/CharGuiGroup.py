# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CharGuiGroup.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/CharGuiGroup.cpp` (93 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from CharGuiGroup import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

from CharCreateGui import *  # noqa: F403 (it is fine)
from CharSelectGui import *  # noqa: F403 (it is fine)
from ServerSelectGui import *  # noqa: F403 (it is fine)
from BackboardGui import *  # noqa: F403 (it is fine)


AddGuiMacro = lambda pGui, classname, szName: None
{ \
pGui = NTL_NEW classname(szName);\
if not pGui.Create():
    \
{ \
pGui.Destroy(); \
NTL_DELETE(pGui); \
NTL_RETURN(False); \
\
CNtlPLGuiManager.GetInstance().AddGui(pGui); \


RemoveGuiMacro = lambda pGui: None
{ \
if pGui:
    \
{ \
CNtlPLGuiManager.GetInstance().RemoveGui(pGui); \
pGui.Destroy(); \
NTL_DELETE(pGui); \
\

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pTurnOverBackboard(NULL)
    ,m_pCharCreate(None)
,m_pCharSelect(None)
,m_pServerSelect(None)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION("CCharGuiGroup::Create")

    pResMgr = CNtlPLGuiManager.GetInstance().GetReourceManager()
    pResMgr.AddPage("gui\\Lobby.rsr")

    # 캐릭터 만들기
    AddGuiMacro(m_pCharCreate, CCharCreateGuiGui, "CharCreate")

    # 캐릭터 셀렉트
    AddGuiMacro(m_pCharSelect, CCharSelectGui, "CharSelect")

    # 서버 셀렉트
    AddGuiMacro(m_pServerSelect, CServerSelectGui, "ServerSelect")

    # 로비 화면 전환 이펙트
    AddGuiMacro(m_pTurnOverBackboard, CBackboardGui, "LobbyTurnOver")

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CCharGuiGroup::Destroy")

    RemoveGuiMacro(m_pCharCreate)
    RemoveGuiMacro(m_pCharSelect)
    RemoveGuiMacro(m_pServerSelect)
    RemoveGuiMacro(m_pTurnOverBackboard)

    pResMgr = CNtlPLGuiManager.GetInstance().GetReourceManager()
    pResMgr.RemovePage("Lobby.rsr")

    NTL_RETURNVOID()

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CCharGuiGroup::HandleEvents")

    NTL_RETURNVOID()
