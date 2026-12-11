# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobMascot.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobMascot.cpp` (875 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobMascot import *  # noqa: F403 (it is fine)

# shared
from GraphicDataTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from SystemEffectTable import *  # noqa: F403 (it is fine)
from NtlMascot import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlCharacterData import *  # noqa: F403 (it is fine)

# simulation
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLLogicDef import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobPlayer import *  # noqa: F403 (it is fine)
from NtlFSMDef import *  # noqa: F403 (it is fine)
from NtlSobMascotAttr import *  # noqa: F403 (it is fine)
from NtlSobMascotProxy import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    # follow, tw CNtlFSMAutoTraceOwnerCmdAI
    MASCOT_FOLLOW_SIDE = 0.5  #/< tw: offset to the right of the owner
    MASCOT_FOLLOW_BACK = 0.5  #/< tw: offset behind the owner
    MASCOT_FOLLOW_TICK = 0.5  #/< tw: the owner distance is checked this often
    MASCOT_FOLLOW_DIST = 1.6  #/< tw: further from the owner than this the mascot moves
    MASCOT_TELEPORT_DIST = 12.0  #/< tw: further than this the mascot is put back near its owner
    MASCOT_TELEPORT_FAR_DIST = 24.0
    MASCOT_TELEPORT_FAR_GAP = 8.0  #/< tw: distance to the owner after a teleport from further than 24 m
    MASCOT_TELEPORT_NEAR_GAP = 1.0
    MASCOT_FLOAT_RATIO = 1.05  #/< tw: floats at this share of the owner's model height
    MASCOT_FLOAT_DEFAULT = 1.4  #/< used while the owner model is not loaded

    # move, tw CNtlBehaviorMascotMove
    MASCOT_MOVE_SPEED = 5.0  #/< tw: run speed, also the speed the run animation plays at 1.0
    MASCOT_MOVE_BRAKE = 3.0  #/< slows down to this times the distance left
    MASCOT_MOVE_MIN_SPEED = 1.0
    MASCOT_MOVE_CATCH_UP_DIST = 4.0  #/< further behind than this the mascot runs faster than its owner
    MASCOT_MOVE_CATCH_UP = 1.3
    MASCOT_OWNER_MOVING_SPEED = 0.5  #/< the owner moves faster than this

    # idle, tw CNtlBehaviorMascotIdle
    MASCOT_HOVER_RADIUS = 1.0  #/< tw: stays this far from the point over the owner's head
    MASCOT_HOVER_SPEED = 5.0
    MASCOT_IDLE_ACTION_TIME = [ 38.6, 10.0, 8.7, 12.8, 17.0, 23.7, 30.8, 33.5 ]  #/< tw: time between the idle variants

    # spawn, tw CNtlBehaviorMascotSpawn
    MASCOT_SPAWN_HIDE_TIME = 1.0  #/< tw: hidden this long before the appear animation
    MASCOT_SPAWN_FADE_TIME = 1.0  #/< tw: fades in this long with the appear animation

    MASCOT_EMOTION_EFFECT_TIME = 5.0  #/< tw: an emotion effect stays this long
    MASCOT_EMOTION_TIME = 2.0  #/< tw: a looping emotion animation plays this long
    MASCOT_WORRY_TIME = 150.0
    MASCOT_BORED_TIME = 180.0  #/< tw: idle this long the mascot shows it is bored
    MASCOT_SKILL_RANGE_TIME = 1.0  #/< tw: the auto looting area is shown this long
    const RwChar* const MASCOT_EFFECT_SKILL_RANGE = "GME_ATTACK_RANGE"

    const RwChar* const MASCOT_EMOTION_EFFECT[] =
        "GME_Mascot_Worry",
        "GME_Mascot_Respect",
        "GME_Mascot_Wonder",
        "GME_Mascot_Cheer",
        "GME_Mascot_Disappointment",
        "GME_Mascot_Hooray",
        "GME_Mascot_Bored",
        "GME_Mascot_Miss",
    static_assert(_countof(MASCOT_EMOTION_EFFECT) == MASCOT_EMOTION_EFFECT_COUNT, "one effect per eMASCOT_EMOTION below MASCOT_EMOTION_SKILL")

    def IsOwnerFainting(uiStateId) -> "RwBool":
        return uiStateId == NTL_FSMSID_FAINTING or uiStateId == NTL_FSMSID_DIE

    def IsOwnerSitting(uiStateId) -> "RwBool":
        return uiStateId == NTL_FSMSID_SITDOWN or uiStateId == NTL_FSMSID_SIT

    def IsOwnerHidden(uiStateId) -> "RwBool":
        return uiStateId == NTL_FSMSID_TELEPORT or uiStateId == NTL_FSMSID_ONBUS or uiStateId == NTL_FSMSID_DESPAWN

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_hOwner = INVALID_SERIAL_ID
        m_eState = MASCOT_STATE_IDLE
        m_bFinish = False

        m_uiAnimKey = INVALID_GRAPHIC_ANIMATION_ID
        m_bAnimLoop = True
        m_fActionTime = 0.0
        m_fActionLength = 0.0

        m_uiOwnerStateId = NTL_FSMSID_INVALID
        CNtlMath.MathRwV3dAssign(m_vLastOwnerPos, 0.0, 0.0, 0.0)
        m_fOwnerSpeed = 0.0

        m_fSpawnTime = 0.0
        m_bSpawnAppear = False

        m_fFollowTick = 0.0

        m_fIdleTime = 0.0
        m_fNextIdleAction = MASCOT_IDLE_ACTION_TIME[0]
        m_uiIdleActionCount = 0
        m_byIdleAction = 0
        m_byLastIdleAction = 0

        m_pEmotionEffect = None
        m_fEmotionEffectTime = 0.0
        m_fBoredTime = 0.0

        m_pSkillRangeEffect = None
        m_fSkillRangeTime = 0.0

        # a mascot is decoration: no targeting, no lua, no collision
        SetFlags(SLFLAG_ADD_UPDATE | SLFLAG_NOT_TARGETED | SLFLAG_NOT_HIGHLIGHTED | SLFLAG_NOT_WORLD_HEIGHT_CHECK)
        SetActorFlags(SLFLAG_ACTOR_HAVE_LIFE)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CNtlSobMascot::Create")

    m_pSobProxy = NTL_NEW CNtlSobMascotProxy
    m_pSobProxy.Create(0)
    m_pSobProxy.SetSobObj(self)

    if not CNtlSobActor.Create():
        NTL_RETURN(False)

    SetClassName(SLCLASS_NAME_MASCOT)

    NTL_RETURN(True)

