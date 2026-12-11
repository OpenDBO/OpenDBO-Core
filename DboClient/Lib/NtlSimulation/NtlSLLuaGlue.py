# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLLuaGlue.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLLuaGlue.cpp` (3219 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSLLuaGlue import *  # noqa: F403 (it is fine)

#lua
from NtlLuaState import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlInstanceEffect import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlDNController import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLLuaGlueStuff import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSobProjectileAttr import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlFSMStateBase import *  # noqa: F403 (it is fine)
from NtlBehaviorBase import *  # noqa: F403 (it is fine)
from NtlSobProjectile import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlDTNode import *  # noqa: F403 (it is fine)
from NtlDTCinematicManager import *  # noqa: F403 (it is fine)
from NtlSLTBCrowdController import *  # noqa: F403 (it is fine)
from NtlSLTBCrowdManager import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)


NTL_LUA_GLUE_RESULT_YES = 1
NTL_LUA_GLUE_RESULT_NO = 0

g_pLuaState = None

if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # typedef struct
    if True:  # scoped block (python does not have those, so here is an if)
        name: "char" = None
        int (*func)(lua_State *)

SLGlue = [None] * 0  # was SSLLuaGlueDef[]

SSLLuaGlueDef SLGlue[] =
    # Lua run script

    # Lua register function

    # 물리적/논리적 객체 생성 함수

    # data를 참조할 actor 객체 설정

    # transform position에 관련된 함수

    # transform direction에 관련된 함수

    # transform scale에 관련된 함수

    # attach에 관련된 함수.

    # actor 정보와 관련된 함수.

    # camera에 관련된 함수.

    # actor에 관련된 함수.

    # Logic => Skill camera control 속성에 관련된 함수.

    # presentation => day and night에 관련된 함수.

    # Logic => cinematic 연출에 관련된 함수.

    # 연출 관련



MAX_LUAFUNC_LEN = 128
MAX_LUACMD_LEN = 256

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    fpSLSetupData = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpSobCreate = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpSobDestroy = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpCharStateEnter = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpCharStateExit = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpCharBehaviorEnter = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpCharBehaviorExit = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpAttack = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpHurt = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpSkillCastingEnter = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpSkillCastingExit = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpSkillActionEnter = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpSkillActionExit = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpHTBSkillStepEnter = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpHTBSkillStepExit = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpHTBCameraStart = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpDragonDNEnter = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpExplosionCamera = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]
    fpObserverCamera = [None] * MAX_LUAFUNC_LEN  # was char[MAX_LUAFUNC_LEN]

g_LuaExecFunc: "SLuaExecFunc" = None


def LuaState_ErrorHandler(pError) -> None:
    NtlLogFilePrint(RwChar(pError))


def GetLuaState() -> "CNtlLuaState":
    return g_pLuaState

def SLLua_CreateState() -> None:
    if g_pLuaState:
        NTL_DELETE(g_pLuaState)
        g_pLuaState = None

    g_pLuaState = NTL_NEW CNtlLuaState
    g_pLuaState.LinkErrorHandler(LuaState_ErrorHandler)


    # init the glue functions required for the GUI
    while True:  # was: for(int i=0; SLGlue[i].name; i++)  TODO(snake): figure out what this loop does
        g_pLuaState.AddFunction(SLGlue[i].name, SLGlue[i].func)

def SLLua_Compile() -> None:
    if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_SCRIPT:
        pBuffer = None
        nBufferSize: "int" = None

        GetNtlResourcePackManager().LoadScript("script\\sl.lua", (void**)&pBuffer, nBufferSize )

        DBO_ASSERTE( pBuffer )

        if pBuffer:
            pString = NTL_NEW char[nBufferSize+1]
            memcpy(pString, pBuffer, nBufferSize)
            pString[nBufferSize] = 0

            g_pLuaState.RunString(pString)

            NTL_ARRAY_DELETE( pString )
            NTL_ARRAY_DELETE( pBuffer )
    else:
        g_pLuaState.RunScript("script\\sl.lua")

    # sl setup data setting lua 실행.
    LuaExec_SLSetupData()

def SLLua_Setup() -> None:
    SLLua_CreateState()

    SLLua_Compile()

def SLLua_Release() -> None:
    if g_pLuaState:
        NTL_DELETE(g_pLuaState)
        g_pLuaState = None

def LuaExec_SLSetupData() -> None:
    if g_pLuaState == None:
        return

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u)", g_LuaExecFunc.fpSLSetupData, 1)
    g_pLuaState.RunString(chCmd)

def LuaExec_SobCreate(pSobObj) -> None:
    # (형석 - 아직 사용 안함)
    return

    if g_pLuaState == None:
        return

    GetLuaGlueStack().Reset()
    GetLuaGlueStack().SetActiveObj(LUA_STACK_ACTIVEOBJ_SOB, void(pSobObj))

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u,%u,%u)", g_LuaExecFunc.fpSobCreate, pSobObj.GetSerialID(), pSobObj.GetClassID(), pSobObj.GetVisualLuaID())
    g_pLuaState.RunString(chCmd)

def LuaExec_SobDestroy(pSobObj) -> None:
    # (형석 - 아직 사용 안함)
    return

    if g_pLuaState == None:
        return

    GetLuaGlueStack().Reset()
    GetLuaGlueStack().SetActiveObj(LUA_STACK_ACTIVEOBJ_SOB, void(pSobObj))

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u,%u)", g_LuaExecFunc.fpSobDestroy, pSobObj.GetSerialID(), pSobObj.GetClassID())
    g_pLuaState.RunString(chCmd)

def LuaExec_CharStateEnter(uiSerialId, pState) -> None:
    # (형석 - 아직 사용 안함)
    return

    if g_pLuaState == None:
        return

    GetLuaGlueStack().Reset()
    GetLuaGlueStack().SetActiveObj(LUA_STACK_ACTIVEOBJ_STATE, void(pState))

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u,%u)", g_LuaExecFunc.fpCharStateEnter, uiSerialId, pState.GetStateId())
    g_pLuaState.RunString(chCmd)

def LuaExec_CharStateExit(uiSerialId, pState) -> None:
    # (형석 - 아직 사용 안함)
    return

    if g_pLuaState == None:
        return

    GetLuaGlueStack().Reset()
    GetLuaGlueStack().SetActiveObj(LUA_STACK_ACTIVEOBJ_STATE, void(pState))

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u,%u)", g_LuaExecFunc.fpCharStateExit, uiSerialId, pState.GetStateId())
    g_pLuaState.RunString(chCmd)

def LuaExec_CharBehaviorEnter(uiSerialId, pBehavior) -> None:
    # (형석 - 아직 사용 안함)
    return

    if g_pLuaState == None:
        return

    GetLuaGlueStack().Reset()
    GetLuaGlueStack().SetActiveObj(LUA_STACK_ACTIVEOBJ_BEHAVIOR, void(pBehavior))

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u,%u)", g_LuaExecFunc.fpCharBehaviorEnter, uiSerialId, pBehavior.GetBehaviorId())
    g_pLuaState.RunString(chCmd)

def LuaExec_CharBehaviorExit(uiSerialId, pBehavior) -> None:
    # (형석 - 아직 사용 안함)
    return

    if g_pLuaState == None:
        return

    GetLuaGlueStack().Reset()
    GetLuaGlueStack().SetActiveObj(LUA_STACK_ACTIVEOBJ_BEHAVIOR, void(pBehavior))

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u,%u)", g_LuaExecFunc.fpCharBehaviorExit, uiSerialId, pBehavior.GetBehaviorId())
    g_pLuaState.RunString(chCmd)

def LuaExec_Attack(uiAttackerSerialId, uiDefenderSerialId, pHit) -> None:
    # (Fluorite - not yet used)
    return

    if g_pLuaState == None:
        return

    GetLuaGlueStack().Reset()
    GetLuaGlueStack().SetHit(pHit)

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u,%u)", g_LuaExecFunc.fpAttack, uiAttackerSerialId, uiDefenderSerialId)
    g_pLuaState.RunString(chCmd)


def LuaExec_Hurt(uiAttackerSerialId, uiDefenderSerialId, pHit) -> None:
    # (형석 - 아직 사용 안함)
    return

    if g_pLuaState == None:
        return

    GetLuaGlueStack().Reset()
    GetLuaGlueStack().SetHit(pHit)

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u,%u)", g_LuaExecFunc.fpHurt, uiAttackerSerialId, uiDefenderSerialId)
    g_pLuaState.RunString(chCmd)

def LuaExec_SkillCastingEnter(uiSerialId, uiSkillId) -> None:
    if g_pLuaState == None:
        return

    GetLuaGlueStack().Reset()

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u,%u)", g_LuaExecFunc.fpSkillCastingEnter, uiSerialId, uiSkillId)
    g_pLuaState.RunString(chCmd)

def LuaExec_SkillCastingExit(uiSerialId, uiSkillId, uiSkillSuccess) -> None:
    if g_pLuaState == None:
        return

    GetLuaGlueStack().Reset()

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u,%u,%u)", g_LuaExecFunc.fpSkillCastingExit, uiSerialId, uiSkillId, uiSkillSuccess)
    g_pLuaState.RunString(chCmd)

def LuaExec_SkillActionEnter(uiSerialId, uiSkillId) -> None:
    if g_pLuaState == None:
        return

    GetLuaGlueStack().Reset()

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u,%u)", g_LuaExecFunc.fpSkillActionEnter, uiSerialId, uiSkillId)
    g_pLuaState.RunString(chCmd)

def LuaExec_SkillActionExit(uiSerialId, uiSkillId) -> None:
    if g_pLuaState == None:
        return

    GetLuaGlueStack().Reset()

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u,%u)", g_LuaExecFunc.fpSkillActionExit, uiSerialId, uiSkillId)
    g_pLuaState.RunString(chCmd)

def LuaExec_HTBSkillStepEnter(uiSerialId, uiHtbTblId, uiSkillTblId, uiStepId) -> None:
    if g_pLuaState == None:
        return

    GetLuaGlueStack().Reset()

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u,%u,%u,%u)", g_LuaExecFunc.fpHTBSkillStepEnter, uiSerialId, uiHtbTblId, uiSkillTblId, uiStepId)
    g_pLuaState.RunString(chCmd)

def LuaExec_HTBSkillStepExit(uiSerialId, uiHtbTblId, uiSkillTblId, uiStepId) -> None:
    if g_pLuaState == None:
        return

    GetLuaGlueStack().Reset()

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u,%u,%u,%u)", g_LuaExecFunc.fpHTBSkillStepExit, uiSerialId, uiHtbTblId, uiSkillTblId, uiStepId)
    g_pLuaState.RunString(chCmd)


def LuaExec_HTBCameraStart(uiAttackSerialId, uiTargetSerialId, uiHtbTblId) -> None:
    if g_pLuaState == None:
        return

    GetLuaGlueStack().SetHTBAttackSerialId(uiAttackSerialId)
    GetLuaGlueStack().SetHTBTargetSerialId(uiTargetSerialId)

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u)", g_LuaExecFunc.fpHTBCameraStart, uiHtbTblId)
    g_pLuaState.RunString(chCmd)

def LuaExec_DragonDNEnter() -> None:
    if g_pLuaState == None:
        return

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, "%s()", g_LuaExecFunc.fpDragonDNEnter)
    g_pLuaState.RunString(chCmd)


