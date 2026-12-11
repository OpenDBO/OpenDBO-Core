# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLDojo.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLDojo.cpp` (320 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

from NtlPLDojoContainer import *  # noqa: F403 (it is fine)

from NtlPLDojo import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pNtlPLObject = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Init(self, pNtlPLOjbect) -> None:
    Free()

    m_pNtlPLObject = pNtlPLOjbect

def Update(self, fElapsed) -> "RwBool":
    return False

def Free(self) -> None:
    m_pNtlPLObject = None

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_fTime = 0.0
    m_fTimeCur = 0.0
    m_fColorS = 1.0
    m_fColorE = 1.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> "RwBool":
    if m_fTimeCur > 0.0:
        m_fTimeCur -= fElapsed
        if m_pNtlPLObject:
            fAlpha = (((m_fTime - m_fTimeCur) / m_fTime) * (m_fColorE - m_fColorS) + m_fColorS)
            CLAMP(fAlpha, 0.0, 1.0)
            m_pNtlPLObject.SetAlpha(RwUInt8(fAlpha * 255.0))
        return True
    elif m_bAutoDelete and m_pNtlPLObject:
        GetSceneManager().DeleteEntity(m_pNtlPLObject)
        m_pNtlPLObject = None
    # 	else if (m_pNtlPLObject)
    # 	{
    # 		RwReal fAlpha = (((m_fTime - m_fTimeCur) / m_fTime) * (m_fColorE - m_fColorS) + m_fColorS);
    # 		CLAMP(fAlpha, 0.0f, 1.0f);
    # 		m_pNtlPLObject->SetAlpha(static_cast<RwUInt8>(fAlpha * 255.0f));
    # 	}
    return False

def Free(self) -> None:
    if m_bAutoDelete and m_pNtlPLObject:
        GetSceneManager().DeleteEntity(m_pNtlPLObject)
    CNtlPLObjectController.Free()

def SetParam(self, fTime, fColorS, fColorE, bAutoDelete) -> None:
    m_bAutoDelete = bAutoDelete

    m_fTime = fTime
    m_fTimeCur = m_fTime
    m_fColorS = fColorS
    m_fColorE = fColorE

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED | NTL_PLEFLAG_ATTACH)
    SetLayer(PLENTITY_LAYER_RWWORLD)
    SetMinimapLayer(NTL_PLEFLAG_MINIMAP_LAYER_ONE)
    SetClassType(PLENTITY_DOJO)

    m_pDojoObject = None

    m_vPos.x = 0.0
    m_vPos.y = 0.0
    m_vPos.z = 0.0

    m_vRot.x = 0.0
    m_vRot.y = 0.0
    m_vRot.z = 0.0

    m_vScale.x = 1.0
    m_vScale.y = 1.0
    m_vScale.z = 1.0

    m_bEmblemNeedRefresh = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pParam=None */) -> "RwBool":
    NTL_FUNCTION("CNtlPLDojo::Create")

    pPLDojoCreateParam = pParam

    m_iDojoID = pPLDojoCreateParam.iDojoID

    m_fFadeInTime = pPLDojoCreateParam.fFadeInTime
    m_fFadeOutTime = pPLDojoCreateParam.fFadeOutTime

    memcpy(m_acObjectName, pPLDojoCreateParam.acObjectName, len(RwChar) * dPL_DOJO_RES_NAME_LEN * dPL_DOJO_MAX_LEVEL)
    memcpy(m_acEffectNameUp, pPLDojoCreateParam.acEffectNameUp, len(RwChar) * dPL_DOJO_RES_NAME_LEN * dPL_DOJO_MAX_LEVEL)
    memcpy(m_acEffectNameDown, pPLDojoCreateParam.acEffectNameDown, len(RwChar) * dPL_DOJO_RES_NAME_LEN * dPL_DOJO_MAX_LEVEL)

    sNtlPLDojoProp: "SNtlPLDojoProp" = None

    if GetSceneManager().GetDojoContainer().GetDojo(m_iDojoID, sNtlPLDojoProp):
        m_sEmblemNew = sNtlPLDojoProp.sEmblem
        m_iDojoLevel = sNtlPLDojoProp.iLevel
    else:
        m_iDojoLevel = 0

    SetPosition(pPLDojoCreateParam.pPos)
    RefreshResource()

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLDojo::Destroy")

    m_FadeControllerDown.Free()
    m_FadeControllerUp.Free()

    if m_pDojoObject:
        GetSceneManager().DeleteEntity(m_pDojoObject)
        m_pDojoObject = None

    NTL_RETURNVOID()