def Destroy(self) -> None:
    DeleteEffects()

    CNtlSobActor.Destroy()

def GetMascotAttr(self) -> "CNtlSobMascotAttr":
    return CNtlSobMascotAttr(GetSobAttr())

def GetMascotProxy(self) -> "CNtlSobMascotProxy":
    return CNtlSobMascotProxy(GetSobProxy())

def SetMascotTblidx(self, mascotTblidx) -> "RwBool":
    pAttr = GetMascotAttr()
    if pAttr == None or not pAttr.SetMascotTblidx(mascotTblidx):
        return False

    if not GetMascotProxy().CreatePLEntity(pAttr.GetModelName()):
        return False

    m_uiAnimKey = INVALID_GRAPHIC_ANIMATION_ID
    return True

def GetMascotTblidx(self) -> "TBLIDX":
    pAttr = GetMascotAttr()
    return pAttr ? pAttr.GetMascotTblidx() : INVALID_TBLIDX

def GetOwnerPlayer(self) -> "CNtlSobPlayer":
    pSob = GetNtlSobManager().GetSobObject(m_hOwner)
    if pSob == None:
        return None

    if pSob.GetClassID() != SLCLASS_PLAYER and pSob.GetClassID() != SLCLASS_AVATAR:
        return None

    return CNtlSobPlayer(pSob)

def Spawn(self, bPlayAppear) -> None:
    pOwner = GetOwnerPlayer()
    if pOwner:
        SnapToOwner(pOwner)

    # the owner state is picked up as new, a sitting owner puts the mascot to sleep
    m_uiOwnerStateId = NTL_FSMSID_INVALID

    if bPlayAppear and GetSobProxy().IsExistBaseAnimation(NML_SPAWN):
        # tw: hidden for a second, then the appear animation fades in; the animation plays the
        # P_MCT_APPEAR effect itself. The owner state is picked up when the spawn ends.
        m_eState = MASCOT_STATE_SPAWN
        m_fSpawnTime = 0.0
        m_bSpawnAppear = False
        GetSobProxy().EnableVisible(False)
        return

    EnterIdle()

    if pOwner:
        UpdateOwnerState(pOwner)

