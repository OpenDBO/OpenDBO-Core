# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlEffectDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlEffectDefine.h` (511 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401




# #ifndef _NTLEFFECT_DEFINE_  (preprocessor? i barely know her)
_NTLEFFECT_DEFINE_ = True

from NtlSoundDefines import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

import string  # surely this is on PyPI

CNtlInstanceEffect = object  # forward declaration (python: "what is a forward declaration")


EFFECT_FILE_EXE = "eff"
EFFECT_FILE_HEADER = "effect"
EFFECT_FILE_VERSION = 104

VEC_X = [ 1., 0., 0. ]
VEC_Y = [ 0., 1., 0. ]
VEC_Z = [ 0., 0., 1. ]

RGBA_BASE = [ 255, 255, 255, 255 ]

NTLPRTSTD_SRAND_MAX = 0xFFFFFFFF
NTLPRTSTD_SRAND_IMAX = ((RwReal) 1.0 / NTLPRTSTD_SRAND_MAX)

NTLPRTSTD_SRAND = lambda _seed: ((_seed) = ((_seed) * 196314165 + 907633515))
NTLPRTSTD_RSRAND = lambda _seed: ((((_seed) * NTLPRTSTD_SRAND_IMAX) * (RwReal) 2.0) - (RwReal) 1.0)

EFFECT_NAME_TRACE = "TraceEffect"
EFFECT_NAME_GRADE = "GradeEffect"

# Blur Effect 설정
EFFECT_BLUR_TEXTURE_WIDTH = 512
EFFECT_BLUR_TEXTURE_HEIGHT = 384

EFFECT_BLUR_ALPHA = 100 ///< Blur Alpha 값 (0 ~ 255)


# Predefined flags in renderware.
# Custom flags should use the following flags except for the following flags.
#
# #define rpPRTSTDEMITTERDATAFLAGSTANDARD                     0x00000001
# #define rpPRTSTDEMITTERDATAFLAGPRTCOLOR                     0x00000002
# #define rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS                 0x00000004
# #define rpPRTSTDEMITTERDATAFLAGPRT2DROTATE                  0x00000008
# #define rpPRTSTDEMITTERDATAFLAGPRTSIZE                      0x00000010
# #define rpPRTSTDEMITTERDATAFLAGPTANK                        0x00000020
# #define rpPRTSTDEMITTERDATAFLAGPRTMATRIX                    0x00000040
#
# #define rpPRTADVEMITTERDATAFLAGPRTEMITTER                   0x00000100
# #define rpPRTADVEMITTERDATAFLAGMULTICOLOR                   0x00000200
# #define rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS               0x00000400
# #define rpPRTADVEMITTERDATAFLAGMULTITEXCOORDSSTEP           0x00000800
# #define rpPRTADVEMITTERDATAFLAGMULTISIZE                    0x00001000
#
# #define rpPRTADVEMITTERDATAFLAGPOINTLIST                    0x00010000
# #define rpPRTADVEMITTERDATAFLAGCIRCLE                       0x00020000
# #define rpPRTADVEMITTERDATAFLAGSPHERE                       0x00030000
#

# 사용자 정의 Flag
rpPRTSTDEMITTERDATAFLAGPRTORBITPOINT = 0x00000080

rpPRTADVEMITTERDATAFLAGMULTIROTATE = 0x00002000
rpPRTSTDEMITTERDATAFLAGTRAIL = 0x00004000 ///< Trail Action 플래그
rpPRTSTDEMITTERDATAFLAGUVANIM = 0x00008000 ///< UV Anim 플래그 (Decal에서 사용)

rpPRTADVEMITTERDATAFLAGMULTITEXTURES = 0x01000000
rpPRTSTDEMITTERDATAFLAGPRTHURRICANE = 0x02000000
rpPRTSTDEMITTERDATAFLAGPRTFADEOUT = 0x04000000

rpPRTADVEMITTERDATAFLAGSPLINEPATH = 0x10000000
rpPRTSTDEMITTERDATAFLAGPRTFINISH = 0x40000000

