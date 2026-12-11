# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLCENode.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLCENode.h` (296 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSLCENode.h
# Author		: agebreak
# Copyright		: (주)NTL
# Date			: 2008. 7. 16
#
# Desc          : 천하제일 무도회의 관중 연출을 위한 노드

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlCoreDescription import *  # noqa: F403 (it is fine)


CENODE_VER_1 = (RwReal)1
CENODE_VER_1_1 = (RwReal)1.1
CENODE_VER_1_2 = (RwReal)1.2
CENODE_VER_1_2_1 = (RwReal)1.21 ///< 관중 이펙트 연출을 위한 데이터의 버전
CENODE_VER_LASTEST = (RwReal)1.3 ///< 심판 나레이션 추가

CNtlSerializer = object  # forward declaration (python: "what is a forward declaration")
CNtlInstanceEffect = object  # forward declaration (python: "what is a forward declaration")
CNtlPLCharacter = object  # forward declaration (python: "what is a forward declaration")


#/ 천하제일 무도회의 관중 연출을 위한 노드 베이스 클래스
class CNtlSLCENode:
    # public:  (we are all consenting adults here)
    class ECENodeType(IntEnum):  #/ 노드 타입
        E_CE_EFFECT = auto()
        E_CE_SOUND = auto()
        #E_CE_BALLOON,
        E_CE_JUDGE = auto()

        NUM_E_CE = auto()

        INVALID_E_CE = auto()

    self.m_Version: "sVERSTION" = None  #/< 하위 호환성을 위한 버전 정보

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    @abstractmethod
    def Create(self) -> None: ...
    @abstractmethod
    def Destory(self) -> None: ...
    def Update(self, fElapsedTime) -> "RwBool": ...
    def Load(self, s) -> "RwBool": ...
    def Save(self, s) -> "RwBool": ...
    @abstractmethod
    def SetPosition(self, vPos) -> None: ...
    def GetPosition(self) -> "RwV3d":
        return m_vPos
    def GetType(self) -> "RwInt32":
        return m_eType

    def SetName(self, strName) -> None:
        m_strName = strName
    def GetName(self) -> "str":
        return m_strName

    def HandleEvents(self, pMsg) -> None:
        pass

    # protected:  (we are all consenting adults here)
    self.m_eType: "RwInt32" = None  #/< 노드 타입
    self.m_strName: "str" = None  #/< 노드 이름

    self.m_fTotalElapsedTime: "RwReal" = None  #/< 업데이트 타임 비교 변수
    self.m_vPos: "RwV3d" = None  #/< 해당 노드가 생성되는 위치

#/ 관중 이펙트 노드
class CNtlSLCENodeEffect(CNtlSLCENode):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def Create(self) -> None: ...
    def Destory(self) -> None: ...
    def Update(self, fElapsedTime) -> "RwBool": ...
    def Load(self, s) -> "RwBool": ...
    def Save(self, s) -> "RwBool": ...
    def SetPosition(self, vPos) -> None: ...

    def SetEffectName(self, strName) -> None:
        m_strEffectName = strName
    def GetEffectName(self) -> "str":
        return m_strEffectName
    def GetInstanceEffect(self) -> "CNtlInstanceEffect":
        return m_pEffect

    # protected:  (we are all consenting adults here)

    # protected:  (we are all consenting adults here)
    self.m_strEffectName: "str" = None  #/< 사용하는 이펙트의 이름

    self.m_pEffect: "CNtlInstanceEffect" = None  #/< 생성된 이펙트 객체

