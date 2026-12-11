# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundDefines.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundDefines.h` (202 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import string  # surely this is on PyPI

# sound
from fmod.fmod import *  # noqa: F403 (it is fine)
from fmod.fmod_common import *  # noqa: F403 (it is fine)

##define SOUND_DEBUG_LOG						///< 디버그용 사운드 관련 로그 남기기

CNtlSoundDSP = object  # forward declaration (python: "what is a forward declaration")


# 占신몌옙 ////////////////////////////////////////////////////////////////////////////
MIN_DISTANCE_BETWEEN_MINMAX = 1. ///< 占쏙옙占쏙옙 占쏙옙占쏙옙 占쌍댐옙 占신몌옙占쏙옙 占쌍쇽옙 占신몌옙占쏙옙占쏙옙 占썩본占쏙옙占쏙옙占쏙옙 占쏙옙 커占쏙옙占싹댐옙 占썩본占쏙옙치


# 占시곤옙 ////////////////////////////////////////////////////////////////////////////
SOUND_FADEINOUT_INTERVAL_TIME = 100 ///< Fade In/Out 占시울옙 占쏙옙占쏙옙占쏙옙 占쏙옙화占쏙옙 占쌍댐옙 占시곤옙 (占쏙옙占쏙옙 :milisecond)
DELAY_EFFECT_SOUND_TIME = 500 ///< ���� �̸��� ����Ʈ ���尣 �÷��� ���� �ð�

dBGM_FADE_OUT_TIME = 2000 ///< 배경음이 사라지거나 교체될 때의 fade out 시간


# 占쏙옙占쏙옙 占쌘듸옙 ////////////////////////////////////////////////////////////////////////////
INVALID_SOUND_HANDLE = 0xffffffff


# 채占쏙옙 占쏙옙占쏙옙 //////////////////////////////////////////////////////////////////////////
MAX_FMOD_CHANNELS = 4093 ///< Maximum channel (hardware + software) supported by FMOD
MAX_DBO_CHANNELS = 2048 ///< Number of channels used in Dbo (increased for x64)
MAX_EFFECT_CHANNELS = 128 ///< The number of all channels of the effect that can be played at maximum


# 占쏙옙치 占쏙옙占쏙옙 //////////////////////////////////////////////////////////////////////////
dNTLSOUND_VOLUME_DEFAULT = 1.0
dNTLSOUND_VOLUME_BACKGROUND_MAX = 0.5
dNTLSOUND_VOLUME_EVENT_MAX = 0.7

dNTLSOUND_PITCH_DEFAULT = 1.0
dNTLSOUND_PITCH_MINIMUM = 0.0
dNTLSOUND_PITCH_MAXIMUM = 10.0

# etc
NTL_SOUND_MEMORY_POOL = 10
MAX_SOUND_DUPLICATION = 3 ///< The maximum number of times a sound of the same name can be played simultaneously

d2D_SOUND_MODE = (FMOD_2D)
d3D_SOUND_MODE = (FMOD_3D | FMOD_3D_LINEARROLLOFF | FMOD_3D_WORLDRELATIVE)



SOUND_HANDLE = unsigned int


class eSoundResourceType(IntEnum):
    SRT_CHANNEL = auto()
    SRT_CHANNEL_GROUP = auto()

class eFMODPlayType(IntEnum):
    FMODPLAYTYPE_3DMODE = auto()  #/< 3D 기본 사운드 모드
    FMODPLAYTYPE_3D_TOOLMODE = auto()  #/< 3D Tool 사운드 모드

    FMODPLAYTYPE_NUM = auto()

class eSoundPlayState(IntEnum):
    SPS_NONE = auto()  #/< 占쏙옙占쌍곤옙 占쏙옙占쏙옙占신놂옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙
    SPS_PLAYING = auto()  #/< 占쏙옙占쏙옙占쏙옙
    SPS_PLAY_FADE_IN = auto()  #/< Fade in 占쏙옙占싱댐옙
    SPS_PLAY_FADE_OUT = auto()  #/< Fade Out 占쏙옙占싱댐옙
    SPS_SLEEP = auto()  #/< 占쏙옙占쌍곤옙 占쏙옙占쏙옙占실억옙 占쏙옙占쏙옙占쏙옙占싱댐옙