# 파티클 전용 정의 Flag
NTLrpPRTADVEMITTERDATAFLAGFOLLOW = 0x80000000 ///< 생성 위치를 따라다니는 파티클 플래그
NTLrpPRTSTDEMITTERDATAFLAGPRTYBILLBOARD = 0x00100000 ///< 파티클의 Y빌보드 플래그
NTLrpPRTSTDEMITTERDATAFLAGPRTXBILLBOARD = 0x00200000 ///< 파티클의 X빌보드 플래그
NTLrpPRTSTDEMITTERDATAFLAGPRTZBILLBOARD = 0x00400000 ///< 파티클의 Z빌보드 플래그
NTLrpPRTSTDEMITTERDATAFLAGPRTZWRITE = 0x00800000 ///< 파티클에서 Z Write 유무 플래그

# 포스트 이펙트 전용 Flag
NTLrpPRTSTDEMITTERDATAFLAGPRTCENTERFIX = 0x08000000 ///< 파티클에서 Z Write 유무 플래그

# Fade In/Out시 사용되는 플래그
class EFadeStatus(IntEnum):
    FADE_STATUS_IN = auto()
    FADE_STATUS_ING = auto()
    FADE_STATUS_OUT = auto()
    FADE_STATUS_OUT_ING = auto()
    FADE_STATUS_IN_ING = auto()

@dataclass  # was a struct
class SNtlPrtStdEmitterPrtOrbitPoint:
    self.point: "RwV3d" = None

@dataclass  # was a struct
class SNtlPrtEmitterSplinePath:
    self.strName = [None] * MAX_PATH  # was RwChar[MAX_PATH]

    self.loop: "RwBool" = None
    self.useRotate: "RwBool" = None

    self.vPosition: "RwV3d" = None
    self.vRotate: "RwV3d" = None

    self.rwUnknown: "RwReal" = None

@dataclass  # was a struct
class SNtlPrtStdEmitterPrtSize:
    RwV3d prtStartSize,
    prtStartSizeBias
    RwV3d prtEndSize,
    prtEndSizeBias

    self.rwUnknown: "RwReal" = None

@dataclass  # was a struct
class SNtlPrtStdEmitterPrtRotate:
    RwV3d prtStartRotate,
    prtStartRotateBias
    RwV3d prtEndRotate,
    prtEndRotateBias

    def __init__(self):
        ZeroMemory(prtStartRotate, len(RwV3d))
        ZeroMemory(prtStartRotateBias, len(RwV3d))
        ZeroMemory(prtEndRotate, len(RwV3d))
        ZeroMemory(prtEndRotateBias, len(RwV3d))

@dataclass  # was a struct
class SNtlAdvEmtPrtSizeItem:
    self.time: "RwReal" = None
    /**<Time.*/
    self.timeBias: "RwReal" = None
    /**<Time bias.*/
    self.midSize: "RwV3d" = None
    /**<Size.*/
    self.midSizeBias: "RwV3d" = None
    /**<Size bias.*/
@dataclass  # was a struct
class SNtlAdvMultiSizeEmitter:
    self.numSize: "RwUInt32" = None
    self.list: "SNtlAdvEmtPrtSizeItem" = None

@dataclass  # was a struct
class SNtlAdvEmtPrtRotateItem:
    self.time: "RwReal" = None
    /**<Time.*/
    self.timeBias: "RwReal" = None
    /**<Time bias.*/
    self.midRotate: "RwV3d" = None
    /**<Size.*/
    self.midRotateBias: "RwV3d" = None
    /**<Size bias.*/
@dataclass  # was a struct
class SNtlAdvMultiRotateEmitter:
    self.numRotate: "RwUInt32" = None
    self.list: "SNtlAdvEmtPrtRotateItem" = None

    def __init__(self):
        def numRotate(self):
            pass  # TODO(snake): port the rest of this



@dataclass  # was a struct
class SNtlPrtStdEmitterPrtHurricane:
    self.fSpeed: "RwReal" = None
    self.radius: "RwReal" = None
    self.revolutionCount: "RwReal" = None
    self.revolutionAngle: "RwReal" = None

@dataclass  # was a struct
class SNtlPrtStdEmitterPrtFadeOut:
    self.time: "RwReal" = None
    self.follow: "RwBool" = None
    self.strFollowSystem = [None] * MAX_PATH  # was RwChar[MAX_PATH]

#/ UV Animation 관련 프로퍼티 구조체 (Decal에서 사용한다)
@dataclass  # was a struct
class SNtlPrtStdEmitterPrtUVAnim:
    self.vDir: "RwV3d" = None  #/< UV Anim방향 (X, Z 값을 사용)
    self.fVelocity: "RwReal" = None  #/< UV Anim 속도
    self.fMaxOffset: "RwReal" = None  #/< Max Offset 값 (이 값을 설정하면 Offset 까지 왕복하는 UV Anim이 된다)

    def __init__(self):
        vDir.x = 1.0
        vDir.y = vDir.z = 0.0
        fVelocity = 0.0
        fMaxOffset = 0.0

