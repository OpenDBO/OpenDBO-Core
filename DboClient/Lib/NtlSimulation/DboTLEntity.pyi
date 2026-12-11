# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTLEntity.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTLEntity.h` (883 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DboTLEntity.h
# Author		: JeongHo, Rho
# Copyright		: (주)NTL
# Date			: 2008. 4. 22
# Abstract		:
#
# Desc         :
#


# #ifndef __DBO_TL_ENTITY_H__  (preprocessor? i barely know her)
__DBO_TL_ENTITY_H__ = True


from ceventhandler import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLEntity
#
#////////////////////////////////////////////////////////////////////////


class CDboTLEntity:
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bFinish: "RwBool" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_bFinish = False
    def __del__(self):
        return

    # Operations
    # public:  (we are all consenting adults here)
    def IsFinish(self) -> "RwBool":
        return m_bFinish

    def Enter(self) -> None:
        return
    def Update(self, fElapsedTime) -> None:
        return
    def Leave(self) -> None:
        return

    def HandleEvents(self, pMsg) -> None:
        return


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLSyncGroup
#
#////////////////////////////////////////////////////////////////////////


class CDboTLSyncGroup(CDboTLEntity):
    # Declarations
    # public:  (we are all consenting adults here)
    listdef_Child_List = list

    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_defChildEntities: "listdef_Child_List" = None

    # Operations
    # public:  (we are all consenting adults here)
    def IsFinish(self) -> "RwBool": ...

    def Enter(self) -> None: ...
    def Update(self, fElapsedTime) -> None: ...
    def Leave(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)
    def PushChildEntity(self, pEntity) -> None: ...
    def ClearChildEntityList(self) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLPause
#
#////////////////////////////////////////////////////////////////////////