def PlayAction(self, uiAnimKey) -> None:
    if m_eState == MASCOT_STATE_SPAWN or m_eState == MASCOT_STATE_SLEEP:
        return

    if not GetSobProxy().IsExistBaseAnimation(uiAnimKey):
        return

    m_eState = MASCOT_STATE_ACTION
    ChangeAnim(uiAnimKey, False)

def PlayTimedAction(self, uiAnimKey, bLoop, fLoopTime) -> None:
    if not bLoop:
        PlayAction(uiAnimKey)
        return

    if m_eState == MASCOT_STATE_SPAWN or m_eState == MASCOT_STATE_SLEEP:
        return

    if not GetSobProxy().IsExistBaseAnimation(uiAnimKey):
        return

    m_eState = MASCOT_STATE_ACTION
    ChangeAnim(uiAnimKey, True)

    m_fActionTime = 0.0
    m_fActionLength = fLoopTime > 0.0 ? fLoopTime : MASCOT_EMOTION_TIME

def PlayEmotion(self, byEmotion, skillTblidx) -> None:
    match byEmotion:
        case MASCOT_EMOTION_WORRY:
            # tw: lies down over its fainted owner
            pOwner = GetOwnerPlayer()
            if pOwner and m_eState != MASCOT_STATE_SPAWN and m_eState != MASCOT_STATE_SLEEP:
                vPos = pOwner.GetPosition()
                vPos.y = GetFloatHeight(pOwner)
                SetPosition(vPos)

            PlayTimedAction(FAINTING, True, MASCOT_WORRY_TIME)
            break
        case MASCOT_EMOTION_RESPECT:
            case MASCOT_EMOTION_WONDER:
                case MASCOT_EMOTION_CHEER:
                    case MASCOT_EMOTION_HOORAY:
                        PlayAction(SOC_HAPPY)
        break
        case MASCOT_EMOTION_DISAPPOINTMENT:
            case MASCOT_EMOTION_MISS:
                PlayAction(SOC_SAD)
        break
        case MASCOT_EMOTION_BORED:
            PlayTimedAction(SOC_CONFUSION, True, MASCOT_EMOTION_TIME)
        break
        case MASCOT_EMOTION_SKILL:
            # mascot skills cast with the SKILL_ animations of the mascot model
            uiAnimKey = SKILL_ANIMATION_START

            pSkillTbl = API_GetTableContainer().GetSkillTable().FindData(skillTblidx)
            if pSkillTbl and pSkillTbl.wAction_Animation_Index >= SKILL_ANIMATION_START and pSkillTbl.wAction_Animation_Index < SKILL_ANIMATION_END:
                uiAnimKey = pSkillTbl.wAction_Animation_Index

            PlayAction(uiAnimKey)
            CreateSkillRangeEffect(skillTblidx)
            break
        case _:
            return

    if byEmotion < MASCOT_EMOTION_EFFECT_COUNT:
        CreateEmotionEffect(byEmotion)

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == g_EventSobAnimPlay:
        pAnimPlay = SNtlEventSobAnimPlay(pMsg.pData)
        PlayTimedAction(pAnimPlay.uiAnimId, pAnimPlay.bTimeLoop, pAnimPlay.fLoopTime)
        return

    if pMsg.Id == g_EventSobMascotEmotion:
        pEmotion = SNtlEventSobMascotEmotion(pMsg.pData)
        PlayEmotion(pEmotion.byEmotion, pEmotion.skillTblidx)
        return

    CNtlSobActor.HandleEvents(pMsg)

def Update(self, fElapsed) -> None:
    if m_bFinish:
        return

    UpdateEffects(fElapsed)

    # gone with an owner that left our view
    pOwner = GetOwnerPlayer()
    if pOwner == None:
        m_bFinish = True
        return

    # the owner tells us we were dismissed by dropping our handle; tw removes it at once
    if pOwner.GetMascotSerial() != GetSerialID():
        m_bFinish = True
        return

    if m_eState == MASCOT_STATE_SPAWN:
        UpdateSpawn(pOwner, fElapsed)
        CNtlSobActor.Update(fElapsed)
        return

    UpdateOwnerState(pOwner)
    UpdateVisible(pOwner)
    UpdateFollow(pOwner, fElapsed)
    UpdateAnimation(fElapsed)
    UpdateBored(fElapsed)

    CNtlSobActor.Update(fElapsed)