def LuaExec_ExplosionCamera(uiExplosionId) -> None:
    if g_pLuaState == None:
        return

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, MAX_LUACMD_LEN, "%s(%u)", g_LuaExecFunc.fpExplosionCamera, uiExplosionId)
    g_pLuaState.RunString(chCmd)

def LuaExec_ObserverCamera(uiIndex) -> None:
    if g_pLuaState == None:
        return

    chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
    sprintf_s(chCmd, "%s(%u)", g_LuaExecFunc.fpObserverCamera, uiIndex)
    g_pLuaState.RunString(chCmd)

def LuaExec_DirectionStep(pcStepName) -> None:
    if g_pLuaState == None:
        return

    if not pcStepName:
        return

    g_pLuaState.RunString(pcStepName)


#////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////
#
#	Lua Glue Function
#
#////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////

#//////////////////////////////////////////////////////////////////////////
# lua run script
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_RunScript(L) -> "int":
    pLuaFile = g_pLuaState.GetStringArgument(1)
    if g_pLuaState:
        chCmd = [None] * MAX_LUACMD_LEN  # was char[MAX_LUACMD_LEN]
        sprintf_s(chCmd, MAX_LUACMD_LEN, "script\\%s", pLuaFile)

        if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_SCRIPT:
            pBuffer = None
            nBufferSize: "int" = None

            GetNtlResourcePackManager().LoadScript( chCmd, (void**)&pBuffer, nBufferSize )

            DBO_ASSERTE( pBuffer )

            if pBuffer:
                pString = NTL_NEW char[nBufferSize+1]
                memcpy(pString, pBuffer, nBufferSize)
                pString[nBufferSize] = 0

                g_pLuaState.RunString(pString)

                NTL_ARRAY_DELETE( pString )
                NTL_ARRAY_DELETE( pBuffer )
        else:
            g_pLuaState.RunScript(chCmd)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# lua register function
#//////////////////////////////////////////////////////////////////////////
LUA_REGISTER = lambda funcName: None
pKey = g_pLuaState.GetStringArgument(1);\
strcpy_s(funcName, MAX_LUAFUNC_LEN, pKey);\
return NTL_LUA_GLUE_RESULT_NO

def LuaGlue_RegisterSLSetupData(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpSLSetupData)

def LuaGlue_RegisterSobCreate(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpSobCreate)

def LuaGlue_RegisterSobDestroy(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpSobDestroy)

def LuaGlue_RegisterCharStateEnter(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpCharStateEnter)

def LuaGlue_RegisterCharStateExit(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpCharStateExit)

def LuaGlue_RegisterCharBehaviorEnter(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpCharBehaviorEnter)

def LuaGlue_RegisterCharBehaviorExit(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpCharBehaviorExit)

def LuaGlue_RegisterAttack(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpAttack)

def LuaGlue_RegisterHurt(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpHurt)

def LuaGlue_RegisterSkillCastingEnter(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpSkillCastingEnter)

def LuaGlue_RegisterSkillCastingExit(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpSkillCastingExit)

def LuaGlue_RegisterSkillActionEnter(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpSkillActionEnter)

def LuaGlue_RegisterSkillActionExit(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpSkillActionExit)

def LuaGlue_RegisterHTBSkillStepEnter(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpHTBSkillStepEnter)

def LuaGlue_RegisterHTBSkillStepExit(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpHTBSkillStepExit)

def LuaGlue_RegisterHTBCameraStart(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpHTBCameraStart)

def LuaGlue_RegisterDragonDNEnter(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpDragonDNEnter)

def LuaGlue_RegisterExplosionCamera(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpExplosionCamera)

def LuaGlue_RegisterObserverCamera(L) -> "int":
    LUA_REGISTER(g_LuaExecFunc.fpObserverCamera)


#//////////////////////////////////////////////////////////////////////////
# lua 물리적/논리적 객체 생성 함수
#//////////////////////////////////////////////////////////////////////////


#//////////////////////////////////////////////////////////////////////////
#  des : effect를 생성하는 lua glue 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : effect property key name.
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_CreateEffect(L) -> "int":
    return 0

    #
    # const char *pKey = g_pLuaState->GetStringArgument(1);
    #
    # if(pKey == NULL)
    # {
    # NtlLogFilePrint("LuaGlue_CreateEffect Function Error!!! - effect key is NULL");
    # return INVALID_SERIAL_ID;
    # }
    #
    # CNtlSobActor *pReferActor = GetLuaGlueStack()->GetReferActor();
    # if(pReferActor == NULL)
    # {
    # NtlLogFilePrintArgs("LuaGlue_CreateEffect(%s) Function Error!!! - active parent actor is NUll", pKey);
    # return INVALID_SERIAL_ID;
    # }
    #
    # CNtlPLEntity *pPLEntity = GetSceneManager()->CreateEntity(PLENTITY_EFFECT, pKey);
    # if(pPLEntity == NULL)
    # {
    # NtlLogFilePrintArgs("LuaGlue_CreateEffect Function Error!!! - not exist effect key(%s)", pKey);
    # return INVALID_SERIAL_ID;
    # }
    #
    # GetLuaGlueStack()->SetPLEntity(pPLEntity);
    #
    # if(!pPLEntity->IsAutoDelete())
    # {
    # RwBool bRet = GetLuaGlueStack()->AddActivePLEntity(pPLEntity);
    # if(!bRet)
    # {
    # NtlLogFilePrintArgs("LuaGlue_CreateEffect Function Warning!!! - can't add effect key(%s)", pKey);
    # }
    # }
    #
    # RwV3d vPos = pReferActor->GetPosition();
    # pPLEntity->SetPosition(&vPos);
    #
    # return 0;


#/////////////////////////////////////////////////////////////////////////
#  des : sound play lua glue 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : sound file name.
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_CreateSound(L) -> "int":
    pFileName = g_pLuaState.GetStringArgument(1)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
#  des : active actor를 설정하는 lua glue 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : actor serial id
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_ActiveActor(L) -> "int":
    uiSerialId = g_pLuaState.GetNumberArgument(1)
    pSobObj = GetNtlSobManager().GetSobObject(uiSerialId)
    if pSobObj == None:
        NtlLogFilePrintArgs("LuaGlue_ActiveActor Function Error!!! - not exist serial id %u", uiSerialId)
        return NTL_LUA_GLUE_RESULT_NO

    pActor = CNtlSobActor(pSobObj)
    GetLuaGlueStack().SetActor(pActor)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
#  des : active presentation entity를 설정하는 lua glue 함수.
#  ------------------------------------------------------------------------
#  paramater :
#  \param1 : presentation entity serial id
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_ActiveObject(L) -> "int":
    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
#  des : edit할 객체가 simulation actor로 설정한다
#  ------------------------------------------------------------------------
#  paramater : 없슴
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_ActiveActorEdit(L) -> "int":
    GetLuaGlueStack().SetEditType(LUA_STACK_EDIT_ACTOR)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
#  des : edit할 객체가 presentation entity로 설정한다.
#  ------------------------------------------------------------------------
#  paramater : 없슴
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_ActiveObjectEdit(L) -> "int":
    GetLuaGlueStack().SetEditType(LUA_STACK_EDIT_OBJECT)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : edit할 active객체의 좌표를 설정한다.
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_PreTransformResearch(pString) -> "bool":
    if GetLuaGlueStack().GetActor() == None:
        NtlLogFilePrintArgs("%s - edit actor not setting!!! used LuaGlue_ActiveActor function", pString)
        return False

    if GetLuaGlueStack().GetEditType() == LUA_STACK_EDIT_OBJECT:
        if GetLuaGlueStack().GetPLEntity() == None:
            NtlLogFilePrintArgs("%s - edit presentation object not setting!!! used LuaGlue_ActiveObject function", pString)
            return False

    return True

#//////////////////////////////////////////////////////////////////////////
# des : edit할 active객체의 transform 시작을 설정한다.
#  ------------------------------------------------------------------------
#  paramater : 없슴
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_BeginTransform(L) -> "int":
    GetLuaGlueStack().BeginTransform()

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : edit할 active객체의 transform을 끝났음을 알리고, 실제 transform을
#       적용한다.
#  ------------------------------------------------------------------------
#  paramater : 없슴
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_EndTransform(L) -> "int":
    GetLuaGlueStack().EndTransform()

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : edit할 active객체의 좌표를 설정한다.
#  ------------------------------------------------------------------------
#  paramater1 : offfset x(number)
#  paramater2 : offfset y(number)
#  paramater3 : offfset z(number)
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_SetPosition(L) -> "int":
    if not LuaGlue_PreTransformResearch("LuaGlue_SetPosition"):
        return NTL_LUA_GLUE_RESULT_NO

    pActor = GetLuaGlueStack().GetActor()

    vPos = pActor.GetPosition()

    fOffsetX = g_pLuaState.GetNumberArgument(1)
    fOffsetY = g_pLuaState.GetNumberArgument(2)
    fOffsetZ = g_pLuaState.GetNumberArgument(3)

    GetLuaGlueStack().SetPosition(vPos.x+fOffsetX, vPos.y+fOffsetY, vPos.z+fOffsetZ)

    return NTL_LUA_GLUE_RESULT_NO


#//////////////////////////////////////////////////////////////////////////
# des : edit할 active객체의 좌표를 설정한다.
#  ------------------------------------------------------------------------
#  paramater1 : bone name(string)
#  paramater2 : offset x(number)
#  paramater3 : offset y(number)
#  paramater4 : offset z(number)
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_SetBonePosition(L) -> "int":
    if not LuaGlue_PreTransformResearch("LuaGlue_SetBonePosition"):
        return NTL_LUA_GLUE_RESULT_NO

    pBoneKey = g_pLuaState.GetStringArgument(1)
    fOffsetX = g_pLuaState.GetNumberArgument(2)
    fOffsetY = g_pLuaState.GetNumberArgument(3)
    fOffsetZ = g_pLuaState.GetNumberArgument(4)

    bBoneExist = True
    pActor = GetLuaGlueStack().GetActor()
    pSobProxy = pActor.GetSobProxy()
    if pSobProxy == None:
        NtlLogFilePrintArgs("LuaGlue_SetBonePosition - refer actor proxy instance null !!!")
        return NTL_LUA_GLUE_RESULT_NO

    pPLEntity = pSobProxy.GetPLMainEntity()
    if pPLEntity == None or not (pPLEntity.GetFlags() & NTL_PLEFLAG_ATTACH) or pBoneKey:
        NtlLogFilePrintArgs("LuaGlue_SetBonePosition - bone name(%s) is not exist", pBoneKey)
        bBoneExist = False

    vPos = pActor.GetPosition()

    if bBoneExist:
        pPLAttach = CNtlPLAttach(pPLEntity)
        pMat = pPLAttach.GetBoneMatrix(pBoneKey)
        if pMat == None:
            NtlLogFilePrintArgs("LuaGlue_SetBonePosition - bone name(%s) is not exist", pBoneKey)
        else:
            vPos = *RwMatrixGetPos(pMat)
    else:
        GetLuaGlueStack().SetPosition(vPos.x+fOffsetX, vPos.y+fOffsetY, vPos.z+fOffsetZ)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : edit할 active객체의 설정된 좌표에 offset만큼 더한다.
#  ------------------------------------------------------------------------
#  paramater1 : offset x(number)
#  paramater2 : offset y(number)
#  paramater3 : offset z(number)
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddPosition(L) -> "int":
    if not LuaGlue_PreTransformResearch("LuaGlue_AddPosition"):
        return NTL_LUA_GLUE_RESULT_NO

    fOffsetX = g_pLuaState.GetNumberArgument(1)
    fOffsetY = g_pLuaState.GetNumberArgument(2)
    fOffsetZ = g_pLuaState.GetNumberArgument(3)

    GetLuaGlueStack().AddPosition(fOffsetX, fOffsetY, fOffsetZ)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# lua : transform direction에 관련된 함수.