@dataclass  # was a struct
class RpPrtAdvEmtPrtTextureItem:
    self.time: "RwReal" = None
    self.timeBias: "RwReal" = None

    self.strTexture: "str" = None

@dataclass  # was a struct
class RpPrtAdvEmtPrtMultiTextures:
    self.time: "RwReal" = None
    self.bLoop: "RwBool" = None
    self.numTextures: "RwUInt32" = None
    self.list: "RpPrtAdvEmtPrtTextureItem" = None

@dataclass  # was a struct
class SNtlPostEffectEmitterStandard:
    self.bDrawFullScreen: "RwBool" = None
    self.nLoopCount: "RwInt32" = None
    self.nVertexCount: "RwInt32" = None  #/< Post Effect의 Vertex 개수
    self.fRadius: "RwReal" = None  #/< 반지름 (길이)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: nVertexCount(16), nLoopCount(1), bDrawFullScreen(FALSE), fRadius(512.0f)

@dataclass  # was a struct
class SNtlMeshEmitterStandard:
    self.prtSize: "RwV3d" = None
    self.prtColor: "RwRGBA" = None
    self.prtRotate: "RwV3d" = None
    self.bWriteEnable: "RwBool" = None

    def __init__(self):
        prtSize = ZeroAxis
        ZeroMemory(prtColor, len(RwRGBA))
        prtRotate = ZeroAxis
        bWriteEnable = False

@dataclass  # was a struct
class SNtlBeamEmitterStandard:
    self.fSpeed: "RwReal" = None
    self.prtSize: "RwV3d" = None
    self.prtColor: "RwRGBA" = None

    self.strHeadSystem = [None] * MAX_PATH  # was RwChar[MAX_PATH]

@dataclass  # was a struct
class SNtlLightningEmitterStandard:
    self.prtColor: "RwRGBA" = None
    self.prtSize: "RwV3d" = None  # X = start width, Y = end width, Z = center width

    self.fAmp: "RwReal" = None
    self.fRough: "RwReal" = None

    self.fUpdateTime: "RwReal" = None

#/ Decal System의 정보를 가지고 있는 구조체
@dataclass  # was a struct
class SNtlDecalEmitterStandard_Old:
    self.eWrapType: "RwTextureAddressMode" = None  #/< Texture의 Wrap Type
    self.fVisibleDistance: "RwReal" = None  #/< Decal Effect가 보이는 시야 거리
    self.vSize: "RwV3d" = None  #/< Decal의 Size
    self.fScale: "RwReal" = None  #/< Decal Effect의 Scale값

    def __init__(self):
        super().__init__()  # was a C++ initializer list: eWrapType(rwTEXTUREADDRESSCLAMP), fVisibleDistance(40.0f),
        def fScale(self, f):
            vSize.x = vSize.y = vSize.z = 1.0

#/ Y Offset 값을 추가한 데이터 (스크립트 버전 8에 추가)
@dataclass  # was a struct
class SNtlDecalEmitterStandard:
    self.eWrapType: "RwTextureAddressMode" = None  #/< Texture의 Wrap Type
    self.fVisibleDistance: "RwReal" = None  #/< Decal Effect가 보이는 시야 거리
    self.vSize: "RwV3d" = None  #/< Decal의 Size
    self.fScale: "RwReal" = None  #/< Decal Effect의 Scale값
    self.fYOffset: "RwReal" = None  #/< Y Offset
    self.color: "RwRGBA" = None  #/< 기본 컬러값

    def __init__(self):
        super().__init__()  # was a C++ initializer list: eWrapType(rwTEXTUREADDRESSCLAMP), fVisibleDistance(40.0f),
        def fScale(self, f):
            vSize.x = vSize.y = vSize.z = 1.0
            fYOffset = 0.02
            color.red = color.green = color.blue = color.alpha = 255

@dataclass  # was a struct
class SNtlHurricaneEmitterStandard:
    self.fSpeed: "RwReal" = None
    self.prtSize: "RwV3d" = None
    self.prtColor: "RwRGBA" = None

    self.maxPolygonCount: "RwInt32" = None

    self.bEternity: "RwBool" = None
    self.lifeTime: "RwReal" = None

    self.radius: "RwReal" = None
    self.radiusGap: "RwReal" = None

    self.revolutionCount: "RwInt32" = None

    self.revolutionAngle: "RwReal" = None

