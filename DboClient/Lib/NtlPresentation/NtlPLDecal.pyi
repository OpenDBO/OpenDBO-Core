# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLDecal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLDecal.h` (241 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLDecal.h
# Author		: agebreak
# Copyright	: (주)NTL
# Date			: 2006. 6. 15
# Abstract		: Presentation layer decal entity class
#
# Desc         : Effect및 World에서 사용되는 Decal 클래스. (그림자 표현에도 사용된다)
#

# #ifndef __NTL_PLDECAL_H__  (preprocessor? i barely know her)
__NTL_PLDECAL_H__ = True

from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlEffectDefine import *  # noqa: F403 (it is fine)

#/ Decal의 종류
class EDecalType(IntEnum):
    DECAL_EFFECT = auto()  #/< Effect용 Decal
    DECAL_TERRAIN = auto()  #/< 지형용 Decal

# Decal Effect에서만 쓰는 플래그
class EDecalEffectFlag(IntEnum):
    E_FLAG_DECAL_RENDER_OBJECT = 0x00100000  #/< 오브젝트에 Decal을 랜더
    E_FLAG_DECAL_RENDER_WORLD = 0x00200000  #/< World에 Decal을 렌더
    E_FLAG_DECAL_WATER = 0x00400000  #/< 물 위에만 나타나는 Decal이라면 이 Flag를 켜준다 (기본값 False)
    E_FLAG_DECAL_DAYNIGHT = 0x00800000  #/< Day&Night의 영향을 받는 Decal이라면 이 Flag를 켜준다 (기본값 False)


#/ Object에 Decal을 그리기 위해 콜백함수에게 넘겨주는 파라미터 구조체
@dataclass  # was a struct
class DecalCallbackParam:
    self.vPos: "RwV3d" = None
    self.matTrans: "RwMatrix" = None
    self.matAtomicTrans: "RwMatrix" = None
    self.pBufferCnt: "RwInt32" = None
    self.pVertices: "RwIm3DVertex" = None

    self.fIntersectionRadius: "float" = None
    self.fScale: "float" = None
    self.nMaxVertextCnt: "RwInt32" = None  #/< 생성될 Decal의 최대 Vertex 개수
    self.fYOffset: "RwReal" = None

CNtlPLWorldEntity = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class SPLDecalCreateParam(SPLEntityCreateParam):
    self.nTexNameLen: "RwInt32" = None
    self.pTexName: "RwChar" = None
    self.pTexPath: "RwChar" = None
    self.fIntersectionRadius: "RwReal" = None
    self.vSize: "RwV3d" = None  #/< Decal's Size (use only X, Z values)
    self.fScale: "RwReal" = None
    self.fVisibleSquaredDist: "RwReal" = None  #/< The square of the visual distance the decal is visible
    self.fYOffset: "RwReal" = None  #/< Y Offset value (Decal height from ground)
    self.rwWrapType: "RwTextureAddressMode" = None  #/< Texture Adress Mode
    self.nFlagEffect: "RwInt32" = None  #/< Effect flags
    self.eDecalType: "EDecalType" = None  #/< Decal Type

    def __init__(self):
        super().__init__()  # was a C++ initializer list: rwWrapType(rwTEXTUREADDRESSCLAMP), fScale(1.0f), fIntersectionRadius(3.0f),
        def fVisibleSquaredDist(self, f):
            vSize.x = vSize.y = vSize.z = 1.0
            pPos = None
            nFlagEffect = E_FLAG_DECAL_RENDER_OBJECT | E_FLAG_DECAL_RENDER_WORLD
            eDecalType = DECAL_EFFECT