#//////////////////////////////////////////////////////////////////////////

#//////////////////////////////////////////////////////////////////////////
# des : edit할 active객체의 설정된 방향을 설정한다.(reference actor 방향 참조)
#  ------------------------------------------------------------------------
#  paramater1 : 없슴.
#//////////////////////////////////////////////////////////////////////////
def LuaGlue_SetDirection(L) -> "int":
    if not LuaGlue_PreTransformResearch("LuaGlue_SetDirection"):
        return NTL_LUA_GLUE_RESULT_NO

    pActor = GetLuaGlueStack().GetActor()
    vDir = pActor.GetDirection()

    GetLuaGlueStack().SetDirection(vDir.x, vDir.y, vDir.z)

    return NTL_LUA_GLUE_RESULT_NO


#//////////////////////////////////////////////////////////////////////////
# lua : transform scale에 관련된 함수.
#//////////////////////////////////////////////////////////////////////////



#//////////////////////////////////////////////////////////////////////////
# des : edit할 active객체의 scale을 설정한다.
#  ------------------------------------------------------------------------
#  paramater1 : scale x(number)
#  paramater2 : scale y(number)
#  paramater3 : scale z(number)
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_SetScale(L) -> "int":
    if not LuaGlue_PreTransformResearch("LuaGlue_SetScale"):
        return NTL_LUA_GLUE_RESULT_NO

    fScaleX = g_pLuaState.GetNumberArgument(1)
    fScaleY = g_pLuaState.GetNumberArgument(2)
    fScaleZ = g_pLuaState.GetNumberArgument(3)

    GetLuaGlueStack().SetScale(fScaleX, fScaleY, fScaleZ)

    return NTL_LUA_GLUE_RESULT_NO


#//////////////////////////////////////////////////////////////////////////
# lua : attach에 관련된 함수.
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AttachWorld(L) -> "int":
    if not LuaGlue_PreTransformResearch("LuaGlue_SetScale"):
        return NTL_LUA_GLUE_RESULT_NO

    pPLEntity = GetLuaGlueStack().GetPLEntity()
    if pPLEntity == None:
        NtlLogFilePrintArgs("%s - edit presentation object not setting!!! used LuaGlue_ActiveObject function", "LuaGlue_AttachWorld")
        return NTL_LUA_GLUE_RESULT_NO

    fOffsetX = g_pLuaState.GetNumberArgument(1)
    fOffsetY = g_pLuaState.GetNumberArgument(2)
    fOffsetZ = g_pLuaState.GetNumberArgument(3)

    pSobActor = GetLuaGlueStack().GetActor()
    pSobProxy = pSobActor.GetSobProxy()
    if pSobProxy == None:
        NtlLogFilePrintArgs("LuaGlue_AttachWorld actor proxy instance null !!!")
        return NTL_LUA_GLUE_RESULT_NO

    pPLTargetEntity = pSobProxy.GetPLMainEntity()

    vOffset: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vOffset, fOffsetX, fOffsetY, fOffsetZ)

    Helper_AttachWorldPos(pPLTargetEntity, pPLEntity, vOffset)

    return NTL_LUA_GLUE_RESULT_NO

def LuaGlue_AttachBone(L) -> "int":
    if not LuaGlue_PreTransformResearch("LuaGlue_SetScale"):
        return NTL_LUA_GLUE_RESULT_NO

    pPLEntity = GetLuaGlueStack().GetPLEntity()
    if pPLEntity == None:
        NtlLogFilePrintArgs("%s - edit presentation object not setting!!! used LuaGlue_ActiveObject function", "LuaGlue_AttachWorld")
        return NTL_LUA_GLUE_RESULT_NO

    pBoneKey = g_pLuaState.GetStringArgument(1)

    pSobActor = GetLuaGlueStack().GetActor()
    pSobProxy = pSobActor.GetSobProxy()
    if pSobProxy == None:
        NtlLogFilePrintArgs("LuaGlue_AttachBone actor proxy instance null !!!")
        return NTL_LUA_GLUE_RESULT_NO

    pPLTargetEntity = pSobProxy.GetPLMainEntity()

    Helper_AttachBone(pPLTargetEntity, pPLEntity, pBoneKey)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# lua : actor 정보와 관련된 함수.
#//////////////////////////////////////////////////////////////////////////

#//////////////////////////////////////////////////////////////////////////
# des : serial에 해당하는 actor의 position을 구한다.
#  ------------------------------------------------------------------------
#  paramater1 : actor serial id
#  paramater2 : actor height offset rate
#//////////////////////////////////////////////////////////////////////////
def LuaGlue_GetActorPosition(L) -> "int":
    vPos: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, 0.0)

    uiSerialId = g_pLuaState.GetNumberArgument(1)
    fHeightRate = g_pLuaState.GetNumberArgument(2)

    pSobObj = GetNtlSobManager().GetSobObject(uiSerialId)
    if pSobObj == None:
        NtlLogFilePrintArgs("%s - actor is not exist!!!", "LuaGlue_GetActorPosition")

        g_pLuaState.PushNumber(vPos.x)
        g_pLuaState.PushNumber(vPos.y)
        g_pLuaState.PushNumber(vPos.z)

        return 3

    pSobProxy = pSobObj.GetSobProxy()
    fHeight = pSobProxy.GetPLEntityHeight()
    vPos = pSobObj.GetPosition()
    vPos.y += fHeight*fHeightRate

    g_pLuaState.PushNumber(vPos.x)
    g_pLuaState.PushNumber(vPos.y)
    g_pLuaState.PushNumber(vPos.z)

    return 3


#//////////////////////////////////////////////////////////////////////////
# des : serial에 해당하는 actor의 front 방향의 position을 구한다.
#  ------------------------------------------------------------------------
#  paramater1 : actor serial id
#  paramater2 : actor height offset rate
#  paramater3 : front distance
#//////////////////////////////////////////////////////////////////////////
def LuaGlue_GetActorFrontPosition(L) -> "int":
    RwV3d vPos, vFront
    CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, 0.0)

    uiSerialId = g_pLuaState.GetNumberArgument(1)
    fHeightRate = g_pLuaState.GetNumberArgument(2)
    fDistance = g_pLuaState.GetNumberArgument(3)

    pSobObj = GetNtlSobManager().GetSobObject(uiSerialId)
    if pSobObj == None:
        NtlLogFilePrintArgs("%s - actor is not exist!!!", "LuaGlue_GetActorFrontPosition")

        g_pLuaState.PushNumber(vPos.x)
        g_pLuaState.PushNumber(vPos.y)
        g_pLuaState.PushNumber(vPos.z)

        return 3

    pSobProxy = pSobObj.GetSobProxy()
    fHeight = pSobProxy.GetPLEntityHeight()

    vPos = pSobObj.GetPosition()
    vFront = pSobObj.GetDirection()
    CNtlMath.MathRwV3dAdd(vPos, vFront.x*fDistance, vFront.y*fDistance, vFront.z*fDistance)
    vPos.y += fHeight*fHeightRate

    g_pLuaState.PushNumber(vPos.x)
    g_pLuaState.PushNumber(vPos.y)
    g_pLuaState.PushNumber(vPos.z)

    return 3


#//////////////////////////////////////////////////////////////////////////
# des : serial에 해당하는 actor의 front 방향의 position을 구한다.
#  ------------------------------------------------------------------------
#  paramater1 : actor serial id
#  paramater2 : actor height offset rate
#  paramater3 : back distance
#//////////////////////////////////////////////////////////////////////////
def LuaGlue_GetActorBackPosition(L) -> "int":
    RwV3d vPos, vFront
    CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, 0.0)

    uiSerialId = g_pLuaState.GetNumberArgument(1)
    fHeightRate = g_pLuaState.GetNumberArgument(2)
    fDistance = g_pLuaState.GetNumberArgument(3)

    pSobObj = GetNtlSobManager().GetSobObject(uiSerialId)
    if pSobObj == None:
        NtlLogFilePrintArgs("%s - actor is not exist!!!", "LuaGlue_GetActorBackPosition")

        g_pLuaState.PushNumber(vPos.x)
        g_pLuaState.PushNumber(vPos.y)
        g_pLuaState.PushNumber(vPos.z)

        return 3

    pSobProxy = pSobObj.GetSobProxy()
    fHeight = pSobProxy.GetPLEntityHeight()

    vPos = pSobObj.GetPosition()
    vFront = pSobObj.GetDirection()
    CNtlMath.MathRwV3dAdd(vPos, -vFront.x*fDistance, -vFront.y*fDistance, -vFront.z*fDistance)
    vPos.y += fHeight*fHeightRate

    g_pLuaState.PushNumber(vPos.x)
    g_pLuaState.PushNumber(vPos.y)
    g_pLuaState.PushNumber(vPos.z)

    return 3

#//////////////////////////////////////////////////////////////////////////
# des : serial에 해당하는 actor의 left 방향의 position을 구한다.
#  ------------------------------------------------------------------------
#  paramater1 : actor serial id
#  paramater2 : actor height offset rate
#  paramater3 : left distance
#//////////////////////////////////////////////////////////////////////////
def LuaGlue_GetActorLeftPosition(L) -> "int":
    RwV3d vPos, vFront
    CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, 0.0)

    uiSerialId = g_pLuaState.GetNumberArgument(1)
    fHeightRate = g_pLuaState.GetNumberArgument(2)
    fDistance = g_pLuaState.GetNumberArgument(3)

    pSobObj = GetNtlSobManager().GetSobObject(uiSerialId)
    if pSobObj == None:
        NtlLogFilePrintArgs("%s - actor is not exist!!!", "LuaGlue_GetActorLeftPosition")

        g_pLuaState.PushNumber(vPos.x)
        g_pLuaState.PushNumber(vPos.y)
        g_pLuaState.PushNumber(vPos.z)

        return 3

    pSobProxy = pSobObj.GetSobProxy()
    fHeight = pSobProxy.GetPLEntityHeight()

    vPos = pSobObj.GetPosition()
    vFront = pSobObj.GetDirection()

    mat: "RwMatrix" = None
    CNtlMath.MathRwMatrixAssign(mat, CNtlPLGlobal.m_vZeroV3, vFront)
    CNtlMath.MathRwV3dAdd(vPos, -mat.right.x*fDistance, -mat.right.y*fDistance, -mat.right.z*fDistance)
    vPos.y += fHeight*fHeightRate

    g_pLuaState.PushNumber(vPos.x)
    g_pLuaState.PushNumber(vPos.y)
    g_pLuaState.PushNumber(vPos.z)

    return 3