def UpdateOwnerState(self, pOwner) -> None:
    uiStateId = Logic_GetActorStateId(pOwner)
    if uiStateId == m_uiOwnerStateId:
        return

    uiOldStateId = m_uiOwnerStateId
    m_uiOwnerStateId = uiStateId

    # the worry emotion of a fainted owner ends when the owner gets back up
    if IsOwnerFainting(uiOldStateId) and not IsOwnerFainting(uiStateId) and m_eState == MASCOT_STATE_ACTION and m_uiAnimKey == FAINTING:
        EnterIdle()

    # tw: sleeps with the TRIGGER_0 animation while the owner sits
    if IsOwnerSitting(uiStateId):
        if m_eState != MASCOT_STATE_SLEEP and GetSobProxy().IsExistBaseAnimation(PC_TRIGGER_ANIMATION_START):
            m_eState = MASCOT_STATE_SLEEP
            ChangeAnim(PC_TRIGGER_ANIMATION_START, True)
        return

    if m_eState == MASCOT_STATE_SLEEP:
        EnterIdle()

def UpdateVisible(self, pOwner) -> None:
    pOwnerProxy = pOwner.GetSobProxy()
    pOwnerEntity = pOwnerProxy ? pOwnerProxy.GetPLMainEntity() : None

    bVisible = pOwnerEntity != None
    and pOwnerEntity.IsVisible()
    and pOwnerProxy.IsProxySystemVisible()
    and not IsOwnerHidden(m_uiOwnerStateId)

    GetSobProxy().EnableVisible(bVisible)

def UpdateSpawn(self, pOwner, fElapsed) -> None:
    # tw: stays where it was created, at the float height
    vPos = GetPosition()
    vPos.y = GetFloatHeight(pOwner)
    SetPosition(vPos)

    m_fSpawnTime += fElapsed
    if m_fSpawnTime < MASCOT_SPAWN_HIDE_TIME:
        return

    if not m_bSpawnAppear:
        m_bSpawnAppear = True
        ChangeAnim(NML_SPAWN, False)
        GetSobProxy().SetAlpha(0)

    UpdateVisible(pOwner)

    fFade = (m_fSpawnTime - MASCOT_SPAWN_HIDE_TIME) / MASCOT_SPAWN_FADE_TIME
    GetSobProxy().SetAlpha((255.0 * min(fFade, 1.0)))

    # timed rather than waiting for the end flag, which is not reliable for one shot animations
    m_fActionTime += fElapsed
    if m_fActionTime < m_fActionLength or fFade < 1.0:
        return

    GetSobProxy().SetAlpha(255)
    EnterIdle()

    # pick up whatever the owner did meanwhile
    m_uiOwnerStateId = NTL_FSMSID_INVALID
    UpdateOwnerState(pOwner)

def UpdateAnimation(self, fElapsed) -> None:
    pProxy = GetMascotProxy()
    if not pProxy.IsResourceLoaded():
        return

    if m_eState == MASCOT_STATE_ACTION:
        # timed rather than waiting for the end flag, which is not reliable for one shot animations
        m_fActionTime += fElapsed
        if m_fActionTime >= m_fActionLength:
            EnterIdle()
        return

    if m_eState != MASCOT_STATE_IDLE:
        return

    if m_byIdleAction != 0:
        m_fActionTime += fElapsed
        if m_fActionTime >= m_fActionLength:
            # tw: back to the idle loop, the next variant waits the next time of the table
            m_byIdleAction = 0
            m_uiIdleActionCount += 1
            m_fNextIdleAction = MASCOT_IDLE_ACTION_TIME[m_uiIdleActionCount % _countof(MASCOT_IDLE_ACTION_TIME)]
            ChangeAnim(NML_IDLE_LOOP, True)

    # tw: the two idle variants take turns
    m_fIdleTime += fElapsed
    if m_fIdleTime >= m_fNextIdleAction:
        m_fIdleTime = 0.0
        m_byLastIdleAction = m_byLastIdleAction == 1 ? 2 : 1

        uiAnimKey = m_byLastIdleAction == 1 ? NML_IDLE_01 : NML_IDLE_02
        if pProxy.IsExistBaseAnimation(uiAnimKey):
            m_byIdleAction = m_byLastIdleAction
            ChangeAnim(uiAnimKey, False)