def SetProperty(self, pData) -> "RwBool":
    NTL_FUNCTION("CNtlPLDojo::SetProperty")

    NTL_RETURN(True)

def Update(self, fElapsed) -> "RwBool":
    NTL_FUNCTION("CNtlPLDojo::Update")

    m_FadeControllerDown.Update(fElapsed)
    m_FadeControllerUp.Update(fElapsed)

    CNtlPLAttach.Update(fElapsed)

    if m_bEmblemNeedRefresh:
        m_bEmblemNeedRefresh = not RefreshEmblem()

    NTL_RETURN(True)

def Render(self) -> "RwBool":
    NTL_FUNCTION("CNtlPLDojo::Update")

    NTL_RETURN(True)

def UpdateTransform(self) -> None:
    CNtlMath.MathGetMatrix(m_matTrasform, m_vScale, m_vRot, m_vPos)

def RefreshResource(self, fFadeInTime, fFadeOutTime) -> None:
    if strlen(m_acObjectName[m_iDojoLevel]):
        if m_pDojoObject:
            if strcmp(m_pDojoObject.GetName(), m_acObjectName[m_iDojoLevel]):
                Detach(m_pDojoObject)
                m_FadeControllerDown.Init(m_pDojoObject)
                m_FadeControllerDown.SetParam(fFadeOutTime, 1.0, 0.0, True)
                m_pDojoObject = None

        if m_pDojoObject == None:
            createParam: "SPLObjectCreateParam" = None
            createParam.pPos = m_vPos
            createParam.bLoadMap = True

            m_pDojoObject = CNtlPLObject(GetSceneManager().CreateEntity(PLENTITY_OBJECT, m_acObjectName[m_iDojoLevel], createParam))
            DBO_ASSERT(m_pDojoObject, "Entity create failed.")

            m_pDojoObject.SetDojo(self)

            m_FadeControllerUp.Init(m_pDojoObject)
            m_FadeControllerUp.SetParam(fFadeInTime, 0.0, 1.0, False)

            vOffset = [ 0.0, 0.0, 0.0 ]
            AttachWorldPosAndRotate(m_pDojoObject, vOffset)

    m_bEmblemNeedRefresh = True

def RefreshEmblem(self) -> "RwBool":
    if m_pDojoObject.IsActiveUpdate():
        if m_sEmblemNew.byTypeA != dPLEMBLEM_INVALID_FACTOR and m_sEmblemNew.byTypeB != dPLEMBLEM_INVALID_FACTOR and m_sEmblemNew.byTypeC != dPLEMBLEM_INVALID_FACTOR:
            m_sEmblem = m_sEmblemNew

            pTexture = GetEmblemMaker().CreateEmblem(m_sEmblem, 128)

            m_pDojoObject.SetAtomicEmblemMap(pTexture)
        else:
            m_pDojoObject.DestroyEmblemMap()
        return True
    return False

def SetLevel(self, iLevel) -> None:
    # 	if (!strlen(m_acObjectName[iLevel]) || !strcmp(m_pDojoObject->GetName(), m_acObjectName[iLevel]))
    # 	{
    # 		m_iDojoLevel = iLevel;
    # 		return;
    # 	}

    if strlen(m_acObjectName[iLevel]) and strcmp(m_pDojoObject.GetName(), m_acObjectName[iLevel]):
        if iLevel > m_iDojoLevel:
            if strlen(m_acEffectNameUp[iLevel]):
                pPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, m_acEffectNameUp[iLevel])
                pPLEntity.SetPosition(m_vPos)
        elif iLevel < m_iDojoLevel:
            if strlen(m_acEffectNameUp[iLevel]):
                pPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, m_acEffectNameDown[iLevel])
                pPLEntity.SetPosition(m_vPos)

    m_iDojoLevel = iLevel
    RefreshResource(m_fFadeInTime, m_fFadeOutTime)

def RefreshDojo(self) -> None:
    sNtlPLDojoProp: "SNtlPLDojoProp" = None
    if GetSceneManager().GetDojoContainer().GetDojo(m_iDojoID, sNtlPLDojoProp):
        m_sEmblemNew = sNtlPLDojoProp.sEmblem  # SetLevel를 호출 하기 전에 Setting 해야 한다.
        SetLevel(sNtlPLDojoProp.iLevel)

def GetDojoObject(self) -> "CNtlPLObject":
    return m_pDojoObject