class eChannelGroupType(IntEnum):
    CHANNEL_GROUP_FIRST = 0

    CHANNEL_GROUP_UI_SOUND = CHANNEL_GROUP_FIRST  #/< UI 효占쏙옙占쏙옙
    CHANNEL_GROUP_JINGLE_MUSIC = auto()  #/< (占싱븝옙트 占쌩삼옙占쏙옙)占쏙옙占쏙옙트 획占쏙옙, 占쏙옙占쏙옙트 占싹뤄옙 占쏙옙占쏙옙 짧占쏙옙 占쏙옙占쏙옙
    CHANNEL_GROUP_FLASH_MUSIC = auto()  #/< 플래쉬 배경음
    CHANNEL_GROUP_BGM = auto()  #/< DBO 메인 배경음악
    CHANNEL_GROUP_AVATAR_VOICE_SOUND = auto()  #/< 占싣뱄옙타占쏙옙 占쏙옙占쏙옙
    CHANNEL_GROUP_AVATAR_EFFECT_SOUND = auto()  #/< 占싣뱄옙타占쏙옙 占쏙옙占쏙옙트 占쏙옙占쏙옙
    CHANNEL_GROUP_VOICE_SOUND = auto()  #/< 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙
    CHANNEL_GROUP_EFFECT_SOUND = auto()  #/< 占쏙옙占쏙옙트 占쏙옙占쏙옙
    CHANNEL_GROUP_OBJECT_MUSIC = auto()  #/< 占쏙옙占쏙옙占쏙옙트 占쏙옙占쏙옙, 占쌘듸옙占쏙옙 占쌀몌옙 占쏙옙(占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占쌀몌옙占쏙옙 占쏙옙占쏙옙 占쌍억옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쌕억옙占쏙옙)
    CHANNEL_GROUP_AMBIENT_MUSIC = auto()  #/< 占쏙옙占쏙옙 환占쏙옙 占쏙옙占쏙옙(占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙)
    CHANNEL_GROUP_WEATHER_EFFECT_SOUND = auto()  #/< ����ȿ����(���� ���� ���尡 ��� �÷��� �ȴ�)
    CHANNEL_GROUP_WEATHER_MUSIC = auto()  #/< 占쏙옙占쏙옙占쏙옙占쏙옙(占쏙옙占실뤄옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쌥븝옙占쏙옙 占싫댐옙)
    CHANNEL_GROUP_JINGLE_MUSIC_WITHOUT_FADE = auto()  #/< CHANNEL_GROUP_JINGLE_MUSIC 占쏙옙 占쏙옙占쏙옙占쏙옙 BGM占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙치占쏙옙 占십는댐옙

    NUM_CHANNEL_GROUP = auto()

    INVALID_CHANNEL_GROUP = auto()

class eBGMType(IntEnum):
    BGM_TYPE_SHARE_THEME = auto()  #/< DBO Common Theme
    BGM_TYPE_LOCAL_THEME = auto()  #/< Local theme song
    BGM_TYPE_MAIN_THEME = auto()  #/< 占쏙옙 占쏙옙占쌈억옙占쏙옙 占싣댐옙 占쏙옙占쏙옙占쏙옙 占시뤄옙占쏙옙 占실댐옙 BGM
    BGM_TYPE_RANGE = auto()  #/< 占쏙옙占쏙옙 占쏙옙占쏙옙 占싫울옙占쏙옙 占시뤄옙占싱되댐옙 BGM
    BGM_TYPE_PVP = auto()  #/< 占시뤄옙占싱억옙 1:1 占쏙옙占쏙옙 占쌓몌옙占쏙옙
    BGM_TYPE_RANKBATTLE_BATTLE = auto()  #/< 占쏙옙크占쏙옙틀
    BGM_TYPE_THEME_BGM = auto()  #/< THEME BGM
    BGM_TYPE_SERVER_PLAYED = auto()  #/< 占쏙옙占쏙옙占쏙옙 占쏙옙청占쏙옙占쏙옙 Play占싹댐옙 BGM
    BGM_TYPE_CINEMATIC = auto()  #/< 占시네몌옙틱 BGM
    BGM_TYPE_WAIT = auto()

    NUM_BGM_TYPE = auto()

    INVALID_BGM_TYPE = auto()

