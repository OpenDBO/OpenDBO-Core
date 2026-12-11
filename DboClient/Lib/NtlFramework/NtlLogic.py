# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/NtlLogic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlFramework/NtlLogic.cpp` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlframework import *  # noqa: F403 (it is fine)
from NtlLogic import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

#
#
# constructor for CNtlLogic
#
def __init__(self):
    m_fFreeElapsed(0.0),
m_fSync30Elapsed(0.0),
m_fSync20Elapsed(0.0),
m_fSync10Elapsed(0.0)

#
#
# 각종 tick에 대한 event를 등록한다.
#
def Create(self) -> "bool":
    NTL_FUNCTION("CNtlLogic::Create")

    RWS.CEventHandler.RegisterMsg (g_EventUpdateTick, "g_EventUpdateTickStr", "float")

    NTL_RETURN(True)


#
#
# 각종 tick에 대한 등록된 event를 해제한다.
#
def Destroy(self) -> None:
    NTL_FUNCTION("CNtlLogic::Destroy")

    RWS.CEventHandler.UnRegisterMsg ( g_EventUpdateTick )

    NTL_RETURNVOID()

#
#
# simulation object에 update tick evnet를 보낸다.
# 또한 30, 20, 10 frame에 sync된 tick을 계산하여 보낸다.
#
def Update(self, fElapsed) -> None:
    if not m_bEnabled:
        return

    g_MsgTick.Id = g_EventUpdateTick
    m_fFreeElapsed = fElapsed

    g_MsgTick.pData = void(m_fFreeElapsed)
    SendMsg(g_MsgTick)

    # input을 얻어온다.
    # logic을 update 한다. (랜더링 객체 포함)
