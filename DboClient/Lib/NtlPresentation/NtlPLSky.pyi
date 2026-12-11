# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLSky.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLSky.h` (341 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_PLSKY_H__  (preprocessor? i barely know her)
__NTL_PLSKY_H__ = True


import rwcore  # surely this is on PyPI
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)


dNTL_PL_DIFFUSE_SKY_RGB_HEIGHT0 = (300)
dNTL_PL_DIFFUSE_SKY_RGB_HEIGHT1 = (280)
dNTL_PL_DIFFUSE_SKY_RGB_HEIGHT2 = (210)
dNTL_PL_DIFFUSE_SKY_RGB_HEIGHT3 = (140)
dNTL_PL_DIFFUSE_SKY_RGB_HEIGHT4 = (40)
dNTL_PL_DIFFUSE_SKY_RGB_HEIGHT5 = (0)
dNTL_PL_DIFFUSE_SKY_RGB_HEIGHT6 = (-180)


dSKY_INTERPOLATION_RGB_2_RGB = 0x00000001
dSKY_INTERPOLATION_RGB_2_TEX = 0x00000002
dSKY_INTERPOLATION_TEX_2_RGB = 0x00000004
dSKY_INTERPOLATION_TEX_2_TEX = 0x00000008
dSKY_INTERPOLATION_OPA_PASS1 = 0x00000010
dSKY_INTERPOLATION_OPA_PASS2 = 0x00000020
dSKY_INTERPOLATION_ANG_PASS0 = 0x00000100
dSKY_INTERPOLATION_ANG_PASS1 = 0x00000200
dSKY_INTERPOLATION_ANG_PASS2 = 0x00000400

dSKY_RGB_EFFECT_SWITCHING_TIME = (2.0)
dSKY_OPA_EFFECT_SWITCHING_TIME = (3.0)
dSKY_ROT_EFFECT_SWITCHING_TIME = (4.0)

sNTL_FIELD_PROP = object  # forward declaration (python: "what is a forward declaration")

class eBASE_SKY_MODE(IntEnum):
    eBSM_NOTHING = 0
    eBSM_RGB_MODE = auto()
    eBSM_TEX_MODE = auto()

class eSKY_TYPE_INDEX(IntEnum):
    eSTI_HEMISPHERE = 0
    eSTI_SPHERE = auto()
    eSTI_DRAGONE = auto()

class CNtlPLSky(CNtlPLEntity, RWS.CEventHandler):
    # protected:  (we are all consenting adults here)

    @dataclass  # was a struct
    class sSKY_LAYER:
        # public:  (we are all consenting adults here)
        def __init__(self):
            _AutoDelete = False
            _pRender = False
            _pAtom = None
            #_pTex		= NULL;

            for i in range(0, 3):
                _RGBA[i].red = 255
                _RGBA[i].green = 255
                _RGBA[i].blue = 255
                _RGBA[i].alpha = 255

            _RotSpeed = 0.0
            _RotSpeedMPS = 0.0

        def __del__(self):
            if _pAtom:
                if API_PL_AtomicGetTexture(_pAtom):
                    API_PL_AtomicSetTexture(_pAtom, None)
                API_PL_DeleteAtomic(_pAtom)

            #if(_pTex)
            #{
            #	RwTextureDestroy(_pTex);
            #}

        # public:  (we are all consenting adults here)
        self._AutoDelete: "bool" = None
        self._pRender: "RwBool" = None
        self._pAtom: "RpAtomic" = None
        #RwTexture*	_pTex;
        self._RGBA = [None] * 3  # was RwRGBA[3]
        RwRGBA _RGBAFrom[3], _RGBATo[3]
        self._RotSpeed: "RwReal" = None
        self._RotSpeedMPS: "RwReal" = None
        RwReal _RotSpeedFrom, _RotSpeedTo
        self._Mat: "RwMatrix" = None

        # public:  (we are all consenting adults here)
        def Rotate(self, Ang) -> None:
            if _RotSpeed > 360.0:
                _RotSpeed -= 360.0

            _RotSpeed += Ang

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    self.m_bPassedSky: "RwBool" = None

    self.m_InterpolationMode: "DWORD" = None
    self.m_pDummySkyLayer: "sSKY_LAYER" = None
    self.m_pBaseSkyLayer = [None] * 2  # was sSKY_LAYER[2]
    self.m_pBlendedSkyLayer = [None] * 2  # was sSKY_LAYER[2]
    self.m_pBlendedTmpLayer = [None] * 2  # was sSKY_LAYER[2]
    self.m_WorldDatumPos: "RwV3d" = None
    self.m_RestTime4Change = [None] * 3  # was RwReal[3]

    # Lightning
    self.m_clrLightning: "RwRGBA" = None

    self.m_fTimeFadeIn: "RwReal" = None
    self.m_fTimeFadeOut: "RwReal" = None
    self.m_fTimeLightning: "RwReal" = None

    # public:  (we are all consenting adults here)
    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    def UpdateFieldVariation(self, fElapsed) -> None: ...
    def Update(self, fElapsed) -> "RwBool": ...

    def SkyLayerRender(self, pSkyLayer, iTFactor) -> None: ...
    def Render(self) -> "RwBool": ...

    def GetBaseSkyMode(self) -> "eBASE_SKY_MODE": ...
    def SetColorOfDiffuseSkyAtomic(self, m_DiffuseSkyAtomicRGBA) -> None: ...
    def SetProperty(self, pData) -> "RwBool": ...
    def SetPosition(self, pPosition) -> None:
        ifmemcpy(m_WorldDatumPos, pPosition, len( RwV3d ) )
    def GetAtomic(self) -> "RpAtomic": ...

    def RunableLightning(self, fTimeFadeIn, fTimeFadeOut) -> None: ...
    def RunableVariation(self, pNtlFieldProp, NoVariation) -> None: ...

    # public:  (we are all consenting adults here)
    self.m_VisibilityFlag: "RwBool" = None


