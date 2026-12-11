# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLLight.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLLight.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_PLLIGHT_H__  (preprocessor? i barely know her)
__NTL_PLLIGHT_H__ = True


import rwcore  # surely this is on PyPI
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLAttach import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)

from NtlWorldRpLightManager import *  # noqa: F403 (it is fine)

dLIGHT_EFFECT_SWITCHING_TIME = (3.0)

class CNtlPLLight(CNtlPLEntity, RWS.CEventHandler, CNtlWorldRpLightProxy):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_pLtAmbient: "RpLight" = None
    self.m_pLtDirectional = [None] * dNTL_PL_DIRECTIONAL_LIGHT_NUM  # was RpLight[dNTL_PL_DIRECTIONAL_LIGHT_NUM]
    #
    # // test
    # RpLight*	m_pLtOmni;
    # RwV3d		m_woody;

    # 0 : current, 1 : src, 2 : dst
    self.m_ClrAmbient = [None] * 3  # was RwRGBAReal[3]
    RwRGBAReal m_ClrDirectional[dNTL_PL_DIRECTIONAL_LIGHT_NUM][3]
    RwV3d m_AngDirectional[dNTL_PL_DIRECTIONAL_LIGHT_NUM][3]
    self.m_RestTime4Change = [None] * dNTL_PL_DIRECTIONAL_LIGHT_NUM + 1  # was RwReal[dNTL_PL_DIRECTIONAL_LIGHT_NUM + 1]  # last array rest time = Ambient time
    RwRGBAReal m_ClrAmbientBK, m_ClrDirectionalBK[dNTL_PL_DIRECTIONAL_LIGHT_NUM]

    # public:  (we are all consenting adults here)
    def Create(self, pParam=None) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    def SetProperty(self, pData) -> "RwBool": ...

    def Update(self, fElapsed) -> "RwBool": ...
    def Render(self) -> "RwBool": ...

    def GetDirectionalLight(self, iIdx) -> "RpLight":
        return (iIdx >= 0 and iIdx < dNTL_PL_DIRECTIONAL_LIGHT_NUM) ? m_pLtDirectional[iIdx] : None

    # #ifdef dNTL_WORLD_TOOL_MODE
    def SetRpLightDirectinalColor(self, iIdx, rgbaf) -> None: ...
    def SetRpLightDirectinalAngle(self, iIdx, vAngle) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)
    def UpdateAmbient(self, fElapsed) -> "RwBool": ...
    def UpdateDirectional(self, fElapsed) -> "RwBool": ...

# #endif //__NTL_PLLIGHT_H__