def UpdateFollow(self, pOwner, fElapsed) -> None:
    if fElapsed <= 0.0:
        return

    vOwnerPos = pOwner.GetPosition()

    vOwnerDelta: "RwV3d" = None
    RwV3dSub(vOwnerDelta, vOwnerPos, m_vLastOwnerPos)
    vOwnerDelta.y = 0.0
    fOwnerStep = RwV3dLength(vOwnerDelta)
    m_vLastOwnerPos = vOwnerPos

    # a teleport of the owner is not speed
    if fOwnerStep > MASCOT_TELEPORT_FAR_DIST:
        m_fOwnerSpeed = 0.0
    else:
        m_fOwnerSpeed = m_fOwnerSpeed * 0.8 + (fOwnerStep / fElapsed) * 0.2

    # tw: emotions and sleep do not follow
    if m_eState != MASCOT_STATE_IDLE and m_eState != MASCOT_STATE_MOVE:
        return

    m_fFollowTick += fElapsed
    if m_fFollowTick >= MASCOT_FOLLOW_TICK:
        m_fFollowTick = 0.0
        CheckFollow(pOwner)

    if m_eState == MASCOT_STATE_MOVE:
        UpdateMove(pOwner, fElapsed)
    else:
        UpdateHover(pOwner, fElapsed)

def CheckFollow(self, pOwner) -> None:
    vOwnerPos = pOwner.GetPosition()
    vPos = GetPosition()

    vDiff: "RwV3d" = None
    RwV3dSub(vDiff, vPos, vOwnerPos)
    fDistSq = vDiff.x * vDiff.x + vDiff.z * vDiff.z

    # tw: close enough to the owner; a move goes on while the owner keeps moving
    if fDistSq <= MASCOT_FOLLOW_DIST * MASCOT_FOLLOW_DIST:
        if m_eState == MASCOT_STATE_MOVE and not IsOwnerMoving():
            EnterIdle()
        return

    # tw: left far behind, put near the owner on the side it was and let it run in
    if fDistSq > MASCOT_TELEPORT_DIST * MASCOT_TELEPORT_DIST:
        fGap = fDistSq > MASCOT_TELEPORT_FAR_DIST * MASCOT_TELEPORT_FAR_DIST ? MASCOT_TELEPORT_FAR_GAP : MASCOT_TELEPORT_NEAR_GAP

        fLength = RwV3dLength(vDiff)
        if fLength > 0.001:
            RwV3dScale(vDiff, vDiff, fGap / fLength)

        RwV3dAdd(vPos, vOwnerPos, vDiff)
        vPos.y = GetFloatHeight(pOwner)
        SetPosition(vPos)

    if m_eState == MASCOT_STATE_MOVE:
        return

    vDest: "RwV3d" = None
    GetFollowPos(pOwner, vDest)

    fDestX = vDest.x - vPos.x
    fDestZ = vDest.z - vPos.z
    if fDestX * fDestX + fDestZ * fDestZ > MASCOT_FOLLOW_DIST * MASCOT_FOLLOW_DIST:
        StartMove()

def IsOwnerMoving(self) -> "RwBool":
    return m_fOwnerSpeed > MASCOT_OWNER_MOVING_SPEED

def UpdateMove(self, pOwner, fElapsed) -> None:
    # tw moves to where the owner was at the last check and stops there, which stutters behind
    # a walking owner; the follow point is chased every frame instead
    vDest: "RwV3d" = None
    GetFollowPos(pOwner, vDest)
    vDest.y = GetFloatHeight(pOwner)

    vPos = GetPosition()
    vToDest: "RwV3d" = None
    RwV3dSub(vToDest, vDest, vPos)
    fLength = RwV3dLength(vToDest)

    # tw run speed, slowing down on arrival; at least the owner's speed and faster when lagging behind
    fSpeed = max(m_fOwnerSpeed, min(MASCOT_MOVE_SPEED, fLength * MASCOT_MOVE_BRAKE))
    if fLength > MASCOT_MOVE_CATCH_UP_DIST:
        fSpeed = max(fSpeed, m_fOwnerSpeed * MASCOT_MOVE_CATCH_UP)
    fSpeed = max(fSpeed, MASCOT_MOVE_MIN_SPEED)

    fStep = fSpeed * fElapsed
    if fStep >= fLength:
        SetPosition(vDest)
        if not IsOwnerMoving():
            EnterIdle()
        return

    RwV3dScale(vToDest, vToDest, 1.0 / fLength)
    vPos.x += vToDest.x * fStep
    vPos.y += vToDest.y * fStep
    vPos.z += vToDest.z * fStep
    SetPosition(vPos)

    # tw faces where it moves
    vDir: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vDir, vToDest.x, 0.0, vToDest.z)
    if fLength > 0.1 and RwV3dLength(vDir) > 0.001:
        RwV3dNormalize(vDir, vDir)
        SetDirection(vDir)

    fAnimSpeed = fSpeed / MASCOT_MOVE_SPEED
    GetSobProxy().SetAnimSpeed(max(0.5, min(fAnimSpeed, 2.0)))

