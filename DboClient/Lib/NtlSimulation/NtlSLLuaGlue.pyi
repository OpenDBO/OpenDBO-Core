# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLLuaGlue.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLLuaGlue.h` (475 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSLLuaGlue.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 20
# Abstract		: simulation lua glue function
#
# Desc         :
#

# #ifndef __NTL_SLLUA_GLUE_H__  (preprocessor? i barely know her)
__NTL_SLLUA_GLUE_H__ = True

lua_State = object  # forward declaration (python: "what is a forward declaration")
SHitStuff = object  # forward declaration (python: "what is a forward declaration")

CNtlFSMStateBase = object  # forward declaration (python: "what is a forward declaration")
CNtlBehaviorBase = object  # forward declaration (python: "what is a forward declaration")
CNtlSob = object  # forward declaration (python: "what is a forward declaration")

CNtlLuaState = object  # forward declaration (python: "what is a forward declaration")

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def GetLuaState() -> "CNtlLuaState": ...

def SLLua_CreateState() -> None: ...
def SLLua_Compile() -> None: ...

def SLLua_Setup() -> None: ...
def SLLua_Release() -> None: ...



#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def LuaExec_SLSetupData() -> None: ...
def LuaExec_SobCreate(pSobObj) -> None: ...
def LuaExec_SobDestroy(pSobObj) -> None: ...
def LuaExec_CharStateEnter(uiSerialId, pState) -> None: ...
def LuaExec_CharStateExit(uiSerialId, pState) -> None: ...
def LuaExec_CharBehaviorEnter(uiSerialId, pBehavior) -> None: ...
def LuaExec_CharBehaviorExit(uiSerialId, pBehavior) -> None: ...
def LuaExec_Attack(uiAttackerSerialId, uiDefenderSerialId, pHit) -> None: ...
def LuaExec_Hurt(uiAttackerSerialId, uiDefenderSerialId, pHit) -> None: ...
def LuaExec_SkillCastingEnter(uiSerialId, uiSkillId) -> None: ...
def LuaExec_SkillCastingExit(uiSerialId, uiSkillId, uiSkillSuccess) -> None: ...
def LuaExec_SkillActionEnter(uiSerialId, uiSkillId) -> None: ...
def LuaExec_SkillActionExit(uiSerialId, uiSkillId) -> None: ...
def LuaExec_HTBSkillStepEnter(uiSerialId, uiHtbTblId, uiSkillTblId, uiStepId) -> None: ...
def LuaExec_HTBSkillStepExit(uiSerialId, uiHtbTblId, uiSkillTblId, uiStepId) -> None: ...
def LuaExec_HTBCameraStart(uiAttackSerialId, uiTargetSerialId, uiHtbTblId) -> None: ...
def LuaExec_DragonDNEnter() -> None: ...
def LuaExec_ExplosionCamera(uiExplosionId) -> None: ...
def LuaExec_ObserverCamera(uiIndex) -> None: ...
def LuaExec_DirectionStep(pcStepName) -> None: ...

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