class CDboTLPause(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_fPauseTime: "RwReal" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_fPauseTime = RwRealMAXVAL

    # Operations
    # public:  (we are all consenting adults here)
    def Update(self, fElapsedTime) -> None: ...

    # public:  (we are all consenting adults here)
    def SetPauseTime(self, fPauseTime) -> None:
        m_fPauseTime = fPauseTime


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLDefaultSkin
#
#////////////////////////////////////////////////////////////////////////


class CDboTLDefaultSkin(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    # Font 관련
    self.m_strFontName: "str" = None
    self.m_rgbFontBackColor: "RwRGBA" = None
    self.m_rgbFontColor: "RwRGBA" = None
    self.m_nFontSize: "RwInt32" = None
    self.m_uiFontAllign: "RwUInt32" = None
    self.m_vFontOffset: "RwV2d" = None

    # Message layer 관련
    self.m_vMsgLayerOffset: "RwV2d" = None

    # Ok 관련
    self.m_vOkOffset: "RwV2d" = None

    # Image 관련
    self.m_vIMGOffset: "RwV2d" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    # Font 관련
    def SetFontName(self, pFontName) -> None:
        m_strFontName = pFontName
    def SetFontBackColor(self, rgbFontBackColor) -> None:
        m_rgbFontBackColor = rgbFontBackColor
    def SetFontColor(self, rgbFontColor) -> None:
        m_rgbFontColor = rgbFontColor
    def SetFontSize(self, nFontSize) -> None:
        m_nFontSize = nFontSize
    def SetFontAllign(self, uiFontAllign) -> None:
        m_uiFontAllign = uiFontAllign
    def SetFontOffset(self, vFontOffset) -> None:
        m_vFontOffset = vFontOffset

    # Msg layer 관련
    def SetMsgLayerOffset(self, vMsgLayerOffset) -> None:
        m_vMsgLayerOffset = vMsgLayerOffset

    # Ok 관련
    def SetOkOffset(self, vOkOffset) -> None:
        m_vOkOffset = vOkOffset

    # Image 관련
    def SetIMGOffset(self, vIMGOffset) -> None:
        m_vIMGOffset = vIMGOffset


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLGuideMsg_Show
#
#////////////////////////////////////////////////////////////////////////


class CDboTLGuideMsg_Show(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiTextTblIdx: "RwUInt32" = None
    self.m_fFadeInTime: "RwReal" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_uiTextTblIdx = 0xffffffff
        m_fFadeInTime = 0.

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Update(self, fElapsedTime) -> None: ...

    # public:  (we are all consenting adults here)
    def SetTextTblIdx(self, uiTextTblIdx) -> None:
        m_uiTextTblIdx = uiTextTblIdx
    def SetFadeInTime(self, fFadeInTime) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLGuideMsg_Hide
#
#////////////////////////////////////////////////////////////////////////


class CDboTLGuideMsg_Hide(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiTextTblIdx: "RwUInt32" = None
    self.m_fFadeOutTime: "RwReal" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_uiTextTblIdx = 0xffffffff
        m_fFadeOutTime = 0.

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Update(self, fElapsedTime) -> None: ...

    # public:  (we are all consenting adults here)
    def SetTextTblIdx(self, uiTextTblIdx) -> None:
        m_uiTextTblIdx = uiTextTblIdx
    def SetFadeOutTime(self, fFadeOutTime) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLGuideMsg_ChangeColor
#
#////////////////////////////////////////////////////////////////////////


class CDboTLGuideMsg_ChangeColor(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiTextTblIdx: "RwUInt32" = None
    self.m_rgbFontBackColor: "RwRGBA" = None
    self.m_rgbFontColor: "RwRGBA" = None
    self.m_fFadeInOutTime: "RwReal" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Update(self, fElapsedTime) -> None: ...

    # public:  (we are all consenting adults here)
    def SetTextTblIdx(self, uiTextTblIdx) -> None:
        m_uiTextTblIdx = uiTextTblIdx
    def SetFontBackColor(self, rgbFontBackColor) -> None:
        m_rgbFontBackColor = rgbFontBackColor
    def SetFontColor(self, rgbFontColor) -> None:
        m_rgbFontColor = rgbFontColor
    def SetFadeInOutTime(self, fFadeInOutTime) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLGuideIMG_Show
#
#////////////////////////////////////////////////////////////////////////


class CDboTLGuideIMG_Show(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_strIMGName: "str" = None
    self.m_fFadeInTime: "RwReal" = None
    self.m_fSizeRate: "RwReal" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_fFadeInTime = 0.

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Update(self, fElapsedTime) -> None: ...

    # public:  (we are all consenting adults here)
    def SetIMGName(self, pIMGName) -> None:
        m_strIMGName = pIMGName
    def SetFadeInTime(self, fFadeInTime) -> None: ...
    def SetSizeRate(self, fSizeRate) -> None:
        m_fSizeRate = fSizeRate


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLGuideIMG_Hide
#
#////////////////////////////////////////////////////////////////////////


class CDboTLGuideIMG_Hide(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_strIMGName: "str" = None
    self.m_fFadeOutTime: "RwReal" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_fFadeOutTime = 0.

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Update(self, fElapsedTime) -> None: ...

    # public:  (we are all consenting adults here)
    def SetIMGName(self, pIMGName) -> None:
        m_strIMGName = pIMGName
    def SetFadeOutTime(self, fFadeOutTime) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLGuideIMGOk_Show
#
#////////////////////////////////////////////////////////////////////////


class CDboTLGuideIMGOk_Show(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_fFadeInTime: "RwReal" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_fFadeInTime = 0.

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Update(self, fElapsedTime) -> None: ...

    # public:  (we are all consenting adults here)
    def SetFadeInTime(self, fFadeInTime) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLGuideIMGOk_Hide
#
#////////////////////////////////////////////////////////////////////////


class CDboTLGuideIMGOk_Hide(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_fFadeOutTime: "RwReal" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_fFadeOutTime = 0.

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def Update(self, fElapsedTime) -> None: ...

    # public:  (we are all consenting adults here)
    def SetFadeOutTime(self, fFadeOutTime) -> None: ...

#////////////////////////////////////////////////////////////////////////
#
#	CDboTLCheckPoint
#
#////////////////////////////////////////////////////////////////////////


class CDboTLCheckPoint(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_vTargetPos: "RwV3d" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        return

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetTargetPos(self, vTargetPos) -> None:
        m_vTargetPos = vTargetPos


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLUIIndicator_Show
#
#////////////////////////////////////////////////////////////////////////


class CDboTLUIIndicator_Show(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiTLIndicatorType: "RwUInt32" = None
    self.m_strFlashName: "str" = None
    self.m_vFocusOffPos: "RwV2d" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetTLWindowType(self, uiTLIndicatorType) -> None:
        m_uiTLIndicatorType = uiTLIndicatorType
    def SetFlashName(self, pcText) -> None:
        m_strFlashName = pcText
    def SetTLFocusOffsetPos(self, vFocusOffPos) -> None:
        m_vFocusOffPos = vFocusOffPos


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLUIIndicator_Hide
#
#////////////////////////////////////////////////////////////////////////


class CDboTLUIIndicator_Hide(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiTLIndicatorType: "RwUInt32" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_uiTLIndicatorType = 0xffffffff

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetTLWindowType(self, uiTLIndicatorType) -> None:
        m_uiTLIndicatorType = uiTLIndicatorType


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLMouseInputLock
#
#////////////////////////////////////////////////////////////////////////


class CDboTLMouseInputLock(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiMouseInputType: "RwUInt32" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_uiMouseInputType = 0

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetTLMouseInputType(self, uiMouseInputType) -> None:
        m_uiMouseInputType = uiMouseInputType


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLMouseInputUnlock
#
#////////////////////////////////////////////////////////////////////////


class CDboTLMouseInputUnlock(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiMouseInputType: "RwUInt32" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_uiMouseInputType = 0

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetTLMouseInputType(self, uiMouseInputType) -> None:
        m_uiMouseInputType = uiMouseInputType


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLKeyboardInputLock
#
#////////////////////////////////////////////////////////////////////////


class CDboTLKeyboardInputLock(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiKeyboardInputType: "RwUInt32" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_uiKeyboardInputType = 0

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetTLKeyboardInputType(self, uiKeyboardInputType) -> None:
        m_uiKeyboardInputType = uiKeyboardInputType


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLKeyboardInputUnlock
#
#////////////////////////////////////////////////////////////////////////


class CDboTLKeyboardInputUnlock(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiKeyboardInputType: "RwUInt32" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_uiKeyboardInputType = 0

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetTLKeyboardInputType(self, uiKeyboardInputType) -> None:
        m_uiKeyboardInputType = uiKeyboardInputType


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLActionMapBackup
#
#////////////////////////////////////////////////////////////////////////


class CDboTLActionMapBackup(CDboTLEntity):
    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLActionMapRestore
#
#////////////////////////////////////////////////////////////////////////


class CDboTLActionMapRestore(CDboTLEntity):
    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLExcuteQuest
#
#////////////////////////////////////////////////////////////////////////


class CDboTLExcuteQuest(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_tQuestID: "RwUInt16" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_tQuestID = 0xffff

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetQuestID(self, tQuestID) -> None:
        m_tQuestID = tQuestID


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLBroadMsg
#
#////////////////////////////////////////////////////////////////////////


class CDboTLBroadMsg(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiNPCTblIdx: "RwUInt32" = None
    self.m_uiSpeechTblIdx: "RwUInt32" = None
    self.m_fRemainTime: "RwReal" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetNPCTableIndex(self, uiNPCTblIdx) -> None:
        m_uiNPCTblIdx = uiNPCTblIdx
    def SetSpeechTableIndex(self, uiSpeechTblIdx) -> None:
        m_uiSpeechTblIdx = uiSpeechTblIdx
    def SetRemainTime(self, fRemainTime) -> None:
        m_fRemainTime = fRemainTime


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLAttackLock
#
#////////////////////////////////////////////////////////////////////////


class CDboTLAttackLock(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiAttackType: "RwUInt32" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_uiAttackType = 0

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetAttackType(self, uiAttackType) -> None:
        m_uiAttackType = uiAttackType


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLAttackUnlock
#
#////////////////////////////////////////////////////////////////////////


class CDboTLAttackUnlock(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiAttackType: "RwUInt32" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_uiAttackType = 0

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetAttackType(self, uiAttackType) -> None:
        m_uiAttackType = uiAttackType


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLPlayCinematic
#
#////////////////////////////////////////////////////////////////////////


class CDboTLPlayCinematic(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_strLuaFuncName: "str" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        return

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetLuaFuncName(self, pLuaFuncName) -> None:
        m_strLuaFuncName = pLuaFuncName


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLPlaySound
#
#////////////////////////////////////////////////////////////////////////


class CDboTLPlaySound(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_strSoundName: "str" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        return

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetSoundName(self, pSoundName) -> None:
        m_strSoundName = pSoundName


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLPlayCamera
#
#////////////////////////////////////////////////////////////////////////


class CDboTLPlayCamera(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiCameraType: "RwUInt32" = None
    self.m_uiTblIdx: "RwUInt32" = None
    self.m_vTargetPos: "RwV3d" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Operations
    # public:  (we are all consenting adults here)
    def Update(self, fElapsedTime) -> None: ...

    # public:  (we are all consenting adults here)
    def SetCameraType(self, uiCameraType) -> None:
        m_uiCameraType = uiCameraType
    def SetCameraData(self, uiTblIdx) -> None:
        m_uiTblIdx = uiTblIdx
    def SetCameraData(self, vTargetPos) -> None:
        m_vTargetPos = vTargetPos


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLSoundOnOff
#
#////////////////////////////////////////////////////////////////////////


class CDboTLSoundOnOff(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bSoundOn: "RwBool" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    def SetSoundOnOff(self, bSoundOn) -> None:
        m_bSoundOn = bSoundOn


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLCondition
#
#////////////////////////////////////////////////////////////////////////


class CDboTLCondition(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_uiCondType: "RwUInt32" = None
    self.m_uiParam1: "RwUInt32" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_uiCondType = 0xffffffff
        m_uiParam1 = 0xffffffff

    # Operations
    # public:  (we are all consenting adults here)
    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)
    def SetConditionType(self, uiCondType) -> None:
        m_uiCondType = uiCondType
    def SetParam1(self, uiParam1) -> None:
        m_uiParam1 = uiParam1


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLCondition
#
#////////////////////////////////////////////////////////////////////////


class CDboTLDialogMove(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bDisableDialogMoveOption: "RwBool" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        m_bDisableDialogMoveOption = False

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...
    def DisableDialogMoveOption(self, bDisableDialogMoveOption) -> None:
        m_bDisableDialogMoveOption = bDisableDialogMoveOption


#////////////////////////////////////////////////////////////////////////
#
#	CDboTLEnableSkip
#
#////////////////////////////////////////////////////////////////////////


class CDboTLEnableSkip(CDboTLEntity):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_bEnableSkip: "RwBool" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_bEnableSkip(FALSE)

    # Operations
    # public:  (we are all consenting adults here)
    def Enter(self) -> None: ...

    # public:  (we are all consenting adults here)
    def EnableSkip(self, bEnableSkip) -> None:
        m_bEnableSkip = bEnableSkip


# #endif