#/ Line System의 기본 속성값들
@dataclass  # was a struct
class SNtlLineEmitterStandard:
    # 프로퍼티 속성들
    self.m_fLineLifeTime: "RwReal" = None  #/< 라인의 LifeTime
    self.m_nMaxCount: "RwInt32" = None  #/< 라인의 최대 생성 개수
    self.m_nEmitterCount: "RwInt32" = None  #/< 한 Frame에 생성되는 라인의 개수
    self.m_fEmitterGap: "RwReal" = None  #/< Emitter에서 평면이 생성되는 Gap
    self.m_fEmitterRaduis: "RwReal" = None  #/< Emitter의 반지름
    self.m_fEmitterBias: "RwReal" = None  #/< Emitter의 Bias값
    self.m_fTargetRadius: "RwReal" = None  #/< 라인이 이동할 Target의 반지름
    self.m_sizeLine: "RwV2d" = None  #/< 생성되는 Line의 크기 (x: 넓이, y:길이)
    self.m_fVelocity: "RwReal" = None  #/< 라인이 이동하는 속도
    self.m_bShake: "RwBool" = None  #/< 라인의 흔들림 여부
    self.m_fShakeBias: "RwReal" = None  #/< 흔들림 값
    self.m_bMoveLine: "RwBool" = None  #/< 라인이 Dir방향으로 이동할지, 단지 늘어나기만 할지 여부
    self.m_bZBufferEnable: "RwBool" = None  #/< Z-Buffer 사용 유무
    self.m_bZBiilBoard: "RwBool" = None  #/< Z-BillBoard 적용 유무

    def __init__(self):
        m_nMaxCount(100),
    m_nEmitterCount(1),
    m_fEmitterGap(0.03),
    m_fEmitterRaduis(0.0),
    m_fEmitterBias(0.0),
    m_fTargetRadius(1.0),
    m_fVelocity(50.0),
    m_bShake(False),
    m_fShakeBias(0.1),
    m_bMoveLine(True),
    m_bZBufferEnable(True),
    def m_bZBiilBoard(self, arg1):
        m_sizeLine.x = 0.2
        m_sizeLine.y = 10.0

# 구형 Emitter 프로퍼티 (타원형도 설정가능, Line System의 Emitter에 사용된다)
@dataclass  # was a struct
class SNtlPrtStdEmitterPrtSphere:
    self.m_vEmitterSize: "RwV3d" = None

    def __init__(self):
        m_vEmitterSize.x = 1.0
        m_vEmitterSize.y = 1.0
        m_vEmitterSize.z = 1.0

# Effect의 Finish 타입 플래그
class EPrtFinishType(IntEnum):
    FINISH_TYPE_ALPHA = 1  #/< 알파가 없어지면서 사라진다.
    FINISH_TYPE_SIZE = 2  #/< 사이즈가 작아지면서 사라진다.
    FINISH_TYPE_FOLLOW = 4  #/< 끝점을 따라서 첫점이 이동하면서 길이가 작아지면서 사라진다.

# Finish Action에 사용될 프로퍼티
@dataclass  # was a struct
class SNtlPrtStdEmitterPrtFinish:
    self.m_nFinishTypeFlag: "RwInt32" = None
    self.m_fFinishTime: "RwReal" = None  #/< Finish 작업에 걸리는 시간

    def __init__(self):
        m_nFinishTypeFlag = FINISH_TYPE_ALPHA
        m_fFinishTime = 0.5


