# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLMailSystem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLMailSystem.h` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_MAIL_SYSTEM_H__  (preprocessor? i barely know her)
__NTL_MAIL_SYSTEM_H__ = True

# core
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlMail import *  # noqa: F403 (it is fine)

class CNtlMailSystem(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eMAILSYSTEM_ABILITY_TYPE(IntEnum):
        MAILSYSTEM_ABILITY_NONE = 0x00000000
        MAILSYSTEM_ABILITY_SEND = 0x00000001
        MAILSYSTEM_ABILITY_READ = 0x00000002
        MAILSYSTEM_ABILITY_ATTACH_SEND = 0x00000004
        MAILSYSTEM_ABILITY_ATTACH_ACCEPT = 0x00000008
        MAILSYSTEM_ABILITY_ALL = 0xFFFFFFFF

    class eMAILSYSTEM_NOTIFY_TYPE(IntEnum):
        MAILSYSTEM_NOTIFY_TYPE_NONE = 0x00000000
        MAILSYSTEM_NOTIFY_TYPE_NEWMAIL = 0x00000001  #/< 새로운 메일이 있다는 것을 알림

    class eMAILSYSTEM_NOTIFY_VALUE(IntEnum):
        MAILSYSTEM_NOTIFY_VALUE_NONE = 0x00000000
        MAILSYSTEM_NOTIFY_VALUE_MAIL_NORMAL = 0x00000001  #/< 일반 메일 존재
        MAILSYSTEM_NOTIFY_VALUE_MAIL_MANAGER = 0x00000002  #/< GM 메일 존재
        MAILSYSTEM_NOTIFY_VALUE_MAIL_FULL = 0x00000004  #/< 메일이 가득참

    MAIL_ID_VEC = list
    MAIL_PROFILE_MAP = dict

    # protected:  (we are all consenting adults here)
    self.m_hObject: "SERIAL_HANDLE" = None
    self.m_vecMailID: "MAIL_ID_VEC" = None
    self.m_mapMailProfile: "MAIL_PROFILE_MAP" = None

    self.m_uiMailNum: "RwUInt32" = None

    self.m_bAway: "RwBool" = None
    self.m_uiNotify: "RwUInt32" = None
    self.m_bMailStart: "RwBool" = None

    self.m_uiMailCount: "RwUInt32" = None
    self.m_uiUnreadMailCountNormal: "RwUInt32" = None
    self.m_uiUnreadMailCountManager: "RwUInt32" = None
    self.m_uiOldUnreadMailCountNormal: "RwUInt32" = None
    self.m_uiOldUnreadMailCountManager: "RwUInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)
    def GetMail(self, outMailProfile, mailID) -> "RwBool": ...
    def GetMail(self, outMailProfile, uiIndex, bReverse) -> "RwBool": ...

    def GetAbility(self) -> "RwUInt32": ...
    def GetUseObjectSerial(self) -> "SERIAL_HANDLE":
        return m_hObject

    def GetMailCount(self) -> "RwUInt32":
        return m_uiMailCount
    def GetUnreadMailCountNormal(self) -> "RwUInt32":
        return m_uiUnreadMailCountNormal
    def GetUnreadMailCountManager(self) -> "RwUInt32":
        return m_uiUnreadMailCountManager

    def IsAway(self) -> "RwBool":
        return m_bAway

    # protected:  (we are all consenting adults here)
    def AddMail(self, pMailProfile) -> "RwUInt32": ...
    def DelMail(self, mailID) -> "RwUInt32": ...
    def GetMail(self, mailID) -> "sMAIL_PROFILE": ...

    def ClearMail(self) -> None: ...
    def ReloadMail(self, uiCount, pmailID) -> None: ...

    def SortMail(self) -> None: ...
    def SortMailCompare(self, mailIDLeft, mailIDRight) -> "bool": ...

    def CheckMailSystemNotify(self, uiMailCount, uiUnreadMailCountNormal, uiUnreadMailCountManager) -> None: ...

# #endif
