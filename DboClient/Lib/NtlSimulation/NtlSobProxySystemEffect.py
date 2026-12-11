# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobProxySystemEffect.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobProxySystemEffect.cpp` (407 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobProxySystemEffect import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# PL
from NtlPLEntityBlend import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)

# SL
from NtlSobProxy import *  # noqa: F403 (it is fine)


#/////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_pSobProxy = None

def __init__(self, pSobProxy):
    m_pSobProxy = pSobProxy

def __del__(self):
    if m_hSound != INVALID_SOUND_HANDLE:
        GetSoundManager().Stop(m_hSound)
        m_hSound = INVALID_SOUND_HANDLE
#/////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_eType = PROXY_SYSTEM_EFFECT_ALPHA_BLEND
    m_pWeightAlpha = None
    m_hSound = INVALID_SOUND_HANDLE
    m_bExceptDecorationProxy = False

def __init__(self, pSobProxy):
    super().__init__()  # was a C++ initializer list: CNtlSobProxySystemEffect(pSobProxy)
    m_eType = PROXY_SYSTEM_EFFECT_ALPHA_BLEND
    m_pWeightAlpha = None

def __del__(self):
    if m_pWeightAlpha:
        NTL_DELETE(m_pWeightAlpha)

def Enter(self) -> None:
    pass  # TODO(snake): port the rest of this


def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsed) -> None:
    if m_pWeightAlpha:
        m_pWeightAlpha.Update(fElapsed)

def IsFinish(self) -> "RwBool":
    if m_pWeightAlpha:
        return m_pWeightAlpha.IsFinish()

    return False

def IsCalcWeightValue(self) -> "RwBool":
    if m_pWeightAlpha:
        return m_pWeightAlpha.IsCalcWeightValue()

    return False

def GetWeightValue(self) -> "RwReal":
    if m_pWeightAlpha:
        return m_pWeightAlpha.GetWeight()

    return 1.0

def IsExceptDecorationProxy(self) -> "RwBool":
    return m_bExceptDecorationProxy

def SetData(self, fWeightAlpha, fLifeTime, bLoop, bExceptDecorationProxy=False*/) -> None:
    m_pWeightAlpha = NTL_NEW CNtlPLEntityAlphaWeightBlend
    m_pWeightAlpha.SetWeight(fWeightAlpha, fLifeTime, bLoop)

    m_bExceptDecorationProxy = bExceptDecorationProxy

def SetData(self, fStartWeightAlpha, fEndWeightAlpha, fBlendTime, fLifeTime, bLoop, bExceptDecorationProxy=False*/) -> None:
    m_pWeightAlpha = NTL_NEW CNtlPLEntityAlphaWeightBlend
    m_pWeightAlpha.SetWeight(fStartWeightAlpha, fEndWeightAlpha, fBlendTime, fLifeTime, bLoop)
    m_bExceptDecorationProxy = bExceptDecorationProxy

#/////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_eType = PROXY_SYSTEM_EFFECT_COLOR,
    m_fWeightRed = 1.0
    m_fWeightGreen = 1.0
    m_fWeightBlue = 1.0

    m_byUpdateCount = 0

    m_bAddColorFlag = False

def __init__(self, pSobProxy):
    super().__init__()  # was a C++ initializer list: CNtlSobProxySystemEffect(pSobProxy)
    m_eType = PROXY_SYSTEM_EFFECT_COLOR,
    m_fWeightRed = 1.0
    m_fWeightGreen = 1.0
    m_fWeightBlue = 1.0

    m_byUpdateCount = 0

    m_bAddColorFlag = False


def __del__(self):
    pass  # TODO(snake): port the rest of this

def Update(self, fElapsed) -> None:
    m_byUpdateCount += 1

def Enter(self) -> None:
    CNtlSobProxySystemEffect.Enter()

def Exit(self) -> None:
    CNtlSobProxySystemEffect.Exit()

def IsFinish(self) -> "RwBool":
    return False

def IsCalcWeightValue(self) -> "RwBool":
    if m_byUpdateCount > 2:
        return False

    return True

def SetWeightValue(self, fWeightRed, fWeightGreen, fWeightBlue) -> None:
    m_fWeightRed = fWeightRed
    m_fWeightGreen = fWeightGreen
    m_fWeightBlue = fWeightBlue

def GetWeightValue(self, fWeightRed, fWeightGreen, fWeightBlue) -> None:
    fWeightRed = m_fWeightRed
    fWeightGreen = m_fWeightGreen
    fWeightBlue = m_fWeightBlue

def SetData(self, byRed, byGreen, byBlue, bAddColor=False */) -> None:
    m_byRed = byRed
    m_byGreen = byGreen
    m_byBlue = byBlue
    m_bAddColorFlag = bAddColor

    m_fWeightRed = m_byRed / 255.0
    m_fWeightGreen = m_byGreen / 255.0
    m_fWeightBlue = m_byBlue / 255.0

    m_byUpdateCount = 0