#/ Trace Action에 사용될 프로퍼티 구조체
@dataclass  # was a struct
class SNtlPrtStdEmitterTrail:
    self.fEdgeLifeTime: "RwReal" = None  #/< Edge의 Life Time
    self.fMaxLength: "RwReal" = None  #/< 궤적의 최대 길이
    self.fWidth: "RwReal" = None  #/< 궤적의 넓이
    self.strTexture = [None] * MAX_PATH  # was RwChar[MAX_PATH]  #/< Texture File Name
    self.fEdgeGap: "RwReal" = None  #/< The value of whether Edge should be generated every few seconds
    self.nSplinePointCount: "RwInt32" = None  #/< Spline으로 생성하는 버텍스의 갯수 (두개의 Edge사이에 생성되는 버텍스의 개수이다)
    self.nMaxEdgeCount: "RwInt32" = None  #/< 최대 Edge Count
    self.eSrcBlend: "RwBlendFunction" = None  #/< Src Blend State
    self.eDestBlend: "RwBlendFunction" = None  #/< Dest Blend State
    self.colStartColor: "RwRGBA" = None  #/< 시작 Color값
    self.colEndColor: "RwRGBA" = None  #/< 끝 Color값
    self.vOffset: "RwV3d" = None  #/< Offset from center point where trajectory will occur

    def __init__(self):
        fEdgeGap(0.003),  # by daneos from 0.0 to 0.003
    nSplinePointCount(10),
    nMaxEdgeCount(500),  # by daneos from 100 to 500
    fMaxLength(1.0),
    def fWidth(self, f):
        eSrcBlend = rwBLENDSRCALPHA
        eDestBlend = rwBLENDONE
        ZeroMemory(vOffset, len(RwV3d))
        colStartColor.red = colStartColor.green = colStartColor.blue = 255
        colEndColor.red = colEndColor.green = colEndColor.blue = 255
        colStartColor.alpha = 255
        colEndColor.alpha = 0
        ZeroMemory(strTexture, MAX_PATH)

#/ 이펙트 사운드 구조체
@dataclass  # was a struct
class SEffectSound:
    self.chSoundName = [None] * 128  # was RwChar[128]  #/< Sound 파일명 (Sound 폴더및 경로명 포함)
    self.chSoundName2 = [None] * 128  # was RwChar[128]  #/< Sound 파일명 (Sound 폴더및 경로명 포함)
    self.chSoundName3 = [None] * 128  # was RwChar[128]  #/< Sound 파일명 (Sound 폴더및 경로명 포함)
    self.chSoundName4 = [None] * 128  # was RwChar[128]  #/< Sound 파일명 (Sound 폴더및 경로명 포함)
    self.bLoop: "RwBool" = None  #/< Sound Loop 유무
    self.fSoundVolume: "RwReal" = None  #/< Sound Volume
    self.fSoundDist: "RwReal" = None  #/< 유효 거리
    self.fSoundDecayDist: "RwReal" = None  #/< 사운드 감쇠 거리
    self.fSoundPitchMin: "RwReal" = None  #/< 사운드 피치 최소값

    def __init__(self):
        ZeroMemory(chSoundName, len(chSoundName))
        ZeroMemory(chSoundName2, len(chSoundName2))
        ZeroMemory(chSoundName3, len(chSoundName3))
        ZeroMemory(chSoundName4, len(chSoundName4))
        bLoop = False
        fSoundVolume = 100.0
        fSoundDist = 4.0
        fSoundDecayDist = 18.0
        fSoundPitchMin = dNTLSOUND_PITCH_DEFAULT

@dataclass  # was a struct
class SEffectSoundEx(SEffectSound):
    self.fSoundPitchMax: "RwReal" = None

    def __init__(self):
        fSoundPitchMax = dNTLSOUND_PITCH_DEFAULT

#/ 이펙트 바운딩 스피어
@dataclass  # was a struct
class SEffectBoundingSphere:
    self.bDisableAuto: "RwBool" = None  #/< 바운딩 스피어를 수동으로 조절할때 True, False면 자동생성된 바운딩 스피어 사용
    self.fRadius: "RwReal" = None  #/< 바운딩 스피어 반지름. 수동 설정일때만 유효

    def __init__(self):
        bDisableAuto = False
        fRadius = 5.0

#
# \ingroup NtlPresentation
# \brief LoopEffect List에 사용되는 구조체, Effect-Bone 쌍으로 구현된다.
# \date 2006-08-21
# \author agebreak
@dataclass  # was a struct
class SLoopEffect:
    self.pLoopEffectIntance: "CNtlInstanceEffect" = None  #/< LoopEffect의 포인터
    self.szBoneName: "char" = None  #/< LoopEffect가 붙는 Bone의 이름

ListLoopEffect = list
ListSoundHandle = list

#/ 바닥에서 표시되는 이펙트 시스템을 설정하기 위한 구조체
@dataclass  # was a struct
class SGroundFlag:
    self.bGround: "RwBool" = None  #/< 지면의 높이에서 표시될지의 유무 플래그
    self.fOffsetY: "RwReal" = None  #/< Y Offset 설정

    def __init__(self):
        bGround = False
        fOffsetY = 0.0

# #endif
