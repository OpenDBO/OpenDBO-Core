# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWeatherDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWeatherDefine.h` (226 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

dPL_WEATHER_MAX_COUNT = 5
dPL_WEATHER_CHAR_BUFFER_SMALL = 64
dPL_WEATHER_CHAR_BUFFER_MIDDLE = 128
dPL_WEATHER_CHAR_BUFFER_LARGE = 256

dPL_WEATHER_COLLISION_EFFECT_WATER = "_WATER"

dPL_WEATHER_RANDOM = lambda R: NtlRandomNumber(-(R), (R))

class EPLWEATHER_FADE_STATE(IntEnum):
    EPLWEATHER_FADE_NONE = 0
    EPLWEATHER_FADE_OUT = auto()
    EPLWEATHER_FADE_IN = auto()
    EPLWEATHER_FADE_OUT_DONE = auto()
    EPLWEATHER_FADE_IN_DONE = auto()

class EPLWEATHER_UPDATE_FLAG(IntEnum):
    EPLWEATHER_UPDATE_MATRIX = 0x00000001
    EPLWEATHER_UPDATE_COLOR = 0x00000002

class EPLWEATHER_EMITTER_PLACE_TYPE(IntEnum):
    EPLWEATHER_EMITTER_PLACE_CAMERA_POS = auto()
    EPLWEATHER_EMITTER_PLACE_CAMERA_AT = auto()

class EPLWEATHER_PARTICLE_MOTION_TYPE(IntEnum):
    EPLWEATHER_PARTICLE_MOTION_STATIC = auto()
    EPLWEATHER_PARTICLE_MOTION_TSNAP = auto()
    EPLWEATHER_PARTICLE_MOTION_LINE = auto()
    EPLWEATHER_PARTICLE_MOTION_SPLINE = auto()

class EPLWEATHER_PARTICLE_BILLBOARD_TYPE(IntEnum):
    EPLWEATHER_PARTICLE_BILLBOARD_N = auto()
    EPLWEATHER_PARTICLE_BILLBOARD_Y = auto()

class EPLWEATHER_PARTICLE_BLENDING_TYPE(IntEnum):
    EPLWEATHER_PARTICLE_BLENDING_N = auto()
    EPLWEATHER_PARTICLE_BLENDING_Y = auto()

class EPLWEATHER_PARTICLE_COLLISION_FLAG(IntEnum):
    EPLWEATHER_PARTICLE_COLLISION_NONE = 0x00000000
    EPLWEATHER_PARTICLE_COLLISION_WATER = 0x00000001
    EPLWEATHER_PARTICLE_COLLISION_TERRAIN = 0x00000002
    EPLWEATHER_PARTICLE_COLLISION_OBJECT = 0x00000004
    EPLWEATHER_PARTICLE_COLLISION_DESTORY = 0x10000000
    EPLWEATHER_PARTICLE_COLLISION_COMPLETE = 0x20000000

class EPLWEATHER_PARTICLE_USE_FLAG(IntEnum):
    EPLWEATHER_PARTICLE_USE_NONE = 0x00000000

    EPLWEATHER_PARTICLE_USE_EFFECT_CREATE = 0x00000001
    EPLWEATHER_PARTICLE_USE_EFFECT_DESTROY = 0x00000002
    EPLWEATHER_PARTICLE_USE_EFFECT_COLLISION = 0x00000004
    EPLWEATHER_PARTICLE_USE_EFFECT_COLLISION_WATER = 0x00000008

    # 	EPLWEATHER_PARTICLE_USE_SOUND_CREATE	= 0x00000010,
    # 	EPLWEATHER_PARTICLE_USE_SOUND_DESTROY	= 0x00000020,
    # 	EPLWEATHER_PARTICLE_USE_SOUND_COLLISION	= 0x00000040,

    EPLWEATHER_PARTICLE_USE_SOUND_PARTICLE = 0x00000100
    EPLWEATHER_PARTICLE_USE_SOUND_GLOBAL = 0x00000200

class EPLWEATHER_PARTICLE_RENDER_STATE_FLAG(IntEnum):
    EPLWEATHER_PARTICLE_RENDER_STATE_NONE = 0x00000000
    EPLWEATHER_PARTICLE_RENDER_STATE_FOG = 0x00000001
    EPLWEATHER_PARTICLE_RENDER_STATE_LIGHT = 0x00000002
    EPLWEATHER_PARTICLE_RENDER_STATE_ZTEST = 0x00000004

class EPLWATHER_PARTICLE_EVENT_TYPE(IntEnum):
    EPLWATHER_PARTICLE_EVENT_NONE = auto()
    EPLWATHER_PARTICLE_EVENT_LIGHTNING = auto()
    EPLWATHER_PARTICLE_EVENT_LIGHTNING2 = auto()