#/ 사운드 재생 노드
class CNtlSLCENodeSound(CNtlSLCENode):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def Create(self) -> None: ...
    def Destory(self) -> None: ...
    def Update(self, fElapsedTime) -> "RwBool": ...
    def Load(self, s) -> "RwBool": ...
    def Save(self, s) -> "RwBool": ...
    def SetPosition(self, vPos) -> None: ...
    def SetOffsetPos(self, vPos) -> None:
        m_vOffsetPos = vPos
    def GetOffsetPos(self) -> "RwV3d":
        return m_vOffsetPos

    def SetSoundName(self, strName) -> None:
        m_strSoundFileName = strName
    def GetSoundName(self) -> "str":
        return m_strSoundFileName
    def SetChannelGroup(self, byChannelGroup) -> None:
        m_byChannelGroup = byChannelGroup
    def GetChannelGroup(self) -> "RwUInt8":
        return m_byChannelGroup
    def SetSoundLoop(self, bLoop) -> None:
        m_bLoop = bLoop
    def GetSoundLoop(self) -> "RwBool":
        return m_bLoop

    # protected:  (we are all consenting adults here)

    # protected:  (we are all consenting adults here)
    self.m_strSoundFileName: "str" = None
    self.m_byChannelGroup: "RwUInt8" = None
    self.m_bLoop: "RwBool" = None  #/< 사운드 루프 여부
    self.m_vOffsetPos: "RwV3d" = None  #/< 컨트롤러에서 상대적인 오프셋 위치

    self.m_hSoundHandle: "RwUInt32" = None
#
# /// 말풍선 노드
# class CNtlSLCENodeBalloon  : public CNtlSLCENode
# {
# public:
#
#
# public:
# CNtlSLCENodeBalloon();
#
# virtual void    Create();
# virtual void    Destory();
# virtual RwBool  Update(RwReal fElapsedTime);
# virtual RwBool  Load(CNtlSerializer& s);
# virtual RwBool  Save(CNtlSerializer& s);
# virtual void    SetPosition(const RwV3d& vPos);
#
# void            SetBallonRect(RwV3d& vStart, RwV3d& vEnd);                      ///< 말풍선의 영역을 설정한다.
# RwV3d           GetBallonRectStart() {return m_vStartRect;}
# RwV3d           GetBallonRectEnd()   {return m_vEndRect;}
#
# void			  SetInstanceTime(RwReal fInstanceTime)	{m_fInstanceTime = fInstanceTime;}
# RwReal			  GetInstanceTime() {return m_fInstanceTime;}
#
# void			  SetLifeTime(RwReal fLifeTime)	{m_fLifeTime = fLifeTime;}
# RwReal			  GetLifeTime() {return m_fLifeTime;}
#
# void            SetTblIdx(RwUInt32 uiTblIdx) {m_uiTableIdx = uiTblIdx;}
# RwUInt32        GetTblIdx() {return m_uiTableIdx;}
#
# protected:
# void            CreateBalloon();
#
# protected:
# RwV3d               m_vStartRect;                   ///< 말풍선 시작영역
# RwV3d               m_vEndRect;                     ///< 말풍선 끝 영역
# RwReal              m_fInstanceTime;                ///< 말풍선 생성 빈도 (초단위)
# RwReal              m_fLifeTime;                    ///< 생성 시간
# RwUInt32            m_uiTableIdx;
#
# };

CNtlSobNpc = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup NtlSimulation
# \brief   심판 연출 노드
#
# \date 2008-07-28
# \author agebreak

VEC_NARRATION_ID = list
VEC_ANIM_ID = list