class CNtlPLDecal(CNtlPLAttach):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def Create(self, pParam=None) -> "RwBool": ...
    def SetProperty(self, pData) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def SetNameLen(self, len) -> None:
        m_iNameLen = len
    def SetPosition(self, pPos) -> None: ...
    def SetAlpha(self, byAlpha) -> None: ...
    def SetColor(self, byRed, byGreen, byBlue) -> None: ...
    def SetScale(self, fScale) -> None: ...
    def SetScaleSize(self, fScale) -> None: ...
    def SetSize(self, fXSize, fZSize) -> None: ...
    def SetRotate(self, fDegree) -> None: ...  #/< Decal을 회전시킨다. Y축을 기준으로만 회전한다.Rotate Action이 적용되어 있는 경우엔 적용되지 않는다.
    def SetMatrix(self, matWorld) -> None: ...  #/< World Matrix를 적용한다.
    def SetYOffset(self, fYOffset) -> None:  #/< Decal의 YOffset 값(지면으로부터 얼마 위에 그릴것인가)을 설정한다
        m_fYOffset = fYOffset

    def GetNameLen(self) -> "RwInt32":
        return m_iNameLen

    def GetPosition(self) -> "RwV3d":
        return m_vPos
    def GetColor(self) -> "RwRGBA":
        return m_color
    def GetScale(self) -> "RwReal":
        return m_fScale
    def GetBaseScale(self) -> "RwReal":
        return m_fStartScale
    def GetSize(self) -> "RwV3d":
        return m_vSize
    def GetRotate(self) -> "RwReal":
        return m_fDegree
    def GetMatrix(self) -> "RwMatrix":
        return m_matWorld
    def GetYOffset(self) -> "RwReal":
        return m_fYOffset
    def GetVisibleDist(self) -> "RwReal":
        return m_fVisibleSquaredDist
    def GetUVChunk(self) -> "SNtlPrtStdEmitterPrtUVAnim":
        return m_EmitterPrtUVAnim
    def GetMemoryUseSize(self) -> "RwUInt32":  #/< 메모리 사용량을 반환한다.
        return m_uiMemoryUseSize

    def GetRotateActionValue(self, fAngle, fTimeGap) -> None: ...
    def GetScaleActionValue(self, _StartScale, _EndScale, _TimeGap) -> None: ...

    def SetLifeTime(self, fLifeTime) -> None:  #/< Decal의 LifeTime을 설정한다. (영구 Decal의 경우 0을 설정)
        m_fLifeTime = fLifeTime

    def SetAlphaBlend(self, bBlend, srcBlend, destBlend) -> None: ...  #/< 알파 블렌드를 설정한다.
    def GetVerexCount(self) -> "RwInt32":  #/< 현재 그려지고 있는 버텍스의 개수를 반환한다.
        return m_nRenderVertexCnt

    # Effect Flag
    def GetEffectFlag(self) -> "RwInt32":
        return m_nFlagEffect
    def SetEffectFlag(self, nFlag) -> None:
        m_nFlagEffect = nFlag

    # Action
    def Set2DRoateAction(self, fAngle, fTimeGap=1.0) -> None: ...  #/< 회전 액션을 적용한다. (1초에 걸쳐 회전하는 각도를 설정한다 (각도는 Degree이다.))
    def SetColorAction(self, colStart, colEnd, fTimeGap) -> None: ...  #/< Color Action을 적용한다.
    def SetMultiColorAction(self, emitterPrtMulticol) -> None: ...  #/< Multi Color Action을 적용한다.
    def SetSizeAction(self, fStartScale, fEndScale, fTimeGap) -> None: ...  #/< Size Action을 적용한다.
    def SetMultiSizeAction(self, emitterPrtMultiSize) -> None: ...  #/< Multi Size Action을 적용한다.
    def SetMultiTextureAction(self, emitterMultiTexture) -> None: ...  #/< Multi Texture Action을 적용한다.
    def SetUVAnimAction(self, emitterUVAnim) -> None: ...  #/< UV Animation을 적용한다.
    def SetUpdateVertex(self, bUpdate) -> None:  #/< 버텍스를 강제 업데이트할때 플래그를 바꾸어준다.
        m_bVertexUpdate = bUpdate

    # protected:  (we are all consenting adults here)
    def UpdateVertices(self) -> "RwBool": ...  #/< Decal Vertex의 정보를 갱신한다.
    def SetVertexColor(self, color) -> None: ...  #/< Vertex들의 Color를 설정한다.
    def UpdateUV(self) -> None: ...  #/< Vertex들의 UV값을 Update한다

    def UpdateRoate(self, fElapsedTime) -> None: ...  #/< Rotate Action 값을 적용한다.
    def UpdateColor(self, fElapsedTime) -> None: ...  #/< Color Action 값을 적용한다.
    def UpdateScale(self, fElapsedTime) -> None: ...  #/< Scale Action 값을 적용한다.
    def UpdateMultiTexture(self, fElapsedTime) -> None: ...  #/< Multi Texture Action 값을 적용한다.
    def UpdateMultiColor(self, fElapsedTime) -> None: ...  #/< Multi Color Action 값을 적용한다.
    def UpdateMultiSize(self, fElapsedTime) -> None: ...  #/< Multi Size Action 값을 적용한다. (size는 X값만 적용한다)
    def UpdateUVAnim(self, fElapsedTime) -> None: ...  #/< UV Anim Action 값을 적용한다.
    def UpdateFade(self, fElapsedTime) -> None: ...  #/< Fade In/Out을 Update한다.

    def GetObjectDecalVertex(self) -> None: ...  #/< Object에 그려지는 Decal을 계산한다.
    def GetWaterDecalVertex(self) -> "RwBool": ...  #/< 물위에 그려지는 Decal을 계산한다.
    def IsVisble(self) -> "RwBool": ...  #/< 카메라 컬링과 Visible Distance를 계산해서 보여질지 유무를 반환한다.
    def ChangeBigVB(self) -> None: ...  #/< 버텍스 버퍼가 부족한 경우에 큰 버퍼로 변경한다.

    def SetTextureMatrix(self, pVertices, nVertCnt, pMatrix) -> None: ...  #/< Vertex들의 UV에 Texture Matrix를 적용한다.

    # protected:  (we are all consenting adults here)

    self.m_iNameLen: "RwInt32" = None

    self.m_nMaxVertexCnt: "RwInt32" = None
    self.m_vPos: "RwV3d" = None
    self.m_vSize: "RwV3d" = None
    self.m_fIntersectionRadius: "RwReal" = None
    self.m_fScale: "RwReal" = None
    self.m_fVisibleSquaredDist: "RwReal" = None
    self.m_rwWrapType: "RwTextureAddressMode" = None  #/< 텍스쳐의 Wrap Type
    self.m_matWorld: "RwMatrix" = None  #/< World Matrix
    self.m_fYOffset: "RwReal" = None  #/< Y Offset 값
    self.m_bVertexUpdate: "RwBool" = None  #/< Vertex를 Update할지 유무 플래그
    self.m_vOriginPos: "RwV3d" = None  #/< 현재 생성된 World Vertex의 중점 위치
    self.m_fRadiusWorldVertex: "RwReal" = None  #/< 현재 생성된 World Vertex의 반지름
    self.m_fDegree: "RwReal" = None  #/< Rotation값 (Degree)
    self.m_eDecalType: "EDecalType" = None  #/< DecalType

    self.m_pTexture: "RwTexture" = None
    self.m_pCurrentTexture: "RwTexture" = None
    self.m_ppMultiTextures: "RwTexture" = None
    self.m_color: "RwRGBA" = None

    # Render State
    self.m_bBlend: "RwBool" = None  #/< 알파 블렌딩 유무
    self.m_blendSrc: "RwBlendFunction" = None  #/< 소스 블렌드
    self.m_blendDest: "RwBlendFunction" = None  #/< 타겟 블렌드

    self.m_pIm3DBuffer: "RwIm3DVertex" = None  #/< Vertex Buffer
    self.m_nRenderVertexCnt: "RwInt32" = None  #/< 렌더링될 Vertex의 개수

    # Emitter Action
    self.m_nFlagEffect: "RwInt32" = None  #/< 이펙트 속성 Flag
    self.m_fTotalElapsedTime: "RwReal" = None  #/< 생성되서 지금까지의 시간
    self.m_fElapsedTime: "RwReal" = None  #/< 한 프레임의 타임
    self.m_fLifeTime: "RwReal" = None  #/< Decal의 Life Time

    self.m_f2DRoateAngle: "RwReal" = None  #/< 2D Roate Action시 회전하는 각도
    self.m_bFirstRotate: "RwBool" = None  #/< 로테이트시 텍스쳐의 중점을 변경을 체크하기 위해서 사용하는 변수
    self.m_fOrgRotateAngle: "RwReal" = None  #/< 원래 설정된 Rotate Angle값
    self.m_fRotateTimeGap: "RwReal" = None  #/< 설정된 Rotate Time Gap

    self.m_matTexture: "RwMatrix" = None  #/< UV 좌표 변경에 사용되는 텍스쳐 매트릭스

    self.m_colStart: "RwRGBA" = None  #/< Color Action에 사용되는 Start Color
    self.m_colEnd: "RwRGBA" = None  #/< Color Action에 사용되는 End Color
    self.m_fColorActionTime: "RwReal" = None  #/< Color Action에 사용되는 Time

    self.m_fStartScale: "RwReal" = None  #/< Size Aciton에 사용되는 Start Scale
    self.m_fEndScale: "RwReal" = None  #/< Scale Action에 사용되는 End Scale;
    self.m_fScaleActionTimeGap: "RwReal" = None  #/< Scale Action 사용되는 Time

    self.m_nCurrentTexture: "RwUInt32" = None  #/< Multi Texture Action에서 현재 렌더링 되는 텍스쳐의 인덱스 번호
    self.m_fMultiTextureDeltaTime: "RwReal" = None  #/< Multi Texture Acion에 사용되는 Time

    self.m_colPrev: "RwRGBA" = None  #/< Multo Color Action에 사용되는 이전의 Color
    self.m_nNextColorIndex: "RwUInt32" = None  #/< Multi Color Action에 사용되는 Index
    self.m_fMultiColorDeltaTime: "RwReal" = None  #/< Multi Color Action에 사용되는 Time

    self.m_fPrevSize: "RwReal" = None  #/< Multi Size Action에 사용되는 이전의 Size
    self.m_nNextSizeIndex: "RwUInt32" = None  #/< Multi Size Action에 사용되는 Index
    self.m_fMultiSizeDeltaTime: "RwReal" = None  #/< Multi Size Action에 사용되는 Time

    self.m_EmitterPrtMultiCol: "RpPrtAdvPrtMultiColorEmitter" = None  #/< Multi Color Action 정보를 담고 있는 구조체
    self.m_EmitterMultiTextures: "RpPrtAdvEmtPrtMultiTextures" = None  #/< Multi Texture Action 정보 구조체
    self.m_EmitterPrtMultiSize: "SNtlAdvMultiSizeEmitter" = None  #/< Multi Size Action 정보 구조체
    self.m_EmitterPrtUVAnim: "SNtlPrtStdEmitterPrtUVAnim" = None  #/< UV Anim Action 정보 구조체

    self.m_eFadeStatus: "EFadeStatus" = None  #/< Fade 상태 변수 (지형 Decal인 경우에만 사용된다)
    self.m_uiFadeAlpha: "RwInt32" = None  #/< Fade시 사용되는 Alpha
    self.m_fFadeGap: "RwReal" = None

    self.m_uiMemoryUseSize: "RwUInt32" = None  #/< 메모리 사용량

    self.m_cfFadeTime: "RwReal" = None

# #endif