@dataclass  # was a struct
class SPLWeatherEmitter:
    self.strName: "str" = None  # World Editor에서 표시되는 이름.

    self.eEmitterPlaceType: "RwUInt32" = None  # EPLWEATHER_EMITTER_PLACE_TYPE
    self.vEmitterPos: "RwV3d" = None
    self.vEmitterSize: "RwV3d" = None
    self.fEmitterRadius: "RwReal" = None

    self.strParticleTextureName: "str" = None
    self.vParticleSize: "RwV2d" = None
    self.vParticleHalfSize: "RwV2d" = None
    self.fParticleRadius: "RwReal" = None

    self.eParticleMotionType: "RwUInt32" = None  # EPLWEATHER_PARTICLE_MOTION_TYPE
    self.vParticleMotionDir: "RwV3d" = None
    self.fParticleMotionVel: "RwReal" = None

    self.clrParticleStart: "RwRGBA" = None
    self.clrParticleCenter: "RwRGBA" = None
    self.clrParticleEnd: "RwRGBA" = None
    self.fParticleSColorTime: "RwReal" = None
    self.fParticleCColorTime: "RwReal" = None
    self.fParticleEColorTime: "RwReal" = None

    self.fParticleCreateTime: "RwReal" = None
    self.fParticleCreateTimeGap: "RwReal" = None
    self.iParticleCreateNum: "RwInt32" = None
    self.iParticleCreateNumGap: "RwInt32" = None
    self.iParticleCreateMax: "RwInt32" = None
    self.iParticleRenderMax: "RwInt32" = None

    self.fParticleCreateTerrainDist: "RwReal" = None

    self.eParticleUseFlag: "RwUInt32" = None  # EPLWEATHER_PARTICLE_USE_FLAG

    self.vecParticleCreateEffect: "list" = None
    #std::string						strParticleCreateEffect;
    #char								acParticleCreateSound[dPL_WEATHER_CHAR_BUFFER_SMALL];

    self.strParticleDestroyEffect: "str" = None
    #char								acParticleDestroySound[dPL_WEATHER_CHAR_BUFFER_SMALL];

    self.strParticleCollisionEffect: "str" = None
    self.strParticleCollisionEffectWater: "str" = None
    #char								acParticleCollisionSound[dPL_WEATHER_CHAR_BUFFER_SMALL];

    self.fParticleLifeTime: "RwReal" = None

    self.eParticleCollisionFlag: "RwUInt32" = None  # EPLWEATHER_PARTICLE_COLLISION_TYPE
    self.eParticleCreateEventType: "RwUInt32" = None

    self.fParticleFrustumLengthSquared: "RwReal" = None
    self.fParticleFrustumFast: "RwReal" = None  # 보이지 않는 파티클에 대한 업데이트 가중치


    self.eParticleBillboardType: "RwUInt32" = None  # EPLWEATHER_PARTICLE_BILLBOARD_TYPE
    self.vParticleBillboard: "RwV3d" = None

    self.eParticleBlendingType: "RwUInt32" = None  # EPLWEATHER_PARTICLE_BLENDING_TYPE

    self.fParticleSplinePower: "RwReal" = None
    self.fParticleSplineTime: "RwReal" = None

    self.eParticleRenderStateFlag: "RwUInt32" = None  # EPLWEATHER_PARTICLE_RENDER_STATE_FLAG

    self.fEffectFrustumLengthSquared: "RwReal" = None


    PAIR_SOUND = std.pair<RwInt32, str>
    VEC_SOUND = list
    VEC_SOUND_IT = VEC_SOUND.iterator


    self.strGlobalSound: "str" = None
    self.vecParticleSound: "VEC_SOUND" = None
    self.fParticleSoundTime: "RwReal" = None

    self.fCollisionLineScale: "RwReal" = None

@dataclass  # was a struct
class SPLWeatherParticle:
    # Time Data
    self.fTimeCur: "RwReal" = None
    self.fTimeEnd: "RwReal" = None
    self.fTimeDelta: "RwReal" = None

    self.fTimeMoveCur: "RwReal" = None  # TSnap 이나 Spline에서 사용할 임시 시간값.
    self.fTimeMoveEnd: "RwReal" = None

    # Collision Data
    self.eCollisionFlag: "RwInt32" = None
    self.fCollisionDelta: "RwReal" = None
    self.vCollisionPoint: "RwV3d" = None

    # Pos Data
    self.fSplinePower: "RwReal" = None
    self.vPosCtrl: "RwV3d" = None
    self.vPosPrev: "RwV3d" = None
    self.vPosNext: "RwV3d" = None
    self.vPos: "RwV3d" = None
    self.vVel: "RwV3d" = None

    # Mat Data
    self.mat: "RwMatrix" = None

    # Color Data
    self.clr = [None] * 4  # was RwRGBA[4]

    # Frustom Data
    self.vDist2d: "RwV2d" = None
    self.fDist2dSquared: "RwReal" = None

    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, p) -> None: ...

PARTICLE_LIST = list
PARTICLE_LIST_IT = PARTICLE_LIST.iterator

class CNtlPLWeatherParticleFreeList:
    self.m_pFreeList: "RwFreeList" = None

    # public:  (we are all consenting adults here)
    def AllocFreeList(self) -> "RwBool": ...
    def DeAllocFreeList(self) -> None: ...
    def Alloc(self) -> None: ...
    def Free(self, p) -> None: ...