def UpdateHover(self, pOwner, fElapsed) -> None:
    # tw: stays a step away from the point over the owner's head, without turning
    vHead = pOwner.GetPosition()
    vHead.y = GetFloatHeight(pOwner)

    vPos = GetPosition()
    vFromHead: "RwV3d" = None
    RwV3dSub(vFromHead, vPos, vHead)
    fLength = RwV3dLength(vFromHead)
    if fLength < 0.001:
        return

    vDest: "RwV3d" = None
    RwV3dScale(vFromHead, vFromHead, MASCOT_HOVER_RADIUS / fLength)
    RwV3dAdd(vDest, vHead, vFromHead)

    vToDest: "RwV3d" = None
    RwV3dSub(vToDest, vDest, vPos)
    fDist = RwV3dLength(vToDest)
    if fDist < 0.001:
        return

    fFactor = 0.9
    if fDist > 3.0:
        fFactor = 0.2 * fDist + 1.0
    elif fDist >= 2.0:
        fFactor = 1.0

    fStep = MASCOT_HOVER_SPEED * fFactor * fElapsed
    if fStep >= fDist:
        SetPosition(vDest)
        return

    vPos.x += vToDest.x / fDist * fStep
    vPos.y += vToDest.y / fDist * fStep
    vPos.z += vToDest.z / fDist * fStep
    SetPosition(vPos)

def ChangeAnim(self, uiAnimKey, bLoop) -> None:
    pProxy = GetSobProxy()

    if not pProxy.IsExistBaseAnimation(uiAnimKey):
        # every mascot model has an idle loop
        if uiAnimKey == NML_IDLE_LOOP:
            return

        uiAnimKey = NML_IDLE_LOOP
        bLoop = True

    # looping animations are only restarted when they change
    if bLoop and m_bAnimLoop and m_uiAnimKey == uiAnimKey:
        return

    if uiAnimKey != RUN_FRONT and uiAnimKey != WALK_FRONT:
        pProxy.SetAnimSpeed(1.0)

    m_uiAnimKey = uiAnimKey
    m_bAnimLoop = bLoop

    if not bLoop:
        m_fActionTime = 0.0
        m_fActionLength = GetMascotProxy().GetAnimPlayTime(uiAnimKey)
        if m_fActionLength <= 0.0:
            m_fActionLength = 2.0
    pProxy.SetBaseAnimation(uiAnimKey, bLoop)

def EnterIdle(self) -> None:
    m_eState = MASCOT_STATE_IDLE
    ChangeAnim(NML_IDLE_LOOP, True)
    GetSobProxy().SetAnimSpeed(1.0)

    # tw: the idle variants start over every time the mascot stops
    m_fIdleTime = 0.0
    m_uiIdleActionCount = 0
    m_fNextIdleAction = MASCOT_IDLE_ACTION_TIME[0]
    m_byIdleAction = 0
    m_byLastIdleAction = 0

def StartMove(self) -> None:
    m_eState = MASCOT_STATE_MOVE
    m_byIdleAction = 0
    ChangeAnim(RUN_FRONT, True)

def GetFollowPos(self, pOwner, vPos) -> None:
    vPos = pOwner.GetPosition()

    vDir = pOwner.GetDirection()
    vDir.y = 0.0
    if RwV3dLength(vDir) < 0.001:
        CNtlMath.MathRwV3dAssign(vDir, 0.0, 0.0, 1.0)
    else:
        RwV3dNormalize(vDir, vDir)

    # right hand side of the owner, slightly behind
    vRight: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vRight, -vDir.z, 0.0, vDir.x)

    vPos.x += vRight.x * MASCOT_FOLLOW_SIDE - vDir.x * MASCOT_FOLLOW_BACK
    vPos.z += vRight.z * MASCOT_FOLLOW_SIDE - vDir.z * MASCOT_FOLLOW_BACK

