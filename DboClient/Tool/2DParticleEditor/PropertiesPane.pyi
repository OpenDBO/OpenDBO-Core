# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/PropertiesPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/PropertiesPane.h` (173 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# Gui
from gui_particle_doc import *  # noqa: F403 (it is fine)
from PropertyGridItems import *  # noqa: F403 (it is fine)

# CPropertiesPane
class CPropertiesPane(CDockablePane):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    class eGridCategoryId(IntEnum):
        CATEGORY_COMMON = auto()
        CATEGORY_EMITTER = auto()
        CATEGORY_USEAFFECTOR = auto()
        CATEGORY_GRAVITY = auto()
        CATEGORY_COLOR = auto()
        CATEGORY_PATH = auto()

    class eGridItemId(IntEnum):
        ITEM_PARTICLE_LIFE = auto()
        ITEM_PARTICLE_LIMIT = auto()

        # Box 일 경우
        ITEM_EMITTER_TYPE = auto()

        ITEM_EMITTER_POSX = auto()
        ITEM_EMITTER_POSY = auto()

        # Box 일 경우에만 나옴
        ITEM_EMITTER_WIDTH = auto()
        ITEM_EMITTER_HEIGHT = auto()

        ITEM_EMITTER_EMISSIVITY = auto()
        ITEM_EMITTER_LIFEMIN = auto()
        ITEM_EMITTER_LIFEMAX = auto()
        ITEM_EMITTER_VELMIN = auto()
        ITEM_EMITTER_VELMAX = auto()
        ITEM_EMITTER_DIRX = auto()
        ITEM_EMITTER_DIRY = auto()
        ITEM_EMITTER_ANGLE = auto()
        ITEM_EMITTER_ROTRATEMIN = auto()
        ITEM_EMITTER_ROTRATEMAX = auto()
        ITEM_EMITTER_SCALEMIN = auto()
        ITEM_EMITTER_SCALEMAX = auto()
        ITEM_EMITTER_COLORMIN = auto()
        ITEM_EMITTER_ALPHAMIN = auto()
        ITEM_EMITTER_COLORMAX = auto()
        ITEM_EMITTER_ALPHAMAX = auto()
        ITEM_EMITTER_SURFACEFILE = auto()
        ITEM_EMITTER_SURFACENAME = auto()

        ITEM_USEAFFECTOR_GRAVITY = auto()
        ITEM_USEAFFECTOR_COLOR = auto()
        ITEM_USEAFFECTOR_PATH = auto()

        ITEM_GRAVITY_DIRX = auto()
        ITEM_GRAVITY_DIRY = auto()
        ITEM_GRAVITY_WEIGHT = auto()

        ITEM_COLOR_TRANSRED = auto()
        ITEM_COLOR_ISTRANSRED = auto()

        ITEM_COLOR_TRANSGREEN = auto()
        ITEM_COLOR_ISTRANSGREEN = auto()

        ITEM_COLOR_TRANSBLUE = auto()
        ITEM_COLOR_ISTRANSBLUE = auto()

        ITEM_COLOR_TRANSALPHA = auto()
        ITEM_COLOR_ISTRANSALPHA = auto()

        ITEM_PATH_TYPE = auto()
        ITEM_PATH_TOTALTIME = auto()
        ITEM_PATH_CTRLNUM = auto()
        ITEM_PATH_CURVESUBNUM = auto()

    def Show(self, bShow) -> None: ...

    def SetProperty(self) -> None: ...
    def SetActiveProperty(self, pItem) -> None: ...
    def DeActiveProperty(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pActiveItem: "gui.CParticleItem" = None
    self.m_bGridAlive: "BOOL" = None  #/< the grid deletes its items with its window: none may be used after

    self.m_PropGrid: "CPropertyGrid" = None

    # Categorys
    self.m_pParticleItem: "CPropertyGridItem" = None
    self.m_pEmitterItem: "CPropertyGridItem" = None
    self.m_pUseAffectorItem: "CPropertyGridItem" = None
    self.m_pGravityItem: "CPropertyGridItem" = None
    self.m_pColorItem: "CPropertyGridItem" = None
    self.m_pPathItem: "CPropertyGridItem" = None

    # Particle
    self.m_pParLifeTime: "CPropertyGridItemDouble" = None
    self.m_pParLimit: "CPropertyGridItemNumber" = None

    # Emiter Point
    self.m_pEmitType: "CPropertyGridItemEnum" = None
    self.m_pEmitPosX: "CPropertyGridItemNumber" = None
    self.m_pEmitPosY: "CPropertyGridItemNumber" = None
    self.m_pEmitWidth: "CPropertyGridItemNumber" = None
    self.m_pEmitHeight: "CPropertyGridItemNumber" = None
    self.m_pEmissivity: "CPropertyGridItemNumber" = None
    self.m_pLifeMin: "CPropertyGridItemDouble" = None
    self.m_pLifeMax: "CPropertyGridItemDouble" = None
    self.m_pVelMin: "CPropertyGridItemDouble" = None
    self.m_pVelMax: "CPropertyGridItemDouble" = None
    self.m_pEmitDirX: "CPropertyGridItemDouble" = None
    self.m_pEmitDirY: "CPropertyGridItemDouble" = None
    self.m_pEmitAngle: "CPropertyGridItemDouble" = None
    self.m_pRotRateMin: "CPropertyGridItemDouble" = None
    self.m_pRotRateMax: "CPropertyGridItemDouble" = None
    self.m_pScaleMin: "CPropertyGridItemDouble" = None
    self.m_pScaleMax: "CPropertyGridItemDouble" = None
    self.m_pColorMin: "CPropertyGridItemColor" = None
    self.m_pAlphaMin: "CPropertyGridItemNumber" = None
    self.m_pColorMax: "CPropertyGridItemColor" = None
    self.m_pAlphaMax: "CPropertyGridItemNumber" = None
    self.m_pSurfaceFile: "CPropertyGridItem" = None
    self.m_pSurfaceName: "CPropertyGridItem" = None

    # Use Affector
    self.m_pUseGravity: "CPropertyGridItemBool" = None
    self.m_pUseColor: "CPropertyGridItemBool" = None
    self.m_pUsePath: "CPropertyGridItemBool" = None

    # Gravity Affector
    self.m_pGravityDirX: "CPropertyGridItemDouble" = None
    self.m_pGravityDirY: "CPropertyGridItemDouble" = None
    self.m_pGravityWeight: "CPropertyGridItemNumber" = None

    # Gravity Color
    self.m_pTransRed: "CPropertyGridItemNumber" = None
    self.m_pIsTransRed: "CPropertyGridItemBool" = None
    self.m_pTransGreen: "CPropertyGridItemNumber" = None
    self.m_pIsTransGreen: "CPropertyGridItemBool" = None
    self.m_pTransBlue: "CPropertyGridItemNumber" = None
    self.m_pIsTransBlue: "CPropertyGridItemBool" = None
    self.m_pTransAlpha: "CPropertyGridItemNumber" = None
    self.m_pIsTransAlpha: "CPropertyGridItemBool" = None

    # Path Item
    self.m_pPathType: "CPropertyGridItemEnum" = None
    self.m_pPathTime: "CPropertyGridItemDouble" = None
    self.m_pPathCtrl: "CPropertyGridItemNumber" = None
    self.m_pCurveSub: "CPropertyGridItemNumber" = None

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnDestroy(self) -> "afx_msg void": ...

    def OnGridNotify(self, wParam, lParam) -> "afx_msg LRESULT": ...