if True:  # extern "C" (python is written in C, so this is basically a no-op)

    #//////////////////////////////////////////////////////////////////////////
    # lua run script
    #//////////////////////////////////////////////////////////////////////////

    int LuaGlue_RunScript(lua_State *L)

    #//////////////////////////////////////////////////////////////////////////
    # lua register function
    #//////////////////////////////////////////////////////////////////////////

    # lua 인자 :
    int LuaGlue_RegisterSLSetupData(lua_State *L)

    # lua 인자 : serial id, sob key name
    int LuaGlue_RegisterSobCreate(lua_State *L)

    # lua 인자 : serial id, sob key name
    int LuaGlue_RegisterSobDestroy(lua_State *L)

    # lua 인자 : serial id, state key name
    int LuaGlue_RegisterCharStateEnter(lua_State *L)

    # lua 인자 : serial id, state key name
    int LuaGlue_RegisterCharStateExit(lua_State *L)

    # lua 인자 : serial id, behavior key name
    int LuaGlue_RegisterCharBehaviorEnter(lua_State *L)

    # lua 인자 : serial id, behavior key name
    int LuaGlue_RegisterCharBehaviorExit(lua_State *L)

    # lua 인자 : attack serial id, target serial id
    int LuaGlue_RegisterAttack(lua_State *L)

    # lua 인자 : attack serial id, target serial id
    int LuaGlue_RegisterHurt(lua_State *L)

    # lua 인자 : attack serial id, target serial id, skill key name
    int LuaGlue_RegisterSkillCastingEnter(lua_State *L)

    # lua 인자 : attack serial id, target serial id, skill key name
    int LuaGlue_RegisterSkillCastingExit(lua_State *L)

    # lua 인자 : attack serial id, target serial id, skill key name
    int LuaGlue_RegisterSkillActionEnter(lua_State *L)

    # lua 인자 : attack serial id, target serial id, skill key name
    int LuaGlue_RegisterSkillActionExit(lua_State *L)

    # lua 인자 : htb attack serial id, htb skill table id, set skill table id, current step id
    int LuaGlue_RegisterHTBSkillStepEnter(lua_State *L)

    # lua 인자 : htb attack serial id, htb skill table id, set skill table id, current step id
    int LuaGlue_RegisterHTBSkillStepExit(lua_State *L)

    # lua 인자 : htb table id
    int LuaGlue_RegisterHTBCameraStart(lua_State *L)

    # lua 인자 :
    int LuaGlue_RegisterDragonDNEnter(lua_State* L)

    # lua 인자 : explosion id
    int LuaGlue_RegisterExplosionCamera(lua_State* L)

    # lua 인자 : camera index
    int LuaGlue_RegisterObserverCamera(lua_State* L)

    #//////////////////////////////////////////////////////////////////////////
    # lua : 물리적/논리적 객체 생성 함수
    #//////////////////////////////////////////////////////////////////////////

    # lua 인자 : key name, add object flag
    int LuaGlue_CreateEffect(lua_State *L)

    # lua 인자 : filename, add object flag
    int LuaGlue_CreateSound(lua_State *L)

    #//////////////////////////////////////////////////////////////////////////
    # lua : Data를 참조할 actor 객체 설정
    #//////////////////////////////////////////////////////////////////////////

    # lua 인자 : serial id
    int LuaGlue_ActiveActor(lua_State *L)

    # lua 인자 : serial id
    int LuaGlue_ActiveObject(lua_State *L)

    # lua 인자 : 없슴.
    int LuaGlue_ActiveActorEdit(lua_State *L)

    # lua 인자 : 없슴.
    int LuaGlue_ActiveObjectEdit(lua_State *L)

    #//////////////////////////////////////////////////////////////////////////
    # lua : transform position에 관련된 함수.
    #//////////////////////////////////////////////////////////////////////////

    # lua 인자 : 없슴.
    int LuaGlue_BeginTransform(lua_State *L)

    # lua 인자 : 없슴.
    int LuaGlue_EndTransform(lua_State *L)

    # lua 인자 : offset x, offset y, offset z
    int LuaGlue_SetPosition(lua_State *L)

    # lua 인자 : bone name, offset x, offset y, offset z
    int LuaGlue_SetBonePosition(lua_State *L)

    # lua 인자 : offset x, offset y, offset z
    int LuaGlue_AddPosition(lua_State *L)

    #//////////////////////////////////////////////////////////////////////////
    # lua : transform direction에 관련된 함수.
    #//////////////////////////////////////////////////////////////////////////

    # lua 인자 : 없슴.
    int LuaGlue_SetDirection(lua_State *L)

    #//////////////////////////////////////////////////////////////////////////
    # lua : transform scale에 관련된 함수.
    #//////////////////////////////////////////////////////////////////////////

    # lua 인자 : scale x, scale y, scale z
    int LuaGlue_SetScale(lua_State *L)

    #//////////////////////////////////////////////////////////////////////////
    # lua : attach에 관련된 함수.
    #//////////////////////////////////////////////////////////////////////////

    # lua 인자 : offset x, offset y, offset z
    int LuaGlue_AttachWorld(lua_State *L)

    # lua 인자 : bone name
    int LuaGlue_AttachBone(lua_State *L)

    #//////////////////////////////////////////////////////////////////////////
    # lua : actor 정보와 관련된 함수.
    #//////////////////////////////////////////////////////////////////////////

    # lua 인자 : actor serial id, actor height offset rate
    int LuaGlue_GetActorPosition(lua_State *L)

    # lua 인자 : actor serial id, actor height offset rate, front distance
    int LuaGlue_GetActorFrontPosition(lua_State *L)

    # lua 인자 : actor serial id, actor height offset rate, back distance
    int LuaGlue_GetActorBackPosition(lua_State *L)

    # lua 인자 : actor serial id, actor height offset rate, left distance
    int LuaGlue_GetActorLeftPosition(lua_State *L)

    # lua 인자 : actor serial id, actor height offset rate, right distance
    int LuaGlue_GetActorRightPosition(lua_State *L)

    #//////////////////////////////////////////////////////////////////////////
    # lua : camera에 관련된 함수.
    #//////////////////////////////////////////////////////////////////////////

    int LuaGlue_CameraShake(lua_State *L)

    # lua 인자 : shake weight, shake height
    int LuaGlue_SetCameraShakeFactor(lua_State *L)

    # lua 인자 : 없슴.
    int LuaGlue_ResetCameraShakeFactor(lua_State *L)

    # lua 인자 : fov value
    int LuaGlue_SetCameraFov(lua_State *L)

    # lua 인자 : camera direction node previous node에 attach 시키는 flag를 enable 한다.
    int LuaGlue_CameraDirectChildBegin(lua_State *L)

    # lua 인자 : camera direction node previous node에 attach 시키는 flag를 disable 한다.
    int LuaGlue_CameraDirectChildEnd(lua_State *L)

    # lua 인자 : camera direction node clear
    int LuaGlue_CameraDirectClear(lua_State *L)

    # lua 인자 : keep time(유지시간)
    int LuaGlue_AddCameraPauseNode(lua_State *L)

    # lua 인자 : start position x, start position y, start position z, direct property key name
    int LuaGlue_AddSplineCameraSelfNode(lua_State *L)

    int LuaGlue_AddSkillSplineDynamicActorSelfNode(lua_State *L)

    # lua 인자 : actor height offset, property key
    int LuaGlue_AddSkillSplineDynamicLookAtNode(lua_State *L)

    # lua 인자 : actor height offset, property key
    int LuaGlue_AddSkillSplineDynamicLookAtCenterNode(lua_State *L)

    int LuaGlue_AddSkillSplineStaticPosDynamicLookAtNode(lua_State *L)

    # lua 인자 : direct property key name
    int LuaGlue_AddSkillAttackerSplineCameraSelfNode(lua_State *L)

    # lua 인자 : direct property key name
    int LuaGlue_AddSkillTargetSplineCameraSelfNode(lua_State *L)

    # lua 인자 : actor serial id, direct property key name
    int LuaGlue_AddSkillSplineActorRefSelfNode(lua_State *L)

    #//////////////////////////////////////////////////////////////////////////
    # lua : Logic => actor
    #//////////////////////////////////////////////////////////////////////////

    # lua 인자 : serial id
    int LuaGlue_GetOwnerSerialId(lua_State *L)

    # lua 인자 : serial id
    int LuaGlue_GetActorType(lua_State *L)

    # lua 인자 : serial id
    int LuaGlue_IsAvatarActor(lua_State *L)

    #//////////////////////////////////////////////////////////////////////////
    # lua : Logic => HTB camera control 속성에 관련된 함수.
    #//////////////////////////////////////////////////////////////////////////

    # lua 인자 : 없슴.
    int LuaGlue_GetSkillAttackSerialId(lua_State *L)

    # lua 인자 : 없슴.
    int LuaGlue_GetSkillTargetSerialId(lua_State *L)

    #//////////////////////////////////////////////////////////////////////////
    # lua : Presentation => day and night
    #//////////////////////////////////////////////////////////////////////////

    # lua 인자 : delay time, duration time, start value, finish value, blend factor
    int LuaGlue_AddDNNode(lua_State *L)

    # lua 인자 : delay time, duration time, finish value, blend factor
    int LuaGlue_AddDNNodeCurrentStart(lua_State *L)


    #//////////////////////////////////////////////////////////////////////////
    # lua : Logic => cinematic 연출에 관련된 함수.
    #//////////////////////////////////////////////////////////////////////////

    int LuaGlue_BeginCinematic(lua_State *L)

    int LuaGlue_EndCinematic(lua_State *L)

    int LuaGlue_BeignCinematicLayer(lua_State *L)

    int LuaGlue_EndCinematicLayer(lua_State *L)

    int LuaGlue_BeignCinematicGroup(lua_State *L)

    int LuaGlue_EndCinematicGroup(lua_State *L)

    int LuaGlue_BeginCinematicSibling(lua_State *L)

    int LuaGlue_EndCinematicSibling(lua_State *L)

    int LuaGlue_BeginCinematicCameraAsync(lua_State *L)

    int LuaGlue_EndCinematicCameraAsync(lua_State *L)

    int LuaGlue_BeginCinematicCameraLock(lua_State *L)

    int LuaGlue_EndCinematicCameraLock(lua_State *L)

    int LuaGlue_CNViewShow(lua_State *L)

    int LuaGlue_CNViewHide(lua_State *L)

    int LuaGlue_CNBalloon(lua_State *L)

    int LuaGlue_CNBalloonBegin(lua_State *L)

    int LuaGlue_CNBalloonProgress(lua_State *L)

    int LuaGlue_CNBalloonEnd(lua_State *L)

    int LuaGlue_CNBalloonSingle(lua_State *L)

    int LuaGlue_CNFlash(lua_State *L)

    int LuaGlue_AddCNMobCreate(lua_State *L)

    int LuaGlue_AddCNNpcCreate(lua_State *L)

    int LuaGlue_AddCNSobDelete(lua_State *L)

    int LuaGlue_AddCNSobMove(lua_State *L)

    int LuaGlue_AddCNSobSplineMove(lua_State *L)

    int LuaGlue_AddCNSobSplineWalkMove(lua_State *L)

    int LuaGlue_AddCNSobSplineFlyMove(lua_State *L)

    int LuaGlue_AddCNSobTriggerObjectState(lua_State *L)

    int LuaGlue_AddCNSobDirectPlay(lua_State *L)

    int LuaGlue_AddCNSobAnimPlay(lua_State *L)

    int LuaGlue_AddCNSobAnimPlayPositionSetting(lua_State *L)

    int LuaGlue_AddCNSobPositionSetting(lua_State *L)

    int LuaGlue_AddCNSobDirectSetting(lua_State *L)

    int LuaGlue_AddCNSobRotateY(lua_State *L)

    int LuaGlue_AddCNPause(lua_State *L)

    int LuaGlue_AddCNEffectActorBone(lua_State *L)

    int LuaGlue_AddCNEffectActorOffset(lua_State *L)

    int LuaGlue_AddCNEffectWorld(lua_State *L)

    int LuaGlue_AddCNEffectDelete(lua_State *L)

    int LuaGlue_AddCNCameraSoftActorDist(lua_State *L)

    int LuaGlue_AddCNCameraSoftActorDyncLookAtDist(lua_State *L)

    int LuaGlue_AddCNCameraSoftCurrRotX(lua_State *L)

    int LuaGlue_AddCNCameraSoftCurrRotY(lua_State *L)

    int LuaGlue_AddCNCameraSoftCurrRotZ(lua_State *L)

    int LuaGlue_AddCNCameraSoftCurrFov(lua_State *L)

    int LuaGlue_AddCNCameraSoftPause(lua_State *L)

    int LuaGlue_AddCNCameraSplineSelf(lua_State *L)

    int LuaGlue_AddCNCameraSplineSelfActor(lua_State *L)

    int LuaGlue_AddCNCameraSplineCurrDyncLookAt(lua_State *L)

    int LuaGlue_AddCNCameraShake(lua_State *L)

    int LuaGlue_AddCNCameraShakeFactor(lua_State *L)

    int LuaGlue_AddCNCameraShakeFactorReset(lua_State *L)

    int LuaGlue_AddCNFadeIn(lua_State *L)

    int LuaGlue_AddCNFadeOut(lua_State *L)

    int LuaGlue_AddCNFadeInTVH(lua_State *L)

    int LuaGlue_AddCNFadeOutTVH(lua_State *L)

    int LuaGlue_AddCNSound2D(lua_State *L)

    int LuaGlue_AddCNSound3D(lua_State *L)

    int LuaGlue_AddCNSoundBGM(lua_State *L)

    int LuaGlue_AddCNSoundBGMStop(lua_State *L)

    int LuaGlue_AddCNCharacterShadowOnOff(lua_State *L)

    int LuaGlue_AddCNCharacterVisibleOnOff(lua_State *L)

    int LuaGlue_AddCNSceneMoonVisibleOnOff(lua_State *L)

    int LuaGlue_AddCNSceneRainBloomLight(lua_State *L)

    int LuaGlue_AddCNSceneRainSkyLight(lua_State *L)

    int LuaGlue_AddCNGuiCommand(lua_State *L)

    int LuaGlue_AddCNCinematicServerAck(lua_State *L)

    #//////////////////////////////////////////////////////////////////////////
    # lua : Logic => Explosion camera 연출에 관련된 함수.
    #//////////////////////////////////////////////////////////////////////////

    int LuaGlue_AddSinExplosionAlgorithm_XAxis(lua_State *L)

    int LuaGlue_AddSinExplosionAlgorithm_YAxis(lua_State *L)

    int LuaGlue_AddSinExplosionAlgorithm_ZAxis(lua_State *L)



    #/////////////////////////////////////////////////////////////////////////

    int LuaGlue_AddCNCinematicScale(lua_State *L)


    #//////////////////////////////////////////////////////////////////////////
    # 천하제일 무도회 관련 연출
    #//////////////////////////////////////////////////////////////////////////

    int LuaGlue_DTAddController(lua_State *L)

    int LuaGlue_DTRemoveController(lua_State *L)

    int LuaGlue_GetRefreePos(lua_State* L)



# #endif