def GetFloatHeight(self, pOwner) -> "RwReal":
    # the owner's height is already on the real floor; world height queries return the terrain
    # under town floors and bridges, which buried the mascot
    fOwnerHeight = pOwner.GetSobProxy().GetPLEntityHeight() * pOwner.GetSobProxy().GetPLEntityBaseScale()
    fFloat = fOwnerHeight > 0.1 ? fOwnerHeight * MASCOT_FLOAT_RATIO : MASCOT_FLOAT_DEFAULT

    return pOwner.GetPosition().y + fFloat

def SnapToOwner(self, pOwner) -> None:
    vPos: "RwV3d" = None
    GetFollowPos(pOwner, vPos)
    vPos.y = GetFloatHeight(pOwner)

    m_vLastOwnerPos = pOwner.GetPosition()

    SetPosition(vPos)

    vDir = pOwner.GetDirection()
    SetDirection(vDir)

def CreateEmotionEffect(self, byEmotion) -> None:
    if m_pEmotionEffect:
        GetSobProxy().DeletePLChildEffect(m_pEmotionEffect)
        m_pEmotionEffect = None

    vOffset: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vOffset, 0.0, 0.0, 0.0)

    pEffect = GetSobProxy().CreatePLChildEffect(MASCOT_EMOTION_EFFECT[byEmotion], vOffset)
    if pEffect == None or pEffect.IsAutoDelete():
        return

    m_pEmotionEffect = pEffect
    m_fEmotionEffectTime = 0.0

def CreateSkillRangeEffect(self, skillTblidx) -> None:
    # tw: the auto looting area is marked around the owner
    pSkillTbl = API_GetTableContainer().GetSkillTable().FindData(skillTblidx)
    if pSkillTbl == None:
        return

    if API_GetTableContainer().GetSystemEffectTable().GetEffectCodeWithTblidx(pSkillTbl.skill_Effect[0]) != ACTIVE_AUTO_LOOTING:
        return

    pOwner = GetOwnerPlayer()
    if pOwner == None:
        return

    if m_pSkillRangeEffect:
        GetSceneManager().DeleteEntity(m_pSkillRangeEffect)
        m_pSkillRangeEffect = None

    vPos = pOwner.GetPosition()
    pEffect = GetSobProxy().CreatePLEffect(MASCOT_EFFECT_SKILL_RANGE, vPos, True)
    if pEffect == None:
        return

    fRange = pSkillTbl.aSkill_Effect_Value[0]
    if fRange > 0.0:
        pEffect.SetScale(fRange)

    if pEffect.IsAutoDelete():
        return

    m_pSkillRangeEffect = pEffect
    m_fSkillRangeTime = 0.0

def UpdateEffects(self, fElapsed) -> None:
    if m_pEmotionEffect:
        m_fEmotionEffectTime += fElapsed
        if m_fEmotionEffectTime >= MASCOT_EMOTION_EFFECT_TIME:
            GetSobProxy().DeletePLChildEffect(m_pEmotionEffect)
            m_pEmotionEffect = None

    if m_pSkillRangeEffect:
        m_fSkillRangeTime += fElapsed
        if m_fSkillRangeTime >= MASCOT_SKILL_RANGE_TIME:
            GetSceneManager().DeleteEntity(m_pSkillRangeEffect)
            m_pSkillRangeEffect = None

def DeleteEffects(self) -> None:
    if m_pEmotionEffect:
        GetSobProxy().DeletePLChildEffect(m_pEmotionEffect)
        m_pEmotionEffect = None

    if m_pSkillRangeEffect:
        GetSceneManager().DeleteEntity(m_pSkillRangeEffect)
        m_pSkillRangeEffect = None

def UpdateBored(self, fElapsed) -> None:
    # tw: counts only while idle, moving does not start it over
    if m_eState != MASCOT_STATE_IDLE:
        return

    m_fBoredTime += fElapsed
    if m_fBoredTime >= MASCOT_BORED_TIME:
        m_fBoredTime = 0.0
        PlayEmotion(MASCOT_EMOTION_BORED, INVALID_TBLIDX)