class CNtlSLCENodeReferee(CNtlSLCENode):
    # public:  (we are all consenting adults here)
    class eNarrationPlayType(IntEnum):
        NARRATION_PLAY_RANDOM = auto()
        NARRATION_PLAY_SEQUENCE = auto()

    class ERefreeMoveType(IntEnum):
        E_REF_MOVE_STOP = auto()
        E_REF_MOVE_EDGE = auto()
        E_REF_MOVE_TARGET = auto()

    class EAnimPlayType(IntEnum):
        ANIM_PLAY_TYPE_RANDOM = auto()
        ANIM_PLAY_TYPE_SEQUENCE = auto()
        ANIM_PLAY_TYPE_LOOP = auto()

    @dataclass  # was a struct
    class sNarrationInfo:
        self.ePlayType: "eNarrationPlayType" = None
        self.fElapsed: "RwReal" = None
        self.fRemainTime: "RwReal" = None
        self.byCurNarrationIndex: "RwUInt8" = None

        self.vecNarrationID: "VEC_NARRATION_ID" = None

    @dataclass  # was a struct
    class sMoveInfo:
        self.eMoveType: "ERefreeMoveType" = None
        self.eAnimPlayType: "EAnimPlayType" = None
        self.bAnimStart: "RwBool" = None
        self.v3RefreePos: "RwV3d" = None
        self.vTargetPos: "RwV3d" = None  #/< 이동할 타겟 위치
        self.vOrisinalPos: "RwV3d" = None
        self.fDelayTime: "RwReal" = None
        self.fMoveSpeed: "RwReal" = None
        self.fAngleY: "RwReal" = None

        self.vecAnimID: "VEC_ANIM_ID" = None
        self.itCurAnimID: "VEC_ANIM_ID.iterator" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def Create(self) -> None: ...
    def Destory(self) -> None: ...
    def Update(self, fElapsedTime) -> "RwBool": ...
    def Load(self, s) -> "RwBool": ...
    def Save(self, s) -> "RwBool": ...
    def SetPosition(self, vPos) -> None:
        pass

    def SetRefreePosition(self, vPos) -> None: ...
    def GetRefreePosition(self) -> "RwV3d":
        return m_MoveInfo.v3RefreePos

    def SetNarrationPlayType(self, byNarrationPlayType) -> None: ...
    def GetNarrationPlayType(self) -> "RwUInt8":
        return m_NarrationInfo.ePlayType

    def AppendNarrationIndex(self, uiNarrationIndex) -> None: ...
    def GetCurNarrationIndex(self) -> "RwInt32": ...
    def RemoveNarrationIndex(self, uiNarrationIndex) -> None: ...
    def RemoveAllNarrationIndex(self) -> None: ...
    def GetNarrationList(self) -> "VEC_NARRATION_ID":
        return m_NarrationInfo.vecNarrationID

    def SetAngleY(self, fAngleY) -> None: ...
    def GetAngleY(self) -> "RwReal":
        return m_MoveInfo.fAngleY

    def SetAnimPlayType(self, byAnimType) -> None: ...
    def GetAnimPlayType(self) -> "RwUInt8":
        return m_MoveInfo.eAnimPlayType

    def AppendAnimId(self, uiAnimID) -> None: ...
    def GetCurAnimId(self) -> "RwInt32": ...
    def RemoveAnimId(self, uiAnimID) -> None: ...
    def RemoveAllAnimId(self) -> None: ...
    def GetAnimList(self) -> "VEC_ANIM_ID":
        return m_MoveInfo.vecAnimID
    def IsExistAnimId(self, uiAnimID) -> "RwBool": ...

    def SetMoveType(self, eType) -> None: ...
    def GetMoveType(self) -> "ERefreeMoveType":
        return m_MoveInfo.eMoveType

    def SetMoveSpeed(self, fSpeed) -> None:
        m_MoveInfo.fMoveSpeed = fSpeed
    def GetMoveSpeed(self) -> "RwReal":
        return m_MoveInfo.fMoveSpeed

    def SetTargetPos(self, vPos) -> None:
        m_MoveInfo.vTargetPos = vPos
    def GetTargetPos(self) -> "RwV3d":
        return m_MoveInfo.vTargetPos

    def IsPlay(self) -> "RwBool":
        return m_MoveInfo.bAnimStart

    def HandleEvents(self, pMsg) -> None: ...

    # protected:  (we are all consenting adults here)
    def UpdateMove(self, fElapsedTime, eType) -> None: ...
    def UpdateNarration(self, fElapsedTime) -> None: ...

    def SetNextNarration(self) -> None: ...
    def SetNextAnim(self) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    self.m_NarrationInfo: "sNarrationInfo" = None
    self.m_MoveInfo: "sMoveInfo" = None

    # protected:  (we are all consenting adults here)
    self.m_pRefreeActor: "CNtlSobNpc" = None  #/< 심판 Actor 객체 포인터