class eFadeInOutType(IntEnum):
    FADE_IN = auto()  #/< Fade In 占쏙옙占쏙옙
    FADE_OUT = auto()  #/< Fade Out 占쏙옙占쏙옙

class eStoreResult(IntEnum):
    STORE_READY_TO_PLAY = auto()  #/< 占쌕뤄옙 占시뤄옙占쏙옙 占싼댐옙
    STORE_LIST = auto()  #/< 占쏙옙占쏙옙트占쏙옙占쏙옙占싸몌옙 占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙
    STORE_FAIL = auto()  #/< 占쏙옙占쏙옙 占쏙옙占쏙옙

@dataclass  # was a struct
class sNtlVolume:
    #/< 占쏙옙占쏙옙 : 0.0f ~ 1.0f
    self.fMainVolume: "float" = None
    self.fFadeVolume: "float" = None
    self.fWhenMoviePlayVolume: "float" = None  #/< 占쏙옙占쏙옙占쏙옙占쏙옙 占시뤄옙占쏙옙 占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙

    def __init__(self):
        super().__init__()  # was a C++ initializer list: fMainVolume(1.f)
        ,fFadeVolume(1.)
    ,fWhenMoviePlayVolume(1.)

@dataclass  # was a struct
class sNtlPitch:
    self.fMainPitch: "float" = None  #/< 占쏙옙占쏙옙 : 0.0f ~ 10.f( default : 1.f )
    self.fPitchRate: "float" = None  #/< 占쏙옙占쏙옙 : 占쏙옙占쏙옙 占쏙옙占쏙옙
    self.fSlowMotionPitchRate: "float" = None  #/< 占쏙옙占쏙옙 : 占쏙옙占쏙옙 占쏙옙占쏙옙

    def __init__(self, f):
        pass

@dataclass  # was a struct
class sNtlMinMax:
    float fMin, fMax

    def __init__(self, MIN_DISTANCE_BETWEEN_MINMAX):
        pass

@dataclass  # was a struct
class sNtlSoundPlayParameta:
    # for 2D
    self.hHandle: "SOUND_HANDLE" = None  #/< Returns the handle of the created Channel.
    self.iChannelGroup: "int" = None
    self.pcFileName: "char" = None

    # extra parameta
    self.eBGM_Type: "eBGMType" = None
    self.bBGMReplay: "bool" = None
    self.bLoop: "bool" = None
    self.fVolume: "float" = None  #/< 0.0 ~ 1.f
    self.fPitch: "float" = None  #/< 0.0 ~ 10.0f

    # for 3D
    self.fXPos: "float" = None
    self.fYPos: "float" = None
    self.fZPos: "float" = None
    self.fMinDistance: "float" = None  #/< Minimum distance at which volume is maximized
    self.fMaxDistance: "float" = None  #/< Maximum distance at which volume is minimum

    def __init__(self):
        super().__init__()  # was a C++ initializer list: hHandle(INVALID_SOUND_HANDLE)
        ,iChannelGroup(INVALID_CHANNEL_GROUP)
    ,pcFileName(None)
    ,eBGM_Type(BGM_TYPE_LOCAL_THEME)
    ,fXPos(0.)
    ,fYPos(0.)
    ,fZPos(0.)
    ,bBGMReplay(False)
    ,bLoop(False)
    ,fVolume(dNTLSOUND_VOLUME_DEFAULT)
    ,fMinDistance(10.)
    ,fMaxDistance(50.)
    ,fPitch(dNTLSOUND_PITCH_DEFAULT)

# Convert FMOD's left-hand coordinate system to the renderer's coordinate system
dCONVERT_COORDINATE_X = lambda fX: (-1. * fX)
