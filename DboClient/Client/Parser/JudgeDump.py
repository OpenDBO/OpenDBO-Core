# -*- coding: utf-8 -*-
"""
DboClient/Client/Parser/JudgeDump.py

Python module, lovingly hand-ported from `DboClient/Client/Parser/JudgeDump.cpp` (277 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from JudgeDump import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from NtlPacketUG import *  # noqa: F403 (it is fine)
from NtlPacketGU import *  # noqa: F403 (it is fine)
from NtlPacketUtil import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# cleint
from DumpCommand import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    dBUFFER_SIZE = 1024

    acBuffer = ""


#////////////////////////////////////////////////////////////////////////
#			CJudgeDefaultDump
#////////////////////////////////////////////////////////////////////////

def GetDump_Message(self, pwcMessage) -> "char":
    .WideCharToMultiByte(GetACP(), 0, pwcMessage, -1, acBuffer, dBUFFER_SIZE, None, None)
    return acBuffer


#////////////////////////////////////////////////////////////////////////
#			CJudgeActionDump
#////////////////////////////////////////////////////////////////////////

def GetDump_SendPacket(self, pPacket) -> "char":
    pHeader = pPacket
    wOpCode = pHeader.wOpCode

    # avooo's command : 너무 많은 패킷이 출력이 되어 주석처리 하겠습니다
    #
    # const char *pOpString = NtlGetPacketName(wOpCode);
    # if(pOpString)
    # {
    # dump.Color(255, 255, 0);
    # dump.Format("Send Net(%s) => Net op code \n\n", pOpString);
    # dump.Dump();
    # }

    match wOpCode:
        case UG_CHAR_MOVE:
            pCharMove = pPacket
            sprintf_s(acBuffer, dBUFFER_SIZE, "Send Net(UG_CHAR_MOVE) => Avatar , curr pos(%f, %f, %f), dir(%f, %f), dirflag(%d)\n\n", pCharMove.vCurLoc.x, pCharMove.vCurLoc.y, pCharMove.vCurLoc.z, pCharMove.vCurDir.x, pCharMove.vCurDir.z, pCharMove.byMoveDirection)
            return acBuffer
        case UG_CHAR_DEST_MOVE:
            pCharDestMove = pPacket
            sprintf_s(acBuffer, dBUFFER_SIZE, "Send Net(UG_CHAR_DEST_MOVE) => Avatar , dest pos(%f, %f, %f)\n\n", pCharDestMove.vDestLoc.x, pCharDestMove.vDestLoc.y, pCharDestMove.vDestLoc.z)
            return acBuffer
        case UG_CHAR_CHANGE_DIRECTION_ON_FLOATING:
            sprintf_s(acBuffer, dBUFFER_SIZE, "Send Net(UG_CHAR_CHANGE_DIRECTION_ON_FLOATING) => Avatar \n\n")
            return acBuffer
        case UG_CHAR_JUMP:
            sprintf_s(acBuffer, dBUFFER_SIZE, "Send Net(UG_CHAR_JUMP) => Avatar\n\n")
            return acBuffer
        case UG_CHAR_JUMP_END:
            sprintf_s(acBuffer, dBUFFER_SIZE, "Send Net(UG_CHAR_JUMP_END) => Avatar\n\n")
            return acBuffer
        case UG_CHAR_TOGG_SITDOWN:
            sprintf_s(acBuffer, dBUFFER_SIZE, "Send Net(UG_CHAR_TOGG_SITDOWN) => Avatar\n\n")
            return acBuffer
        case UG_CHAR_CHARGE:
            pJumpEnd = pPacket
            sprintf_s(acBuffer, dBUFFER_SIZE, "Send Net(UG_CHAR_CHARGE, %d ) => Avatar\n\n", pJumpEnd.bCharge)
            return acBuffer
        case UG_ITEM_MOVE_REQ:
            sprintf_s(acBuffer, dBUFFER_SIZE, "Send Net(UG_ITEM_MOVE_REQ) => Avatar \n\n")
            return acBuffer
        case UG_CHAR_TOGG_FIGHTING:
            pFightingMode = pPacket
            sprintf_s(acBuffer, dBUFFER_SIZE, "Send Net(UG_CHAR_TOGG_FIGHTING) => flag(%d)\n\n", pFightingMode.bFightMode)
            return acBuffer

    return None

def GetDump_RecvPacket(self, pPacket) -> "char":
    pHeader = pPacket
    wOpCode = pHeader.wOpCode
    pOpString = NtlGetPacketName(wOpCode)

    match wOpCode:
        case GU_CHAR_JUMP:
            pJump = pPacket
            pSobObj = GetNtlSobManager().GetSobObject(pJump.handle)

            if pSobObj:
                pName = Logic_GetName(pSobObj)
                if pName:
                    sprintf_s(acBuffer, dBUFFER_SIZE, "Recv Net(%s - %s) => handle(%u), name(%s)\n\n", pOpString, pSobObj.GetClassName(), pJump.handle, pName)
                else:
                    sprintf_s(acBuffer, dBUFFER_SIZE, "Recv Net(%s - %s) => handle(%u) \n\n", pOpString, pSobObj.GetClassName(), pJump.handle)
            else:
                sprintf_s(acBuffer, dBUFFER_SIZE, "Recv Net(%s) => handle(%u) \n\n", pOpString, pJump.handle)

            return acBuffer
        case GU_CHAR_JUMP_END:
            pJumpEnd = pPacket
            pSobObj = GetNtlSobManager().GetSobObject(pJumpEnd.handle)

            if pSobObj:
                pName = Logic_GetName(pSobObj)
                if pName:
                    sprintf_s(acBuffer, dBUFFER_SIZE, "Recv Net(%s - %s) => handle(%u), name(%s)\n\n", pOpString, pSobObj.GetClassName(), pJumpEnd.handle, pName)
                else:
                    sprintf_s(acBuffer, dBUFFER_SIZE, "Recv Net(%s - %s) => handle(%u) \n\n", pOpString, pSobObj.GetClassName(), pJumpEnd.handle)
            else:
                sprintf_s(acBuffer, dBUFFER_SIZE, "Recv Net(%s) => handle(%u) \n\n", pOpString, pJumpEnd.handle)

            return acBuffer
        case GU_CHAR_MOVE:
            pCharMove = pPacket

            if pCharMove.handle == Logic_GetAvatarTargetHandle():
                sprintf_s(acBuffer, dBUFFER_SIZE, "Recv Net(GU_CHAR_MOVE) => handle(%u) , curr pos(%f, %f, %f), dir(%f, %f), dirflag(%d)\n\n", pCharMove.handle, pCharMove.vCurLoc.x, pCharMove.vCurLoc.y, pCharMove.vCurLoc.z, pCharMove.vCurDir.x, pCharMove.vCurDir.z, pCharMove.byMoveDirection)
                return acBuffer
        case GU_CHAR_DEST_MOVE:
            pCharDestMove = pPacket
            if GetDumpCmdManager().IsOutputRecvPacketTarget(pCharDestMove.handle):
                pSobObj = GetNtlSobManager().GetSobObject(pCharDestMove.handle)
                if pSobObj:
                    byServerState = 0, byClientState = 0
                    chState = [None] * 124  # was char[124]
                    CNtlSLEventGenerator.SobGetState(pSobObj.GetSerialID(), byServerState, byClientState, chState)
                    sprintf_s(acBuffer, dBUFFER_SIZE, "Recv Net(%s, %s) => handle(%u), dest count (%d), dest pos(%f, %f, %f), server state(%s), client state(%d, %s) \n\n", pOpString, pSobObj.GetClassName(), pSobObj.GetSerialID(), pCharDestMove.byDestLocCount, pCharDestMove.avDestLoc[0].x, pCharDestMove.avDestLoc[0].y, pCharDestMove.avDestLoc[0].z, NtlGetCharStateString(byServerState), byClientState, chState)
                    return acBuffer
        case GU_ITEM_MOVE_RES:
            sprintf_s(acBuffer, dBUFFER_SIZE, "Recv Net(GU_ITEM_MOVE_RES) => Avatar \n\n")
            return acBuffer
        case GU_CHAR_ACTION_ATTACK:
            pActionAttack = pPacket

            if GetDumpCmdManager().IsOutputRecvPacketTarget(pActionAttack.hSubject):
                pOpString = NtlGetPacketName(wOpCode)
                pSobObj = GetNtlSobManager().GetSobObject(pActionAttack.hSubject)
                sprintf_s(acBuffer, dBUFFER_SIZE, "Recv Net(%s - %s : attresult %d, chainflag %d, attacksequence %d, shift(%f, %f, %f), tick time(%u)  \n\n", pOpString, pSobObj.GetClassName(), pActionAttack.byAttackResult, pActionAttack.bChainAttack, pActionAttack.byAttackSequence, pActionAttack.vShift.x, pActionAttack.vShift.y, pActionAttack.vShift.z, GetTickCount()); return acBuffer; } } } return None; } char* CJudgeSobCreateDestoryDump.GetDump_RecvPacket(void* pPacket) { sNTLPACKETHEADER *pHeader = pPacket; RwUInt16 wOpCode = pHeader.wOpCode; const char *pOpString = NtlGetPacketName(wOpCode); switch(wOpCode) { case GU_OBJECT_CREATE: { sGU_OBJECT_CREATE *pObjCreate = pPacket; sprintf_s(acBuffer, dBUFFER_SIZE, "Recv Net(%s) => handle(%u)\n\n", pOpString, pObjCreate.handle); return acBuffer; } case GU_OBJECT_DESTROY: { sGU_OBJECT_DESTROY *pObjDestroy = pPacket; CNtlSob *pSobObj = GetNtlSobManager().GetSobObject(pObjDestroy.handle); if(pSobObj) { const WCHAR *pName = Logic_GetName(pSobObj); ifsprintf_s(acBuffer, dBUFFER_SIZE, "Recv Net(%s - %s) => handle(%u), name(%s)\n\n", pOpString, pSobObj.GetClassName(), pObjDestroy.handle, pName); else sprintf_s(acBuffer, dBUFFER_SIZE, "Recv Net(%s - %s) => handle(%u) \n\n", pOpString, pSobObj.GetClassName(), pObjDestroy.handle); return acBuffer; } else { sprintf_s(acBuffer, dBUFFER_SIZE, "Recv Net(%s) => handle(%u) \n\n", pOpString, pObjDestroy.handle); return acBuffer; } } } return None; }