#//////////////////////////////////////////////////////////////////////////
# des : serial에 해당하는 actor의 right 방향의 position을 구한다.
#  ------------------------------------------------------------------------
#  paramater1 : actor serial id
#  paramater2 : actor height offset rate
#  paramater3 : left distance
#//////////////////////////////////////////////////////////////////////////
def LuaGlue_GetActorRightPosition(L) -> "int":
    RwV3d vPos, vFront
    CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, 0.0)

    uiSerialId = g_pLuaState.GetNumberArgument(1)
    fHeightRate = g_pLuaState.GetNumberArgument(2)
    fDistance = g_pLuaState.GetNumberArgument(3)

    pSobObj = GetNtlSobManager().GetSobObject(uiSerialId)
    if pSobObj == None:
        NtlLogFilePrintArgs("%s - actor is not exist!!!", "LuaGlue_GetActorLeftPosition")

        g_pLuaState.PushNumber(vPos.x)
        g_pLuaState.PushNumber(vPos.y)
        g_pLuaState.PushNumber(vPos.z)

        return 3

    pSobProxy = pSobObj.GetSobProxy()
    fHeight = pSobProxy.GetPLEntityHeight()

    vPos = pSobObj.GetPosition()
    vFront = pSobObj.GetDirection()

    mat: "RwMatrix" = None
    CNtlMath.MathRwMatrixAssign(mat, CNtlPLGlobal.m_vZeroV3, vFront)
    CNtlMath.MathRwV3dAdd(vPos, mat.right.x*fDistance, mat.right.y*fDistance, mat.right.z*fDistance)
    vPos.y += fHeight*fHeightRate

    g_pLuaState.PushNumber(vPos.x)
    g_pLuaState.PushNumber(vPos.y)
    g_pLuaState.PushNumber(vPos.z)

    return 3

#//////////////////////////////////////////////////////////////////////////
# lua : Logic : camera에 관련된 함수.
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_CameraShake(L) -> "int":
    #	CNtlSLEventGenerator::CameraShake();

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : camera shake factor 값을 변경한다.
#  ------------------------------------------------------------------------
#  paramater1 : shake weight value
#  paramater1 : shake height value
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_SetCameraShakeFactor(L) -> "int":
    fWeightValue = g_pLuaState.GetNumberArgument(1)
    fHeightValue = g_pLuaState.GetNumberArgument(2)

    CNtlCameraShakeController.SetShakeFactor(fWeightValue, fHeightValue)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : camera shake factor 값을 Reset 한다.
#  ------------------------------------------------------------------------
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_ResetCameraShakeFactor(L) -> "int":
    CNtlCameraShakeController.ResetShakeFactor()

    return NTL_LUA_GLUE_RESULT_NO


#//////////////////////////////////////////////////////////////////////////
# des : camera fov를 설정한다.
#  ------------------------------------------------------------------------
#  paramater1 : fov value
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_SetCameraFov(L) -> "int":
    fFov = g_pLuaState.GetNumberArgument(1)

    GetNtlGameCameraManager().SetFov(fFov)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : camera direction node previous node에 attach 시키는 flag를 enable 한다.
#  ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_CameraDirectChildBegin(L) -> "int":
    GetNtlGameCameraManager().SetDTNodeAttach(True)

    return NTL_LUA_GLUE_RESULT_NO


#//////////////////////////////////////////////////////////////////////////
# des : camera direction node previous node에 attach 시키는 flag를 disable 한다.
#  ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_CameraDirectChildEnd(L) -> "int":
    GetNtlGameCameraManager().SetDTNodeAttach(False)

    return NTL_LUA_GLUE_RESULT_NO


#//////////////////////////////////////////////////////////////////////////
# des : camera direct node clear
#  ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_CameraDirectClear(L) -> "int":

    return NTL_LUA_GLUE_RESULT_NO