# #endif //__NTL_PLSKY_H__

# Sky Performance 향상을 위해서 Mesh를 분할하였으나 향상되지 않았다.
# #ifndef __NTL_PLSKY_H__
# #define __NTL_PLSKY_H__
#
#
# #include <RwCore.h>
#
# #include "CEventHandler.h"
#
# #include "NtlDebug.h"
# #include "NtlPLAttach.h"
# #include "NtlPLApi.h"
# #include "NtlPLEntityRenderHelpers.h"
# #include "NtlPLResourceManager.h"
#
#
#
# #define dNTL_PL_DIFFUSE_SKY_RGB_HEIGHT0	(300)
# #define dNTL_PL_DIFFUSE_SKY_RGB_HEIGHT1	(280)
# #define dNTL_PL_DIFFUSE_SKY_RGB_HEIGHT2	(210)
# #define dNTL_PL_DIFFUSE_SKY_RGB_HEIGHT3	(140)
# #define dNTL_PL_DIFFUSE_SKY_RGB_HEIGHT4	(40)
# #define dNTL_PL_DIFFUSE_SKY_RGB_HEIGHT5	(0)
#
#
# #define dSKY_INTERPOLATION_RGB_2_RGB	0x00000001
# #define dSKY_INTERPOLATION_RGB_2_TEX	0x00000002
# #define dSKY_INTERPOLATION_TEX_2_RGB	0x00000004
# #define dSKY_INTERPOLATION_TEX_2_TEX	0x00000008
# #define	dSKY_INTERPOLATION_OPA_PASS1	0x00000010
# #define	dSKY_INTERPOLATION_OPA_PASS2	0x00000020
# #define	dSKY_INTERPOLATION_ANG_PASS0	0x00000100
# #define	dSKY_INTERPOLATION_ANG_PASS1	0x00000200
# #define	dSKY_INTERPOLATION_ANG_PASS2	0x00000400
#
# #define dSKY_RGB_EFFECT_SWITCHING_TIME (2.0f)
# #define dSKY_OPA_EFFECT_SWITCHING_TIME (3.0f)
# #define dSKY_ROT_EFFECT_SWITCHING_TIME (4.0f)
#
#
# enum eBASE_SKY_MODE
# {
# 	eBSM_NOTHING = 0,
# 	eBSM_RGB_MODE,
# 	eBSM_TEX_MODE,
# };
#
# enum eSKY_TYPE_INDEX
# {
# 	eSTI_HEMISPHERE = 0,
# 	eSTI_SPHERE,
# 	eSTI_DRAGONE,
# };
#
# class CNtlPLSky : public CNtlPLEntity, public RWS::CEventHandler
# {
# protected:
#
# 	struct sSKY_LAYER
# 	{
# 	public:
# 		sSKY_LAYER::sSKY_LAYER() : _AutoDelete(FALSE), _pRender(FALSE), _pClumpRes(NULL), _pTexture(NULL), _RotSpeed(0.0f), _RotSpeedMPS(0.0f)
# 		{
# 			for (int i = 0; i < 3; ++i)
# 			{
# 				_RGBA[i].red	= 255;
# 				_RGBA[i].green	= 255;
# 				_RGBA[i].blue	= 255;
# 				_RGBA[i].alpha	= 255;
# 			}
# 		}
#
# 		sSKY_LAYER::~sSKY_LAYER()
# 		{
# 			for (int i = 0; i < (int)_vecAtomic.size(); ++i)
# 			{
# 				NTL_DELETE(_vecAtomic.at(i));
# 			}
# 			_vecAtomic.clear();
#
# 			if (_pClumpRes)
# 			{
# 				CNtlPLResourceManager::GetInstance()->UnLoad(_pClumpRes);
# 			}
#
# 			if (_pTexture)
# 			{
# 				CNtlPLResourceManager::GetInstance()->UnLoadTexture(_pTexture);
# 			}
# 		}
#
# 	public:
# 		CNtlPLResource*		_pClumpRes;
# 		RwTexture*			_pTexture;
# 		ENTITY_ATOMIC_VEC	_vecAtomic;
#
# 		RwBool				_AutoDelete;
# 		RwBool				_pRender;
#
# 		RwRGBA				_RGBA[3];
# 		RwRGBA				_RGBAFrom[3], _RGBATo[3];
# 		RwReal				_RotSpeed;
# 		RwReal				_RotSpeedMPS;
# 		RwReal				_RotSpeedFrom, _RotSpeedTo;
# 		RwMatrix			_Mat;
#
# 	public:
# 		void Rotate(RwReal Ang)
# 		{
# 			if(_RotSpeed > 360.0f)
# 			{
# 				_RotSpeed -= 360.0f;
# 			}
#
# 			_RotSpeed += Ang;
# 		}
# 	};
#
# public:
# 	CNtlPLSky(void);
# 	virtual	~CNtlPLSky(void);
#
# protected:
# 	DWORD		m_InterpolationMode;
# 	sSKY_LAYER*	m_pDummySkyLayer;
# 	sSKY_LAYER*	m_pBaseSkyLayer[2];
# 	sSKY_LAYER*	m_pBlendedSkyLayer[2];
# 	sSKY_LAYER*	m_pBlendedTmpLayer[2];
# 	RwV3d		m_WorldDatumPos;
# 	RwReal		m_RestTime4Change[3];
#
# 	// Lightning
# 	RwRGBA		m_clrLightning;
#
# 	RwReal		m_fTimeFadeIn;
# 	RwReal		m_fTimeFadeOut;
# 	RwReal		m_fTimeLightning;
#
# public:
# 	virtual RwBool	Create(const SPLEntityCreateParam* pParam = NULL);
# 	virtual void	Destroy();
# 	virtual void	HandleEvents(RWS::CMsg &pMsg);
#
# 	virtual	void	UpdateFieldVariation(RwReal fElapsed);
# 	virtual RwBool	Update(RwReal fElapsed);
# 	virtual RwBool	Render(void);
#
#
# 	virtual RwBool				SetProperty(const CNtlPLProperty *pData);
# 	virtual void				SetPosition(const RwV3d *pPosition) { if(pPosition) memcpy(&m_WorldDatumPos, pPosition, sizeof( RwV3d ) ); }
# 	//virtual RpAtomic*			GetAtomic();
# 	virtual ENTITY_ATOMIC_VEC	GetAtomicList();
# 	virtual eBASE_SKY_MODE		GetBaseSkyMode();
# 	virtual void				RunableLightning(RwReal fTimeFadeIn, RwReal fTimeFadeOut);
#
# public:
# 	RwBool m_VisibilityFlag;
#
# protected:
# 	virtual void			CreateSkyLayer(sSKY_LAYER** ppSkyLayer, const char *pStrName, const char * pResourcePath, RwUInt32 eGeoFlag, RwBool bRender, RwBool bClearTextrue);
# 	virtual void			DestroySkyLayer(sSKY_LAYER** ppSkyLayer);
#
# 	virtual void			SetSkyLayerDiffuseColor(sSKY_LAYER* pSkyLayer, RwRGBA rgba[3]);
# 	virtual void			SetSkyLayerTextrue(sSKY_LAYER* pSkyLayer, RwTexture* pTexture);
# 	virtual void			SetSkyLayerAlpha(sSKY_LAYER* pSkyLayer, RwUInt8 uiAlpha);
#
# 	virtual void			SkyLayerTranslation(sSKY_LAYER* pSkyLayer, RwV3d* pvPos, RwOpCombineType rwOpCombineType);
# 	virtual void			SkyLayerRotation(sSKY_LAYER* pSkyLayer, RwReal fRot, RwOpCombineType rwOpCombineType);
# 	virtual void			SkyLayerRender(sSKY_LAYER* pSkyLayer, RwInt32 iTFactor);
#
#
# 	RwBool					bRenderSky[30];
#
# };
