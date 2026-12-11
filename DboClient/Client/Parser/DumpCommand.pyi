# -*- coding: utf-8 -*-
"""
DboClient/Client/Parser/DumpCommand.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Parser/DumpCommand.h` (119 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DumpCommand.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 12. 26
# Update		: 2006. 9. 29
# Abstract		: DBO dump command manager
#
# Desc         : 클라이언트에서 디버그용 메세지를 입력할 수 있도록 수정하였다
# DEBUG 모드에서만 동작한다
#
# 사용법 예
# 1) DUMP_DEBUG_MSG(DUMP_FLAG_MOVE, "좌표값이 잘못되었어요");
# 2) DUMP_DEBUG_MSG(DUMP_FLAG_MOVE, MakeStr("좌표값(x : %d, y : %d)이 잘못되었습니다", 30, 40));
# 3) DUMP_DEBUG_MSG(DUMP_FLAG_MOVE, MakeStr("%s가 없습니다", "몬스터"));
#

# #ifndef __DUMPCOMMAND_MANAGER_H__  (preprocessor? i barely know her)
__DUMPCOMMAND_MANAGER_H__ = True

from NtlStringUtil import *  # noqa: F403 (it is fine)
from NtlDumpTarget import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from JudgeDump import *  # noqa: F403 (it is fine)

CDBOCheatCommand = object  # forward declaration (python: "what is a forward declaration")


# #ifndef NDEBUG
DUMP_DEBUG_MSG = lambda eDumpType, msg: GetDumpCmdManager().OutPutClientMessage(eDumpType, msg)
# #else
DUMP_DEBUG_MSG = lambda eDumpType, msg: None
# #endif

class CDumpCmdManager:
    # friend class CDBOCheatCommand  (python has no friends)

    MAP_DUMPTARGET = dict
    MAP_JUDGEDUMP = dict

    # public:  (we are all consenting adults here)
    class EDumpTarget(IntEnum):
        DUMP_TARGET_CONSOLE = auto()
        DUMP_TARGET_GUI = auto()
        DUMP_TARGET_FILE = auto()

        NUM_DUMP_TARGET = auto()

    self.m_pInstance: "CDumpCmdManager" = None

    # private:  (we are all consenting adults here)
    self.m_apDumpTarget = [None] * NUM_DUMP_TARGET  # was CNtlDumpTarget[NUM_DUMP_TARGET]
    self.m_mapActiveTarget: "MAP_DUMPTARGET" = None
    self.m_mapActivejudgeDump: "MAP_JUDGEDUMP" = None

    self.m_hTargetSerialId: "SERIAL_HANDLE" = None
    self.m_hRegisterSerialId: "SERIAL_HANDLE" = None
    self.m_bSendOut: "RwBool" = None
    self.m_bRecvOut: "RwBool" = None

    self.m_pDBOCheatCommand: "CDBOCheatCommand" = None

    # private:  (we are all consenting adults here)

    def FindCmdTarget(self, iCmdId) -> "CNtlDumpTarget": ...


    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CDumpCmdManager": ...

    def SetTargetSerial(self, hSerialId) -> None: ...
    def SetRegisterSerial(self, hSerialId) -> None:
        m_hRegisterSerialId = hSerialId
    def SendPacekt(self, pPacket) -> None: ...
    def RecvPacket(self, pPacket) -> None: ...
    def RecvNet(self, pFormat) -> None: ...

    def Command(self, pCmd) -> "RwBool": ...
    def Command(self, pCmd) -> "RwBool": ...

    # 클라이언트의 콘솔로부터 입력받는 메세지이다
    def CleintConsoleCommand(self, pCmd) -> None: ...

    # 클라이언트에서 메세지를 보여준다.
    def OutPutClientMessage(self, eDumpType, pMessage) -> None: ...
    def OutPutClientMessage(self, eDumpType, pMessage) -> None: ...

    def ActiveDumpTarget(self, eDumpTarget, bActive) -> None: ...
    def ActiveDumpType(self, eDumpType, bActive) -> None: ...

    def OutputSobObj(self, uiSerialId) -> None: ...
    def OutputSobObj(self, dump, uiSeiralId) -> None: ...
    #/ woosungs_test 20090723
    def OutputDump(self, pMsg, iR=255, iG=255, iB=255) -> None: ...

    def IsOutputRecvPacketTarget(self, hSerial) -> "RwBool": ...

def GetDumpCmdManager() -> "CDumpCmdManager":
    return CDumpCmdManager.GetInstance()

def CallbackNetSendPacket(pData) -> None:
    if GetDumpCmdManager():
        GetDumpCmdManager().SendPacekt(pData)

# #endif
