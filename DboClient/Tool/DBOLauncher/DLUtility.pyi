# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/DLUtility.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncher/DLUtility.h` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DLUtility.h
# Author		:
# Copyright		: (주) NTL
# Date			:
# Abstract		:
#
# Desc          :
#


# pragma once: Python only imports a module once, so this is now a feature


from DBOLauncherDef import *  # noqa: F403 (it is fine)
from DLEventSys import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# 현재 구동되는 클라이언트의 Language type을 얻어내는 함수
#
#////////////////////////////////////////////////////////////////////////


def GetLanguageType() -> "eDL_LANGUAGE_TYPE": ...


#////////////////////////////////////////////////////////////////////////
#
# 현재 구동중인 system을 얻어온다
#
#////////////////////////////////////////////////////////////////////////


CDLProcessSys = object  # forward declaration (python: "what is a forward declaration")
CDLMessageSys = object  # forward declaration (python: "what is a forward declaration")
CDLIntegritySys = object  # forward declaration (python: "what is a forward declaration")
CDLSkinSys = object  # forward declaration (python: "what is a forward declaration")
CDLStateSys = object  # forward declaration (python: "what is a forward declaration")

def GetProcessSys() -> "CDLProcessSys": ...
def GetEventSys() -> "CDLEventSys": ...
def GetMessageSys() -> "CDLMessageSys": ...
def GetIntegritySys() -> "CDLIntegritySys": ...
def GetSkinSys() -> "CDLSkinSys": ...
def GetStateSys() -> "CDLStateSys": ...


#////////////////////////////////////////////////////////////////////////
#
# Event
#
#////////////////////////////////////////////////////////////////////////


def DLSendEvent(eMsg, pData) -> None: ...
def DLPostEvent(eMsg, pData) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# Message
#
#////////////////////////////////////////////////////////////////////////


extern void DLSendMessage_ToUser( unsigned int uiMsgID ); /*eDL_MSG*/
def DLSendMessage_ForDebug(strMsg) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# Attach back-slash
#
#////////////////////////////////////////////////////////////////////////


def AttachBackSlash(strString) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
# Directory
#
#////////////////////////////////////////////////////////////////////////


def MakeDirectory(strPath) -> "bool": ...