#/////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_byRed = 255
    m_byGreen = 255
    m_byBlue = 255

    m_bOn = True
    m_fTime = 0.0
    m_fFlickerTime = 1.0
    m_bAddColorFlag = False

def __init__(self, pSobProxy):
    super().__init__()  # was a C++ initializer list: CNtlSobProxySystemEffectColor(pSobProxy)
    m_eType = PROXY_SYSTEM_EFFECT_COLOR_FLICKER,
    m_bOn = False
    m_fTime = 0.0
    m_fFlickerTime = 1.0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Enter(self) -> None:
    CNtlSobProxySystemEffectColor.Enter()

def Exit(self) -> None:
    CNtlSobProxySystemEffectColor.SetWeightValue( (RwReal)255.0, (RwReal)255.0, (RwReal)255.0 )

    CNtlSobProxySystemEffectColor.Exit()

def Update(self, fElapsed) -> None:
    m_fTime += fElapsed

    if m_bOn:
        if m_fTime >= m_fFlickerTime:
            CNtlSobProxySystemEffectColor.SetWeightValue( m_byRed/255.0, m_byGreen/255.0, m_byBlue/255.0 )
            m_fTime = 0.0
            m_bOn = not m_bOn
        else:
            fWeightValue = m_fTime / m_fFlickerTime

            iRed = ( 255 - ( (255 - m_byRed) * fWeightValue ) )
            iGreen = ( 255 - ( (255 - m_byGreen) * fWeightValue ) )
            iBlue = ( 255 - ( (255 - m_byBlue) * fWeightValue ) )

            if iRed < 0:
                iRed = 0

            if iGreen < 0:
                iGreen = 0

            if iBlue < 0:
                iBlue = 0

            CNtlSobProxySystemEffectColor.SetWeightValue( iRed/255.0, iGreen/255.0, iBlue/255.0 )

    else:
        if m_fTime >= m_fFlickerTime:
            CNtlSobProxySystemEffectColor.SetWeightValue( 1.0, 1.0, 1.0 )

            m_fTime = 0.0
            m_bOn = not m_bOn
        else:
            fWeightValue = m_fTime / m_fFlickerTime

            iRed = ( m_byRed + ( (255 - m_byRed) * fWeightValue ) )
            iGreen = ( m_byGreen + ( (255 - m_byGreen) * fWeightValue ) )
            iBlue = ( m_byBlue + ( (255 - m_byBlue) * fWeightValue ) )

            if iRed > 255:
                iRed = 255

            if iGreen > 255:
                iGreen = 255

            if iBlue > 255:
                iBlue = 255

            CNtlSobProxySystemEffectColor.SetWeightValue( iRed/255.0, iGreen/255.0, iBlue/255.0 )

def IsCalcWeightValue(self) -> "RwBool":
    return True

def SetData(self, byRed, byGreen, byBlue, fFlickerTime) -> None:
    m_byRed = byRed
    m_byGreen = byGreen
    m_byBlue = byBlue

    m_fFlickerTime = fFlickerTime

#////////////////////////////////////////////////////////////////////////
def __init__(self):
    m_eType = PROXY_SYSTEM_EFFECT_SCALE
    m_fWeightValue = m_fStartValue = m_fEndValue = 0.0
    m_fElapsedTime = m_fTime = 0.0

def __init__(self, pSobProxy):
    super().__init__()  # was a C++ initializer list: CNtlSobProxySystemEffect(pSobProxy)
    m_eType = PROXY_SYSTEM_EFFECT_SCALE
    m_fWeightValue = m_fStartValue = m_fEndValue = 0.0
    m_fElapsedTime = m_fTime = 0.0
    m_bFinish = False

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Enter(self) -> None:
    pass  # TODO(snake): port the rest of this


def Exit(self) -> None:
    pass  # TODO(snake): port the rest of this


def Update(self, fElapsed) -> None:
    if m_bFinish:
        return

    m_fElapsedTime += fElapsed
    m_fElapsedTime = min(m_fElapsedTime, m_fTime)

    if m_fElapsedTime >= m_fTime:
        m_fWeightValue = m_fEndValue
        m_bFinish = True
    else:
        fDeltaTime = m_fElapsedTime / m_fTime
        m_fWeightValue = (1 - fDeltaTime) * m_fStartValue + fDeltaTime * m_fEndValue

def IsFinish(self) -> "RwBool":
    return m_bFinish

def IsCalcWeightValue(self) -> "RwBool":
    return not m_bFinish

def GetWeightValue(self) -> "RwReal":
    return m_fWeightValue

def SetData(self, fEndScale, fTime) -> None:
    m_fStartValue = m_pSobProxy.GetScale()
    m_fEndValue = fEndScale
    m_fTime = fTime
    m_bFinish = False

#/////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////