#//////////////////////////////////////////////////////////////////////////
# des : soft direct node를 추가한다.
#       지정된 actor의 위치를 구한 다음, actor의 위에 회전한 다음 거리를 계산한여,
#		 최종 camera 위치를 구한다.
#  ------------------------------------------------------------------------
#  paramater1 : actor serial id
#  paramater2 : actor height offset
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_SetSoftCameraActorLookAt(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    fHeightOffset = g_pLuaState.GetNumberArgument(2)

    pActor = CNtlSobActor( GetNtlSobManager().GetSobObject(hSerialId) )
    if pActor:
        vLookAt = pActor.GetPosition()
        fHeight = pActor.GetSobProxy().GetPLEntityHeight()

        vLookAt.y += fHeight*fHeightOffset

        GetLuaGlueStack().SetCameraLookAt(vLookAt)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : soft direct node를 추가한다.
#       지정된 actor의 위치를 구한 다음, actor의 위에 회전한 다음 거리를 계산한여,
#		 최종 camera 위치를 구한다.
#  ------------------------------------------------------------------------
#  paramater1 : actor serial id
#  paramater2 : actor height offset
#  paramater3 : actor 가 바라보는 방향에서 x 축으로 회전시킨다.
#  paramater4 : actor 가 바라보는 방향에서 y 축으로 회전시킨다.
#  paramater5 : actor 에서의 떨어진 distance
#
#//////////////////////////////////////////////////////////////////////////


def LuaGlue_AddSoftCameraActorDistNode(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    fHeightOffset = g_pLuaState.GetNumberArgument(2)
    fAngleX = g_pLuaState.GetNumberArgument(3)
    fAngleY = g_pLuaState.GetNumberArgument(4)
    fDistance = g_pLuaState.GetNumberArgument(5)
    fLifeTime = g_pLuaState.GetNumberArgument(6)

    vLookAt = GetLuaGlueStack().GetCameraLookAt()

    GetNtlGameCameraManager().AddDTSoftActorDistNode(hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, vLookAt)

    return 0


#//////////////////////////////////////////////////////////////////////////
# des : soft direct node를 추가한다.
#       지정된 actor의 위치를 구한 다음, actor의 위에 회전한 다음 거리를 계산한여,
#		 최종 camera 위치를 구한다.
#  ------------------------------------------------------------------------
#  paramater1 : actor serial id
#  paramater2 : actor height offset
#  paramater3 : actor 가 바라보는 방향에서 x 축으로 회전시킨다.
#  paramater4 : actor 가 바라보는 방향에서 y 축으로 회전시킨다.
#  paramater5 : actor 에서의 떨어진 distance
#
#//////////////////////////////////////////////////////////////////////////


def LuaGlue_AddSoftCameraActorDynamicLookAtDistNode(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    fHeightOffset = g_pLuaState.GetNumberArgument(2)
    fAngleX = g_pLuaState.GetNumberArgument(3)
    fAngleY = g_pLuaState.GetNumberArgument(4)
    fDistance = g_pLuaState.GetNumberArgument(5)
    fLifeTime = g_pLuaState.GetNumberArgument(6)

    GetNtlGameCameraManager().AddDTSoftActorDynamicLookAtDistNode(hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : soft direct node를 추가한다.
#       카메라 x 축 회전
#  ------------------------------------------------------------------------
#  paramater1 : last angle
#  paramater2 : life time
#
#//////////////////////////////////////////////////////////////////////////


def LuaGlue_AddSoftCameraCurrentRotateX(L) -> "int":
    fLastAngle = g_pLuaState.GetNumberArgument(1)
    fInterTime = g_pLuaState.GetNumberArgument(2)
    fLifeTime = g_pLuaState.GetNumberArgument(3)

    GetNtlGameCameraManager().AddDTSoftCurrentRotateX(fLastAngle, fInterTime, fLifeTime)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : soft direct node를 추가한다.
#       카메라 y 축 회전
#  ------------------------------------------------------------------------
#  paramater1 : last angle
#  paramater2 : life time
#
#//////////////////////////////////////////////////////////////////////////


def LuaGlue_AddSoftCameraCurrentRotateY(L) -> "int":
    fLastAngle = g_pLuaState.GetNumberArgument(1)
    fInterTime = g_pLuaState.GetNumberArgument(2)
    fLifeTime = g_pLuaState.GetNumberArgument(3)

    GetNtlGameCameraManager().AddDTSoftCurrentRotateY(fLastAngle, fInterTime, fLifeTime)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : soft direct node를 추가한다.
#       카메라 z 축 회전
#  ------------------------------------------------------------------------
#  paramater1 : last angle
#  paramater2 : life time
#
#//////////////////////////////////////////////////////////////////////////


def LuaGlue_AddSoftCameraCurrentRotateZ(L) -> "int":
    fLastAngle = g_pLuaState.GetNumberArgument(1)
    fInterTime = g_pLuaState.GetNumberArgument(2)
    fLifeTime = g_pLuaState.GetNumberArgument(3)

    GetNtlGameCameraManager().AddDTSoftCurrentRotateZ(fLastAngle, fInterTime, fLifeTime)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : soft direct node를 추가한다.
#       fov 변화.
#  ------------------------------------------------------------------------
#  paramater1 : last fov
#  paramater2 : 보간 time
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddSoftCameraCurrentFov(L) -> "int":
    fLastFov = g_pLuaState.GetNumberArgument(1)
    fInterTime = g_pLuaState.GetNumberArgument(2)

    GetNtlGameCameraManager().AddDTSoftCurrentFov(fLastFov, fInterTime)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : soft direct pause node를 추가한다.
#  ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCameraPauseNode(L) -> "int":
    fLifeTime = g_pLuaState.GetNumberArgument(1)

    GetNtlGameCameraManager().AddDTSoftPauseNode(fLifeTime, False)

    return 0


#//////////////////////////////////////////////////////////////////////////
# des : camera 현재 위치에서 camera actor를 바라보면서 spline data를 적용한다.
#		 spline data의 방향은 사용하지 않는다.
#  ------------------------------------------------------------------------
#  paramater1 : actor serial id
#  paramater2 : actor height offset
#  paramater3 : spline property key
#  paramater4 : life time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddSplineCurrentDynamicLookAtNode(L) -> "int":
    hLookAtSerialId = g_pLuaState.GetNumberArgument(1)
    fHeightOffset = g_pLuaState.GetNumberArgument(2)
    pKey = g_pLuaState.GetStringArgument(3)
    fLifeTime = g_pLuaState.GetNumberArgument(4)

    GetNtlGameCameraManager().AddDTSplineCurrentDynamicLookAtNode(hLookAtSerialId, fHeightOffset, pKey, fLifeTime)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : Skill position actor의 현재 위치에서 look at actor를 바라보면서 spline data를 적용한다.
#		 spline data의 방향은 사용하지 않는다.
#  ------------------------------------------------------------------------
#  paramater1 : position actor serial id
#  paramater1 : look at actor serial id
#  paramater1 : actor height offset
#  paramater2 : spline property key
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddSkillSplineDynamicLookAtNode(L) -> "int":
    hPosSerialId = g_pLuaState.GetNumberArgument(1)
    hLookAtSerialId = g_pLuaState.GetNumberArgument(2)
    fHeightOffset = g_pLuaState.GetNumberArgument(3)
    pKey = g_pLuaState.GetStringArgument(4)

    GetNtlGameCameraManager().AddDTSplineActorPositionDynamicLookAtNode(hPosSerialId, hLookAtSerialId, fHeightOffset, pKey, 0.0)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : Skill position actor의 현재 위치에서 pos actor 와 look at actor의 center 위치를
#       바라보면서 spline data를 적용한다.
#		 spline data의 방향은 사용하지 않는다.
#  ------------------------------------------------------------------------
#  paramater1 : position actor serial id
#  paramater1 : look at actor serial id
#  paramater1 : actor height offset
#  paramater2 : spline property key
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddSkillSplineDynamicLookAtCenterNode(L) -> "int":
    hPosSerialId = g_pLuaState.GetNumberArgument(1)
    hLookAtSerialId = g_pLuaState.GetNumberArgument(2)
    fHeightOffset = g_pLuaState.GetNumberArgument(3)
    pKey = g_pLuaState.GetStringArgument(4)

    GetNtlGameCameraManager().AddDTSplineActorPositionDyncmicLookAtCenterNode(hPosSerialId, hLookAtSerialId, fHeightOffset, pKey, 0.0)

    return 0

#  ------------------------------------------------------------------------
#  paramater1 : position actor serial id
#  paramater1 : look at actor serial id
#  paramater1 : actor height offset
#  paramater2 : spline property key
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddSkillSplineStaticPosDynamicLookAtNode(L) -> "int":
    hPosSerialId = g_pLuaState.GetNumberArgument(1)
    hLookAtSerialId = g_pLuaState.GetNumberArgument(2)
    fHeightOffset = g_pLuaState.GetNumberArgument(3)
    pKey = g_pLuaState.GetStringArgument(4)

    pSobObj = GetNtlSobManager().GetSobObject(hPosSerialId)
    if pSobObj == None:
        NtlLogFilePrint("LuaGlue_AddSkillSplineStaticPosDynamicLookAtNode is handle invalid !!!")
        return NTL_LUA_GLUE_RESULT_NO

    vStartPos = pSobObj.GetPosition()
    vDir = pSobObj.GetDirection()

    fAngleY = CNtlMath.LineToAngleY(vDir)

    GetNtlGameCameraManager().AddDTSplinePositionDynamicLookAtNode(vStartPos, fAngleY, hLookAtSerialId, fHeightOffset, pKey, 0.0)

    return 0


#//////////////////////////////////////////////////////////////////////////
# des : camera의 look at은 spline data에 의해 결정되고, 전혀 transform 시키지 않는다.
#
#  ------------------------------------------------------------------------
#  paramater1 : start position x
#  paramater2 : start position y
#  paramater3 : start position z
#  paramater4 : direct property key name
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddSplineCameraSelfNode(L) -> "int":
    RwV3d vStartPos, vEndPos, vLookAtPos

    CNtlMath.MathRwV3dAssign(vEndPos, 0.0, 0.0, 0.0)
    CNtlMath.MathRwV3dAssign(vLookAtPos, 0.0, 0.0, 0.0)

    vStartPos.x = g_pLuaState.GetNumberArgument(1)
    vStartPos.y = g_pLuaState.GetNumberArgument(2)
    vStartPos.z = g_pLuaState.GetNumberArgument(3)
    pKey = g_pLuaState.GetStringArgument(4)

    GetNtlGameCameraManager().AddDTSplineSelfNode(vStartPos, 0.0, 0.0, 0.0, pKey)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : camera의 look at은 spline data에 의해 결정되고, skill 공격 actor의 현재 좌표만 참조한다.
#
#  ------------------------------------------------------------------------
#  paramater1 : spline name
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddSkillAttackerSplineCameraSelfNode(L) -> "int":
    pKey = g_pLuaState.GetStringArgument(1)

    hSerialId = GetLuaGlueStack().GetHTBAttackSerialId()

    pSobObj = GetNtlSobManager().GetSobObject(hSerialId)
    if pSobObj == None:
        NtlLogFilePrint("LuaGlue_AddSkillAttackerSplineCameraSelfNode is handle invalid !!!")
        return NTL_LUA_GLUE_RESULT_NO

    GetNtlGameCameraManager().AddDTSplineSelfNodeBeginActor(hSerialId, pKey)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : camera의 look at은 spline data에 의해 결정되고, skill target actor의 현재 좌표만 참조한다.
#
#  ------------------------------------------------------------------------
#  paramater1 : spline name
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddSkillTargetSplineCameraSelfNode(L) -> "int":
    pKey = g_pLuaState.GetStringArgument(1)

    hSerialId = GetLuaGlueStack().GetHTBTargetSerialId()

    pSobObj = GetNtlSobManager().GetSobObject(hSerialId)
    if pSobObj == None:
        NtlLogFilePrint("LuaGlue_AddSkillTargetSplineCameraSelfNode is handle invalid !!!")
        return NTL_LUA_GLUE_RESULT_NO


    GetNtlGameCameraManager().AddDTSplineSelfNodeBeginActor(hSerialId, pKey)

    return NTL_LUA_GLUE_RESULT_NO


#//////////////////////////////////////////////////////////////////////////
# des : camera의 look at은 spline data에 의해 결정되고,
#       node가 실행되는 시점에 actor의 좌표 및 방향을 참조한다.
#
#  ------------------------------------------------------------------------
#  paramater1 : actor serial id
#  paramater2 : spline name
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddSkillSplineActorRefSelfNode(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    pKey = g_pLuaState.GetStringArgument(2)

    GetNtlGameCameraManager().AddDTSplineSelfNodeActor(hSerialId, pKey)

    return NTL_LUA_GLUE_RESULT_NO


#//////////////////////////////////////////////////////////////////////////
# lua : Logic => actor
#//////////////////////////////////////////////////////////////////////////

#//////////////////////////////////////////////////////////////////////////
# des : serial에 해당하는 owner serial id를 구한다.
#  ------------------------------------------------------------------------
#  paramater1 : serial id(number)
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_GetOwnerSerialId(L) -> "int":
    uiSerialId = g_pLuaState.GetNumberArgument(1)
    pSobObj = GetNtlSobManager().GetSobObject(uiSerialId)
    if not pSobObj:
        NtlLogFilePrintArgs("LuaGlue_GetOwnerSerialId - serial id is invalid(%d)", uiSerialId)
        g_pLuaState.PushNumber(INVALID_SERIAL_ID)
        return NTL_LUA_GLUE_RESULT_YES

    g_pLuaState.PushNumber(pSobObj.GetOwnerID())

    return NTL_LUA_GLUE_RESULT_YES

#//////////////////////////////////////////////////////////////////////////
# des : serial에 해당하는 target serial id를 구한다.
#  ------------------------------------------------------------------------
#  paramater1 : serial id(number)
#//////////////////////////////////////////////////////////////////////////
def LuaGlue_GetActorType(L) -> "int":
    uiSerialId = g_pLuaState.GetNumberArgument(1)
    pSobObj = GetNtlSobManager().GetSobObject(uiSerialId)
    if not pSobObj:
        NtlLogFilePrintArgs("LuaGlue_GetActorType - serial id is invalid(%d)", uiSerialId)
        g_pLuaState.PushNumber(INVALID_SERIAL_ID)
        return NTL_LUA_GLUE_RESULT_YES

    g_pLuaState.PushNumber(pSobObj.GetClassID())

    return NTL_LUA_GLUE_RESULT_YES

#//////////////////////////////////////////////////////////////////////////
# des : serial에 해당하는 actor가 avatar인가?
#  ------------------------------------------------------------------------
#  paramater1 : serial id(number)
#//////////////////////////////////////////////////////////////////////////
def LuaGlue_IsAvatarActor(L) -> "int":
    uiSerialId = g_pLuaState.GetNumberArgument(1)
    pSobObj = GetNtlSobManager().GetSobObject(uiSerialId)
    if pSobObj == None:
        NtlLogFilePrintArgs("LuaGlue_IsAvatarActor - serial id is invalid(%d)", uiSerialId)
        g_pLuaState.PushNumber(0)
        return NTL_LUA_GLUE_RESULT_YES

    if pSobObj.GetClassID() == SLCLASS_AVATAR:
        g_pLuaState.PushNumber(1)
    else:
        g_pLuaState.PushNumber(0)

    return NTL_LUA_GLUE_RESULT_YES

#//////////////////////////////////////////////////////////////////////////
# lua : Logic => Skill camera control 속성에 관련된 함수.
#//////////////////////////////////////////////////////////////////////////

#//////////////////////////////////////////////////////////////////////////
# des : skill 공격자 serial id를 구한다.
# ------------------------------------------------------------------------
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_GetSkillAttackSerialId(L) -> "int":
    hAttackSerialId = GetLuaGlueStack().GetHTBAttackSerialId()
    g_pLuaState.PushNumber(hAttackSerialId)

    return 1

#//////////////////////////////////////////////////////////////////////////
# des : skill 공격자 target id를 구한다.
# ------------------------------------------------------------------------
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_GetSkillTargetSerialId(L) -> "int":
    hTargetSerialId = GetLuaGlueStack().GetHTBTargetSerialId()
    g_pLuaState.PushNumber(hTargetSerialId)

    return 1

#//////////////////////////////////////////////////////////////////////////
# lua : Logic => day and night
#//////////////////////////////////////////////////////////////////////////

#//////////////////////////////////////////////////////////////////////////
# des : day and night control node를 추가한다.
#       start value와 finish value를 같이 넣어준다.
# ------------------------------------------------------------------------
# paramater1 : 처음 delay time.
# paramater2 : duration time
# paramater3 : start control value
# paramater4 : finish control value
# paramater5 : blend factor
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddDNNode(L) -> "int":
    fBeginTime = g_pLuaState.GetNumberArgument(1)
    fDurationTime = g_pLuaState.GetNumberArgument(2)
    uiStartValue = g_pLuaState.GetNumberArgument(3)
    uiFinishValue = g_pLuaState.GetNumberArgument(4)
    fBlendFactor = g_pLuaState.GetNumberArgument(5)

    GetDnController().AddDNNode(fBeginTime, fDurationTime, uiStartValue, uiFinishValue, fBlendFactor)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : day and night control node를 추가한다.
#       start value는 현재의 값으로 하고 finish value만 넣어준다.
# ------------------------------------------------------------------------
# paramater1 : 처음 delay time.
# paramater2 : duration time
# paramater4 : finish control value
# paramater5 : blend factor
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddDNNodeCurrentStart(L) -> "int":
    fBeginTime = g_pLuaState.GetNumberArgument(1)
    fDurationTime = g_pLuaState.GetNumberArgument(2)
    uiFinishValue = g_pLuaState.GetNumberArgument(3)
    fBlendFactor = g_pLuaState.GetNumberArgument(4)

    GetDnController().AddDNNodeCurrentStart(fBeginTime, fDurationTime, uiFinishValue, fBlendFactor)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic node 추가하기(begin)
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_BeginCinematic(L) -> "int":
    fStandardPosX = g_pLuaState.GetNumberArgument(1)
    fStandardPosZ = g_pLuaState.GetNumberArgument(2)

    GetNtlDTCinematicManager().CommandBegin(fStandardPosX, fStandardPosZ)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic node 추가하기(end)
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_EndCinematic(L) -> "int":
    GetNtlDTCinematicManager().CommandEnd()

    return NTL_LUA_GLUE_RESULT_NO


#//////////////////////////////////////////////////////////////////////////
# des : cinematic begin layer 생성하기
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_BeignCinematicLayer(L) -> "int":
    GetNtlDTCinematicManager().CommandBeginLayer()

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic end layer 생성하기
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_EndCinematicLayer(L) -> "int":
    GetNtlDTCinematicManager().CommandEndLayer()

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic begin group 생성하기
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_BeignCinematicGroup(L) -> "int":
    GetNtlDTCinematicManager().CommnadBeginGroup()

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic begin group 생성하기
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_EndCinematicGroup(L) -> "int":
    GetNtlDTCinematicManager().CommnadEndGroup()

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic node 병렬로 추가하기(begin)
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_BeginCinematicSibling(L) -> "int":
    GetNtlDTCinematicManager().CommandSiblingBegin()

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic node 병렬로 추가하기(end)
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_EndCinematicSibling(L) -> "int":
    GetNtlDTCinematicManager().CommandSiblingEnd()

    return NTL_LUA_GLUE_RESULT_NO


#//////////////////////////////////////////////////////////////////////////
# des : cinematic camera node sync를 시키지 않는다.
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_BeginCinematicCameraAsync(L) -> "int":
    GetNtlDTCinematicManager().CommandCameraAsyncBegin()

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic camera node sync 시킨다.
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_EndCinematicCameraAsync(L) -> "int":
    GetNtlDTCinematicManager().CommandCameraAsyncEnd()

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic camera node lock 시킨다.
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_BeginCinematicCameraLock(L) -> "int":
    GetNtlDTCinematicManager().CommandCameraLockBegin()

    return NTL_LUA_GLUE_RESULT_NO


#//////////////////////////////////////////////////////////////////////////
# des : cinematic camera node unlock 시킨다.
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////
def LuaGlue_EndCinematicCameraLock(L) -> "int":
    GetNtlDTCinematicManager().CommandCameraLockEnd()

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic view show
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_CNViewShow(L) -> "int":
    fDelayTime = g_pLuaState.GetNumberArgument(1)

    GetNtlDTCinematicManager().CommandViewShowHide(True, fDelayTime)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic view hide
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_CNViewHide(L) -> "int":
    fDelayTime = g_pLuaState.GetNumberArgument(1)

    GetNtlDTCinematicManager().CommandViewShowHide(False, fDelayTime)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic balloon
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_CNBalloon(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    uiQuestTextTblId = g_pLuaState.GetNumberArgument(2)
    byBalloonType = g_pLuaState.GetNumberArgument(3)
    byEmotionType = g_pLuaState.GetNumberArgument(4)
    fLifeTime = g_pLuaState.GetNumberArgument(5)
    fDelayTime = g_pLuaState.GetNumberArgument(6)

    GetNtlDTCinematicManager().CommandBalloon(hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic balloon begin
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_CNBalloonBegin(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    uiQuestTextTblId = g_pLuaState.GetNumberArgument(2)
    byBalloonType = g_pLuaState.GetNumberArgument(3)
    byEmotionType = g_pLuaState.GetNumberArgument(4)
    fDelayTime = g_pLuaState.GetNumberArgument(5)

    GetNtlDTCinematicManager().CommandBalloonBegin(hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fDelayTime)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic balloon progress
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_CNBalloonProgress(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    uiQuestTextTblId = g_pLuaState.GetNumberArgument(2)
    byBalloonType = g_pLuaState.GetNumberArgument(3)
    byEmotionType = g_pLuaState.GetNumberArgument(4)
    fDelayTime = g_pLuaState.GetNumberArgument(5)

    GetNtlDTCinematicManager().CommandBalloonProgress(hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fDelayTime)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic balloon end
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_CNBalloonEnd(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    uiQuestTextTblId = g_pLuaState.GetNumberArgument(2)
    byBalloonType = g_pLuaState.GetNumberArgument(3)
    byEmotionType = g_pLuaState.GetNumberArgument(4)
    fLifeTime = g_pLuaState.GetNumberArgument(5)
    fDelayTime = g_pLuaState.GetNumberArgument(6)

    GetNtlDTCinematicManager().CommandBalloonEnd(hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic balloon single
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_CNBalloonSingle(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    uiQuestTextTblId = g_pLuaState.GetNumberArgument(2)
    byBalloonType = g_pLuaState.GetNumberArgument(3)
    byEmotionType = g_pLuaState.GetNumberArgument(4)
    fLifeTime = g_pLuaState.GetNumberArgument(5)
    fDelayTime = g_pLuaState.GetNumberArgument(6)

    GetNtlDTCinematicManager().CommandBalloonSingle(hSerialId, uiQuestTextTblId, byBalloonType, byEmotionType, fLifeTime, fDelayTime)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : cinematic balloon
# ------------------------------------------------------------------------
#
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_CNFlash(L) -> "int":
    pFileName = g_pLuaState.GetStringArgument(1)
    bLoop = g_pLuaState.GetNumberArgument(2)
    fLifeTime = g_pLuaState.GetNumberArgument(3)
    fDelayTime = g_pLuaState.GetNumberArgument(4)

    GetNtlDTCinematicManager().CommandFlash(pFileName, bLoop, fLifeTime, fDelayTime)

    return NTL_LUA_GLUE_RESULT_NO

#//////////////////////////////////////////////////////////////////////////
# des : monster을 생성하는 cinematic node를 추가한다.
#       리턴값으로 simulation object의 serial을 넘겨준다.
# ------------------------------------------------------------------------
# paramater1 : monster table id.
# paramater2 : create position x
# paramater3 : create position y
# paramater4 : create position z
# paramater5 : create angle y
# paramater6 : delay time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNMobCreate(L) -> "int":
    uiTblId: "RwUInt32" = None
    vLoc: "RwV3d" = None
    RwReal fAngleY, fDelayTime

    uiTblId = g_pLuaState.GetNumberArgument(1)
    vLoc.x = g_pLuaState.GetNumberArgument(2)
    vLoc.y = g_pLuaState.GetNumberArgument(3)
    vLoc.z = g_pLuaState.GetNumberArgument(4)
    fAngleY = g_pLuaState.GetNumberArgument(5)
    fDelayTime = g_pLuaState.GetNumberArgument(6)

    hSerialId = GetNtlDTCinematicManager().CommandMobCreate(uiTblId, vLoc, fAngleY, True, fDelayTime)

    g_pLuaState.PushNumber(hSerialId)

    return 1

#//////////////////////////////////////////////////////////////////////////
# des : npc을 생성하는 cinematic node를 추가한다.
#       리턴값으로 simulation object의 serial을 넘겨준다.
# ------------------------------------------------------------------------
# paramater1 : monster table id.
# paramater2 : create position x
# paramater3 : create position y
# paramater4 : create position z
# paramater5 : create angle y
# paramater6 : delay time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNNpcCreate(L) -> "int":
    uiTblId: "RwUInt32" = None
    vLoc: "RwV3d" = None
    RwReal fAngleY, fDelayTime

    uiTblId = g_pLuaState.GetNumberArgument(1)
    vLoc.x = g_pLuaState.GetNumberArgument(2)
    vLoc.y = g_pLuaState.GetNumberArgument(3)
    vLoc.z = g_pLuaState.GetNumberArgument(4)
    fAngleY = g_pLuaState.GetNumberArgument(5)
    fDelayTime = g_pLuaState.GetNumberArgument(6)

    hSerialId = GetNtlDTCinematicManager().CommandNpcCreate(uiTblId, vLoc, fAngleY, True, fDelayTime)

    g_pLuaState.PushNumber(hSerialId)

    return 1

#//////////////////////////////////////////////////////////////////////////
# des : simulation object를 삭제한다.
# ------------------------------------------------------------------------
# paramater1 : 삭제할 simulation object serial id.
# paramater2 : delay time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNSobDelete(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    fDelayTime = g_pLuaState.GetNumberArgument(2)

    GetNtlDTCinematicManager().CommandSobDelete(hSerialId, fDelayTime)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : simulation object를 이동시킨다.
# ------------------------------------------------------------------------
# paramater1 : simulation object serial id.
# paramater2 : 이동할 위치 x
# paramater3 : 이동할 위치 y
# paramater4 : 이동할 위치 z
# paramater5 : dealy time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNSobMove(L) -> "int":
    hSerialId: "SERIAL_HANDLE" = None
    vLoc: "RwV3d" = None
    fDelayTime: "RwReal" = None

    hSerialId = g_pLuaState.GetNumberArgument(1)
    vLoc.x = g_pLuaState.GetNumberArgument(2)
    vLoc.y = g_pLuaState.GetNumberArgument(3)
    vLoc.z = g_pLuaState.GetNumberArgument(4)
    fDelayTime = g_pLuaState.GetNumberArgument(5)

    GetNtlDTCinematicManager().CommandSobMove(hSerialId, vLoc, fDelayTime)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : simulation object를 spline line data에 따라 run 이동시킨다.
# ------------------------------------------------------------------------
# paramater1 : simulation object serial id.
# paramater2 : spline data start position - x
# paramater3 : spline data start position - y
# paramater4 : spline data start position - z
# paramater5 : spline data key
# paramater6 : dealy time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNSobSplineMove(L) -> "int":
    hSerialId: "SERIAL_HANDLE" = None
    vLoc: "RwV3d" = None
    fDelayTime: "RwReal" = None

    hSerialId = g_pLuaState.GetNumberArgument(1)
    vLoc.x = g_pLuaState.GetNumberArgument(2)
    vLoc.y = g_pLuaState.GetNumberArgument(3)
    vLoc.z = g_pLuaState.GetNumberArgument(4)
    pSplineName = g_pLuaState.GetStringArgument(5)
    fDelayTime = g_pLuaState.GetNumberArgument(6)

    GetNtlDTCinematicManager().CommandSobSplineMove(hSerialId, vLoc, pSplineName, fDelayTime)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : simulation object를 spline line data에 따라 walk 이동시킨다.
# ------------------------------------------------------------------------
# paramater1 : simulation object serial id.
# paramater2 : spline data start position - x
# paramater3 : spline data start position - y
# paramater4 : spline data start position - z
# paramater5 : spline data key
# paramater6 : dealy time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNSobSplineWalkMove(L) -> "int":
    hSerialId: "SERIAL_HANDLE" = None
    vLoc: "RwV3d" = None
    fDelayTime: "RwReal" = None

    hSerialId = g_pLuaState.GetNumberArgument(1)
    vLoc.x = g_pLuaState.GetNumberArgument(2)
    vLoc.y = g_pLuaState.GetNumberArgument(3)
    vLoc.z = g_pLuaState.GetNumberArgument(4)
    pSplineName = g_pLuaState.GetStringArgument(5)
    fDelayTime = g_pLuaState.GetNumberArgument(6)

    GetNtlDTCinematicManager().CommandSobSplineWalkMove(hSerialId, vLoc, pSplineName, fDelayTime)

    return 0


#//////////////////////////////////////////////////////////////////////////
# des : simulation object를 spline line data에 따라 이동시킨다. (world height를 check 하지 않는다.)
# ------------------------------------------------------------------------
# paramater1 : simulation object serial id.
# paramater2 : spline data start position - x
# paramater3 : spline data start position - y
# paramater4 : spline data start position - z
# paramater5 : spline data key
# paramater6 : dealy time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNSobSplineFlyMove(L) -> "int":
    hSerialId: "SERIAL_HANDLE" = None
    vLoc: "RwV3d" = None
    fDelayTime: "RwReal" = None

    hSerialId = g_pLuaState.GetNumberArgument(1)
    vLoc.x = g_pLuaState.GetNumberArgument(2)
    vLoc.y = g_pLuaState.GetNumberArgument(3)
    vLoc.z = g_pLuaState.GetNumberArgument(4)
    pSplineName = g_pLuaState.GetStringArgument(5)
    fDelayTime = g_pLuaState.GetNumberArgument(6)

    GetNtlDTCinematicManager().CommandSobSplineFlyMove(hSerialId, vLoc, pSplineName, fDelayTime)

    return 0


#//////////////////////////////////////////////////////////////////////////
# des : simulation object를 spline line data에 따라 이동시킨다.
# ------------------------------------------------------------------------
# paramater1 : simulation trigger object table id.
# paramater2 : main state
# paramater3 : sub state
# paramater4 : delay time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNSobTriggerObjectState(L) -> "int":
    uiTblId = g_pLuaState.GetNumberArgument(1)
    byMainState = g_pLuaState.GetNumberArgument(2)
    bySubState = g_pLuaState.GetNumberArgument(3)
    fDelayTime = g_pLuaState.GetNumberArgument(4)

    GetNtlDTCinematicManager().CommandSobTriggerObjectState(uiTblId, byMainState, bySubState, fDelayTime)

    return 0


#//////////////////////////////////////////////////////////////////////////
# des : simulation object를 direct play
# ------------------------------------------------------------------------
# paramater1 : simulation object serial id.
# paramater2 : table id
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNSobDirectPlay(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    uiTblId = g_pLuaState.GetNumberArgument(2)
    bTimeLoop = g_pLuaState.GetNumberArgument(3)
    fLoopTime = g_pLuaState.GetNumberArgument(4)
    fDelayTime = g_pLuaState.GetNumberArgument(5)

    GetNtlDTCinematicManager().CommandSobDirectPlay(hSerialId, uiTblId, bTimeLoop, fLoopTime, fDelayTime)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : simulation object를 anim play
# ------------------------------------------------------------------------
# paramater1 : simulation object serial id.
# paramater2 : animation id
# paramater3 : animation loop flag
# paramater4 : animation loop time
# paramater5 : dealy time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNSobAnimPlay(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    uiAnimd = g_pLuaState.GetNumberArgument(2)
    bTimeLoop = g_pLuaState.GetNumberArgument(3)
    fLoopTime = g_pLuaState.GetNumberArgument(4)
    fDelayTime = g_pLuaState.GetNumberArgument(5)

    GetNtlDTCinematicManager().CommandSobAnimPlay(hSerialId, uiAnimd, bTimeLoop, fLoopTime, fDelayTime)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : simulation object를 anim play
# ------------------------------------------------------------------------
# paramater1 : simulation object serial id.
# paramater2 : animation id
# paramater3 : animation loop flag
# paramater4 : animation loop time
# paramater5 : dealy time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNSobAnimPlayPositionSetting(L) -> "int":
    vLoc: "RwV3d" = None

    hSerialId = g_pLuaState.GetNumberArgument(1)
    uiAnimd = g_pLuaState.GetNumberArgument(2)
    bTimeLoop = g_pLuaState.GetNumberArgument(3)
    fLoopTime = g_pLuaState.GetNumberArgument(4)
    vLoc.x = g_pLuaState.GetNumberArgument(5)
    vLoc.y = g_pLuaState.GetNumberArgument(6)
    vLoc.z = g_pLuaState.GetNumberArgument(7)
    fDelayTime = g_pLuaState.GetNumberArgument(8)

    GetNtlDTCinematicManager().CommandSobAnimPlayPositionSetting(hSerialId, uiAnimd, bTimeLoop, fLoopTime, vLoc, fDelayTime)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : simulation object를 position setting
# ------------------------------------------------------------------------
# paramater1 : simulation object serial id.
# paramater2 : position x
# paramater3 : position y
# paramater4 : position z
# paramater5 : delay time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNSobPositionSetting(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    fPosX = g_pLuaState.GetNumberArgument(2)
    fPosY = g_pLuaState.GetNumberArgument(3)
    fPosZ = g_pLuaState.GetNumberArgument(4)
    fDelayTime = g_pLuaState.GetNumberArgument(5)

    vPos: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vPos, fPosX, fPosY, fPosZ)

    GetNtlDTCinematicManager().CommandSobPositionSetting(hSerialId, vPos, fDelayTime)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : simulation object를 direct setting
# ------------------------------------------------------------------------
# paramater1 : simulation object serial id.
# paramater2 : direct x
# paramater3 : direct y
# paramater4 : direct z
# paramater5 : delay time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNSobDirectSetting(L) -> "int":
    vDir: "RwV3d" = None
    hSerialId = g_pLuaState.GetNumberArgument(1)
    vDir.x = g_pLuaState.GetNumberArgument(2)
    vDir.y = g_pLuaState.GetNumberArgument(3)
    vDir.z = g_pLuaState.GetNumberArgument(4)
    fDelayTime = g_pLuaState.GetNumberArgument(5)

    RwV3dNormalize(vDir, vDir)

    GetNtlDTCinematicManager().CommandSobDirectSetting(hSerialId, vDir, fDelayTime)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : simulation object를 rotate y setting
# ------------------------------------------------------------------------
# paramater1 : simulation object serial id.
# paramater2 : rotate y angle
# paramater5 : delay time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNSobRotateY(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    fAngleY = g_pLuaState.GetNumberArgument(2)
    fDelayTime = g_pLuaState.GetNumberArgument(3)

    GetNtlDTCinematicManager().CommandSobRotateY(hSerialId, fAngleY, fDelayTime)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : time delay.
# ------------------------------------------------------------------------
# paramater1 : life time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNPause(L) -> "int":
    fLifeTime = g_pLuaState.GetNumberArgument(1)

    GetNtlDTCinematicManager().CommandPause(fLifeTime)

    return 0


#//////////////////////////////////////////////////////////////////////////
# des : visual effect actor bone attach.
# ------------------------------------------------------------------------
# paramater1 : effect key
# paramater2 : actor serial id
# paramater3 : bone name
# paramater4 : delay time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNEffectActorBone(L) -> "int":
    pKey = g_pLuaState.GetStringArgument(1)
    hSerialId = g_pLuaState.GetNumberArgument(2)
    pBoneName = g_pLuaState.GetStringArgument(3)
    fDelayTime = g_pLuaState.GetNumberArgument(4)

    hInstance = GetNtlDTCinematicManager().CommandVisualEffectCreate(pKey, hSerialId, pBoneName, fDelayTime)

    g_pLuaState.PushNumber(hInstance)

    return 1

#//////////////////////////////////////////////////////////////////////////
# des : visual effect actor offset attach.
# ------------------------------------------------------------------------
# paramater1 : effect key
# paramater2 : actor serial id
# paramater3 : actor offset y
# paramater4 : delay time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNEffectActorOffset(L) -> "int":
    vOffset: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vOffset, 0.0, 0.0, 0.0)

    pKey = g_pLuaState.GetStringArgument(1)
    hSerialId = g_pLuaState.GetNumberArgument(2)
    vOffset.y = g_pLuaState.GetNumberArgument(3)
    fDelayTime = g_pLuaState.GetNumberArgument(4)

    hInstance = GetNtlDTCinematicManager().CommandVisualEffectCreate(pKey, hSerialId, vOffset, fDelayTime)

    g_pLuaState.PushNumber(hInstance)

    return 1

#//////////////////////////////////////////////////////////////////////////
# des : visual effect world position.
# ------------------------------------------------------------------------
# paramater1 : effect key
# paramater2 : world position x
# paramater3 : world position y
# paramater4 : world position z
# paramater5 : delay time
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNEffectWorld(L) -> "int":
    vWorld: "RwV3d" = None

    pKey = g_pLuaState.GetStringArgument(1)
    vWorld.x = g_pLuaState.GetNumberArgument(2)
    vWorld.y = g_pLuaState.GetNumberArgument(3)
    vWorld.z = g_pLuaState.GetNumberArgument(4)
    fDelayTime = g_pLuaState.GetNumberArgument(5)

    hInstance = GetNtlDTCinematicManager().CommandVisualEffectCreate(pKey, vWorld, fDelayTime)

    g_pLuaState.PushNumber(hInstance)

    return 1

#//////////////////////////////////////////////////////////////////////////
# des : visual effect delete.
# ------------------------------------------------------------------------
# paramater1 : visual effect instance
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNEffectDelete(L) -> "int":
    hInstance = g_pLuaState.GetNumberArgument(1)

    GetNtlDTCinematicManager().CommandVisualEffectDelete(hInstance)

    return 0

#//////////////////////////////////////////////////////////////////////////
# des : visual effect delete.
# ------------------------------------------------------------------------
# paramater1 : visual effect instance
#//////////////////////////////////////////////////////////////////////////

def LuaGlue_AddCNCameraSoftActorDist(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    fHeightOffset = g_pLuaState.GetNumberArgument(2)
    fAngleX = g_pLuaState.GetNumberArgument(3)
    fAngleY = g_pLuaState.GetNumberArgument(4)
    fDistance = g_pLuaState.GetNumberArgument(5)
    fLifeTime = g_pLuaState.GetNumberArgument(6)
    fDelayTime = g_pLuaState.GetNumberArgument(7)

    vLookAt = GetLuaGlueStack().GetCameraLookAt()

    GetNtlDTCinematicManager().CommandCameraSoftActorDist(hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, vLookAt, fDelayTime)

    return 0

def LuaGlue_AddCNCameraSoftActorDyncLookAtDist(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    fHeightOffset = g_pLuaState.GetNumberArgument(2)
    fAngleX = g_pLuaState.GetNumberArgument(3)
    fAngleY = g_pLuaState.GetNumberArgument(4)
    fDistance = g_pLuaState.GetNumberArgument(5)
    fLifeTime = g_pLuaState.GetNumberArgument(6)
    fDelayTime = g_pLuaState.GetNumberArgument(7)

    GetNtlDTCinematicManager().CommandCameraSoftActorDynamicLookAtDist(hSerialId, fHeightOffset, fAngleX, fAngleY, fDistance, fLifeTime, fDelayTime)

    return 0

def LuaGlue_AddCNCameraSoftCurrRotX(L) -> "int":
    fLastAngle = g_pLuaState.GetNumberArgument(1)
    fInterTime = g_pLuaState.GetNumberArgument(2)
    fLifeTime = g_pLuaState.GetNumberArgument(3)
    fDelayTime = g_pLuaState.GetNumberArgument(4)

    GetNtlDTCinematicManager().CommandCameraSoftCurrentRotateX(fLastAngle, fInterTime, fLifeTime, fDelayTime)

    return 0

def LuaGlue_AddCNCameraSoftCurrRotY(L) -> "int":
    fLastAngle = g_pLuaState.GetNumberArgument(1)
    fInterTime = g_pLuaState.GetNumberArgument(2)
    fLifeTime = g_pLuaState.GetNumberArgument(3)
    fDelayTime = g_pLuaState.GetNumberArgument(4)

    GetNtlDTCinematicManager().CommandCameraSoftCurrentRotateY(fLastAngle, fInterTime, fLifeTime, fDelayTime)

    return 0

def LuaGlue_AddCNCameraSoftCurrRotZ(L) -> "int":
    fLastAngle = g_pLuaState.GetNumberArgument(1)
    fInterTime = g_pLuaState.GetNumberArgument(2)
    fLifeTime = g_pLuaState.GetNumberArgument(3)
    fDelayTime = g_pLuaState.GetNumberArgument(4)

    GetNtlDTCinematicManager().CommandCameraSoftCurrentRotateZ(fLastAngle, fInterTime, fLifeTime, fDelayTime)

    return 0

def LuaGlue_AddCNCameraSoftCurrFov(L) -> "int":
    fLastFov = g_pLuaState.GetNumberArgument(1)
    fInterTime = g_pLuaState.GetNumberArgument(2)
    fDelayTime = g_pLuaState.GetNumberArgument(3)

    GetNtlDTCinematicManager().CommandCameraSoftCurrentFov(fLastFov, fInterTime, fDelayTime)

    return 0

def LuaGlue_AddCNCameraSoftPause(L) -> "int":
    fLifeTime = g_pLuaState.GetNumberArgument(1)
    fDelayTime = g_pLuaState.GetNumberArgument(2)

    GetNtlDTCinematicManager().CommandCameraSoftPause(fLifeTime, fDelayTime)

    return 0

def LuaGlue_AddCNCameraSplineSelf(L) -> "int":
    vPos: "RwV3d" = None

    vPos.x = g_pLuaState.GetNumberArgument(1)
    vPos.y = g_pLuaState.GetNumberArgument(2)
    vPos.z = g_pLuaState.GetNumberArgument(3)
    fAngleX = g_pLuaState.GetNumberArgument(4)
    fAngleY = g_pLuaState.GetNumberArgument(5)
    fAngleZ = g_pLuaState.GetNumberArgument(6)
    pKey = g_pLuaState.GetStringArgument(7)
    fDelayTime = g_pLuaState.GetNumberArgument(8)

    GetNtlDTCinematicManager().CommandCameraSplineSelf(vPos, fAngleX, fAngleY, fAngleZ, pKey, fDelayTime)

    return 0

def LuaGlue_AddCNCameraSplineSelfActor(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    fHeightRate = g_pLuaState.GetNumberArgument(2)
    fAngleX = g_pLuaState.GetNumberArgument(3)
    fAngleY = g_pLuaState.GetNumberArgument(4)
    fAngleZ = g_pLuaState.GetNumberArgument(5)
    pKey = g_pLuaState.GetStringArgument(6)
    fDelayTime = g_pLuaState.GetNumberArgument(7)

    GetNtlDTCinematicManager().CommandCameraSplineSelfActor(hSerialId, fHeightRate, fAngleX, fAngleY, fAngleZ, pKey, fDelayTime)

    return 0


def LuaGlue_AddCNCameraSplineCurrDyncLookAt(L) -> "int":
    hLookAtSerialId = g_pLuaState.GetNumberArgument(1)
    fHeightOffset = g_pLuaState.GetNumberArgument(2)
    pKey = g_pLuaState.GetStringArgument(3)
    fLifeTime = g_pLuaState.GetNumberArgument(4)
    fDelayTime = g_pLuaState.GetNumberArgument(5)

    GetNtlDTCinematicManager().CommandCameraSplineCurrentDynamicLookAt(hLookAtSerialId, fHeightOffset, pKey, fLifeTime, fDelayTime)

    return 0

def LuaGlue_AddCNCameraShake(L) -> "int":
    fWeightValue = g_pLuaState.GetNumberArgument(1)
    fHeightValue = g_pLuaState.GetNumberArgument(2)
    fDelayTime = g_pLuaState.GetNumberArgument(3)

    GetNtlDTCinematicManager().CommandCameraShake(fWeightValue, fHeightValue, fDelayTime)

    return 0

def LuaGlue_AddCNCameraShakeFactor(L) -> "int":
    fWeightValue = g_pLuaState.GetNumberArgument(1)
    fHeightValue = g_pLuaState.GetNumberArgument(2)

    GetNtlDTCinematicManager().CommandCameraShakeFactor(fWeightValue, fHeightValue)

    return 0

def LuaGlue_AddCNCameraShakeFactorReset(L) -> "int":
    GetNtlDTCinematicManager().CommandCameraShakeFactorReset()

    return 0


def LuaGlue_AddCNFadeIn(L) -> "int":
    fLifeTime = g_pLuaState.GetNumberArgument(1)
    byRed = g_pLuaState.GetNumberArgument(2)
    byGreen = g_pLuaState.GetNumberArgument(3)
    byBlue = g_pLuaState.GetNumberArgument(4)
    fDelayTime = g_pLuaState.GetNumberArgument(5)

    GetNtlDTCinematicManager().CommandFadeIn(fLifeTime, byRed, byGreen, byBlue, fDelayTime)

    return 0

def LuaGlue_AddCNFadeOut(L) -> "int":
    fLifeTime = g_pLuaState.GetNumberArgument(1)
    byRed = g_pLuaState.GetNumberArgument(2)
    byGreen = g_pLuaState.GetNumberArgument(3)
    byBlue = g_pLuaState.GetNumberArgument(4)
    fDelayTime = g_pLuaState.GetNumberArgument(5)

    GetNtlDTCinematicManager().CommandFadeOut(fLifeTime, byRed, byGreen, byBlue, fDelayTime)

    return 0

def LuaGlue_AddCNFadeInTVH(L) -> "int":
    fLifeTime = g_pLuaState.GetNumberArgument(1)
    byRed = g_pLuaState.GetNumberArgument(2)
    byGreen = g_pLuaState.GetNumberArgument(3)
    byBlue = g_pLuaState.GetNumberArgument(4)
    fDelayTime = g_pLuaState.GetNumberArgument(5)

    GetNtlDTCinematicManager().CommandFadeInTVH(fLifeTime, byRed, byGreen, byBlue, fDelayTime)

    return 0

def LuaGlue_AddCNFadeOutTVH(L) -> "int":
    fLifeTime = g_pLuaState.GetNumberArgument(1)
    byRed = g_pLuaState.GetNumberArgument(2)
    byGreen = g_pLuaState.GetNumberArgument(3)
    byBlue = g_pLuaState.GetNumberArgument(4)
    fDelayTime = g_pLuaState.GetNumberArgument(5)

    GetNtlDTCinematicManager().CommandFadeOutTVH(fLifeTime, byRed, byGreen, byBlue, fDelayTime)

    return 0

def LuaGlue_AddCNSound2D(L) -> "int":
    pFileName = g_pLuaState.GetStringArgument(1)
    fDelayTime = g_pLuaState.GetNumberArgument(2)

    GetNtlDTCinematicManager().CommnadSound2D(pFileName, fDelayTime)

    return 0

def LuaGlue_AddCNSound3D(L) -> "int":
    pFileName = g_pLuaState.GetStringArgument(1)
    fPosX = g_pLuaState.GetNumberArgument(2)
    fPosY = g_pLuaState.GetNumberArgument(3)
    fPosZ = g_pLuaState.GetNumberArgument(4)
    fDelayTime = g_pLuaState.GetNumberArgument(5)

    vPos: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vPos, fPosX, fPosY, fPosZ)

    GetNtlDTCinematicManager().CommandSound3D(pFileName, vPos, fDelayTime)

    return 0

def LuaGlue_AddCNSoundBGM(L) -> "int":
    pFileName = g_pLuaState.GetStringArgument(1)
    bLoop = g_pLuaState.GetNumberArgument(2)

    GetNtlDTCinematicManager().CommnadSoundBGM(pFileName, bLoop)

    return 0

def LuaGlue_AddCNSoundBGMStop(L) -> "int":
    GetNtlDTCinematicManager().CommnadSoundBGMStop()

    return 0

def LuaGlue_AddCNCharacterShadowOnOff(L) -> "int":
    bOnOff = g_pLuaState.GetNumberArgument(1)

    GetNtlDTCinematicManager().CommandCharacterShadowOnOff(bOnOff)

    return 0

def LuaGlue_AddCNCharacterVisibleOnOff(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    bOnOff = g_pLuaState.GetNumberArgument(2)

    GetNtlDTCinematicManager().CommandCharacterShowOnOff(hSerialId, bOnOff)

    return 0

def LuaGlue_AddCNSceneMoonVisibleOnOff(L) -> "int":
    bOnOff = g_pLuaState.GetNumberArgument(1)

    GetNtlDTCinematicManager().CommandMoonOnOff(bOnOff)

    return 0

def LuaGlue_AddCNSceneRainBloomLight(L) -> "int":
    fFadeInTime = g_pLuaState.GetNumberArgument(1)
    fFadeOutTime = g_pLuaState.GetNumberArgument(2)

    GetNtlDTCinematicManager().CommandRainBloomLight(fFadeInTime, fFadeOutTime)

    return 0

def LuaGlue_AddCNSceneRainSkyLight(L) -> "int":
    fFadeInTime = g_pLuaState.GetNumberArgument(1)
    fFadeOutTime = g_pLuaState.GetNumberArgument(2)

    GetNtlDTCinematicManager().CommandRainSkyLight(fFadeInTime, fFadeOutTime)

    return 0

def LuaGlue_AddCNGuiCommand(L) -> "int":
    pKey = g_pLuaState.GetStringArgument(1)
    bShow = g_pLuaState.GetNumberArgument(2)
    fDelayTime = g_pLuaState.GetNumberArgument(3)

    GetNtlDTCinematicManager().CommandGuiCmd(pKey, bShow, fDelayTime)

    return 0


def LuaGlue_AddCNCinematicServerAck(L) -> "int":
    GetNtlDTCinematicManager().CommandServerAck()

    return 0


def LuaGlue_AddSinExplosionAlgorithm_XAxis(L) -> "int":
    uiExcuteID = g_pLuaState.GetNumberArgument( 1 )
    fLifeTime = g_pLuaState.GetNumberArgument( 2 )
    fFrequancy = g_pLuaState.GetNumberArgument( 3 )
    fPhase = g_pLuaState.GetNumberArgument( 4 )
    fAmp = g_pLuaState.GetNumberArgument( 5 )
    fDescFactor = g_pLuaState.GetNumberArgument( 6 )

    GetNtlGameCameraManager().AddSinExplosionAlgorithm_XAxis( uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor )

    return 0


def LuaGlue_AddSinExplosionAlgorithm_YAxis(L) -> "int":
    uiExcuteID = g_pLuaState.GetNumberArgument( 1 )
    fLifeTime = g_pLuaState.GetNumberArgument( 2 )
    fFrequancy = g_pLuaState.GetNumberArgument( 3 )
    fPhase = g_pLuaState.GetNumberArgument( 4 )
    fAmp = g_pLuaState.GetNumberArgument( 5 )
    fDescFactor = g_pLuaState.GetNumberArgument( 6 )

    GetNtlGameCameraManager().AddSinExplosionAlgorithm_YAxis( uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor )

    return 0


def LuaGlue_AddSinExplosionAlgorithm_ZAxis(L) -> "int":
    uiExcuteID = g_pLuaState.GetNumberArgument( 1 )
    fLifeTime = g_pLuaState.GetNumberArgument( 2 )
    fFrequancy = g_pLuaState.GetNumberArgument( 3 )
    fPhase = g_pLuaState.GetNumberArgument( 4 )
    fAmp = g_pLuaState.GetNumberArgument( 5 )
    fDescFactor = g_pLuaState.GetNumberArgument( 6 )

    GetNtlGameCameraManager().AddSinExplosionAlgorithm_ZAxis( uiExcuteID, fLifeTime, fFrequancy, fPhase, fAmp, fDescFactor )

    return 0

def LuaGlue_AddCNCinematicScale(L) -> "int":
    hSerialId = g_pLuaState.GetNumberArgument(1)
    fScale = g_pLuaState.GetNumberArgument(2)  # in percent
    fScaleTime = g_pLuaState.GetNumberArgument(3)  # time
    fDelayTime = g_pLuaState.GetNumberArgument(4)

    GetNtlDTCinematicManager().CommandSobScale(hSerialId, fScale, fScaleTime, fDelayTime)

    return 0

def LuaGlue_DTAddController(L) -> "int":
    pcControllerName = g_pLuaState.GetStringArgument( 1 )
    if not pcControllerName:
        return 0

    GetNtlSLCrowdManager().AddPlayController(pcControllerName)

    return 0

def LuaGlue_DTRemoveController(L) -> "int":
    pcControllerName = g_pLuaState.GetStringArgument( 1 )
    if not pcControllerName:
        return 0

    GetNtlSLCrowdManager().RemovePlayController(pcControllerName)

    return 0

def LuaGlue_GetRefreePos(L) -> "int":
    hSerialID = GetNtlSLCrowdManager().GetRefreeActor().GetSerialID()
    g_pLuaState.PushNumber(hSerialID)

    return 1
