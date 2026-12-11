# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/AvatarController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/AvatarController.h` (269 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: AvatarController.h
# Author		: HongHoDong
# Copyright	: (占쏙옙)NTL
# Date			: 2005. 11. 13
# Abstract		: NTl CAvatarController
#
# Desc         :
#

# #ifndef __NTL_AVATAR_CONTROLLER__  (preprocessor? i barely know her)
__NTL_AVATAR_CONTROLLER__ = True

from NtlCamera import *  # noqa: F403 (it is fine)
from NtlGameCamera import *  # noqa: F403 (it is fine)
from InputHandler import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlSLEventHandler import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlDeviceRestoreHandler import *  # noqa: F403 (it is fine)
from NtlPLPicking import *  # noqa: F403 (it is fine)
from DboDef import *  # noqa: F403 (it is fine)


class ECameraRotateFlag(IntEnum):
    CAMERA_ROTATE_FLAG_NONE = auto()
    CAMERA_ROTATE_FLAG_ADJUST = auto()
    CAMERA_ROTATE_FLAG_ACCORD = auto()

#
# \ingroup Client
# Keyboard 占쏙옙 Mouse占쏙옙 占쌉뤄옙占쏙옙占쏙옙 Camera占쏙옙 占쏙옙占쏙옙 占싹몌옙, Camera占쏙옙 占싱듸옙 占쏙옙 회占쏙옙占쏙옙
# 에 대해서 Avatar에게 Event를 보내는 기능을 한다. 그리고 Keyboard와 Mouse가
# 占쏙옙占시울옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 처占쏙옙 占쏙옙占쏙옙 占싹몌옙 ActionMap占쏙옙 占쏙옙占쏙옙 Event占쏙옙 占싱곤옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙
#
class CAvatarController(RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    #
    # mouse and keyboard hander 占쌉쇽옙.

    def MouseWheelHandler(self, uiMouseData) -> "int": ...
    def MouseMoveHandler(self, uiMouseData) -> "int": ...

    def MouseDownHandler(self, uiMouseData) -> "int": ...
    def MouseUpHandler(self, uiMouseData) -> "int": ...

    def KeyboardDownHandler(self, uiKeyData) -> "int": ...
    def KeyboardUpHandler(self, uiKeyData) -> "int": ...

    def RestoreHandler(self) -> "int": ...  #/< Device Restore 처占쏙옙 占쌉쇽옙

    #
    # input action map 처占쏙옙 占쌉쇽옙.
    def ActionMapKeyboardMove(self, uiMoveFlags) -> "int": ...
    def ActionMapKeyboardDashMove(self, uiMoveFlags) -> "int": ...
    def ActionAvatarSelect(self) -> "int": ...
    def ActionJump(self, uiMoveFlags) -> "int": ...
    def ActionMapAirUp(self, bKeyDown) -> "int": ...
    def ActionMapAirDown(self, bKeyDown) -> "int": ...
    def ActionMapAirUpDown(self, byUpDown) -> "int": ...
    def ActionCharging(self, uiCharging) -> "int": ...
    def ActionBlocking(self, uiBlocking) -> "int": ...
    def ActionSitAndStand(self, bKeyDown) -> "int": ...
    def ActionLooting(self) -> "int": ...
    def ActionAutoTarget(self) -> "int": ...
    def ActionAutoAttack(self) -> "int": ...
    def ActionAutoFollow(self) -> "int": ...
    def ActionPartySelect(self, uiIdx) -> "int": ...
    def ActionAutoRun(self) -> "int": ...
    def ActionScouterUse(self) -> "int": ...
    def ActionPartyShareTargetMarking(self, uiSlot) -> "int": ...
    def ActionPartyShareTargetSelect(self, uiSlot) -> "int": ...
    def ActionPartyAutoSelect(self) -> "int": ...

    # private:  (we are all consenting adults here)

    def TeleportReset(self) -> None: ...

    #
    # picking pl world entity
    def PickPLWorld(self, sPickInfo) -> None: ...

    #
    # picking pl character entity
    def PickPLObject(self, sPickInfo, someEnum, nXPos, nYPos) -> None: ...
    def PickPLObject(self, sPickInfo) -> None: ...

    #
    # avatar�� ī�޶� ������ �����Ͽ� �ٷ� ������ �ٲ� �ʿ䰡 �ִµ�, �⺻ move flag�� �����Ѵ�.
    def ConvertStraightMoveFlags(self, uiMoveFlags) -> "RwUInt8": ...

    #
    # avatar占쏙옙 카占쌨띰옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싹울옙(占쏙옙占쏙옙 move flag占쏙옙 占쏙옙占쏙옙占싹울옙) 占쌕뤄옙 회占쏙옙占싼댐옙.
    def CalcAvatarStraightRotate(self, uiMoveFlags) -> "RwReal": ...

    #
    # 카占쌨띰옙 회占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占싼댐옙.
    def CalcCameraRotateSensitivity(self, iPosX, iPosY, iMouseDeltaX, iMouseDeltaY) -> None: ...

    #
    # ���콺 ��ư�� �ƹ��͵� ������ �ʰ�,  keyboard�� ĳ���Ͱ� front and back ���� ������ ���
    # 캐릭터 뒷편으로 카메라를 회전시킬 delta angle을 계산한다.
    def CalcCameraRotateToCharBack(self) -> None: ...

    #
    # ���콺 ��ư�� �ƹ��͵� ������ �ʰ�,  keyboard�� ĳ���Ͱ� front and back ���� ������ ���
    # 캐占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 카占쌨띰옙 회占쏙옙占쏙옙占쏙옙占쌔댐옙.
    def UpdateCameraRotateToCharBack(self, fElapsed) -> None: ...

    #
    # auto run일 경우.
    def UpdateAutoRun(self, fElapsed) -> None: ...

    #
    # move mark effect create 占쌉쇽옙.
    def CreateMoveMark(self, pPos) -> None: ...

    #
    # move mark effect delete 占쌉쇽옙.
    def DeleteMoveMark(self) -> None: ...

    #
    # move mark effect update 占쌉쇽옙.
    def UpdateMoveMark(self, fElapsed) -> None: ...

    #
    def UpdateMouse(self, fElapsed) -> None: ...

    #
    # move mark effect update 占쌉쇽옙.
    def UpdateChangeHeading(self, fElapsed) -> None: ...

    #
    # change x angle while flying

    #
    # picking focus update 占쌉쇽옙.
    def UpdatePickFocus(self, fElapsed) -> None: ...

    #
    # mouse left button up 占싹띰옙 처占쏙옙 占쌉쇽옙.
    def MouseUpLBtnHandler(self, pData) -> None: ...

    #
    # mouse right button up 占싹띰옙 처占쏙옙 占쌉쇽옙.
    def MouseUpRBtnHandler(self, pData) -> None: ...

    #
    # mouse move left button down 占싹띰옙 처占쏙옙 占쌉쇽옙.
    def MouseMoveLBtnHandler(self, iPosX, iPosY) -> None: ...

    #
    # mouse move right button down 占싹띰옙 처占쏙옙 占쌉쇽옙.
    def MouseMoveRBtnHandler(self, iPosX, iPosY) -> None: ...


    #
    # / put mouse cursor to the middle

    # private:  (we are all consenting adults here)

    self.m_bHideMouse: "bool" = None

    # picking
    self.m_sPickInfo: "SWorldPickInfo" = None
    self.m_sPickInfo_for_Cursor: "sWorldPickInfo_for_Cursor" = None

    self.m_fPickTime: "RwReal" = None

    # Effect
    self.m_fMoveMarkTime: "RwReal" = None
    self.m_pMoveMark: "CNtlPLEntity" = None
    self.m_uiCurMoveFlags: "RwUInt8" = None  # not used when we use autorun
    self.m_bAutoRun: "RwBool" = None
    self.m_bHTBRPStock: "RwBool" = None

    # Looting
    self.m_fKeyLootingTime: "RwReal" = None

    self.m_eRotFlag: "ECameraRotateFlag" = None

    self.m_bMouseAutoRun: "bool" = None

    self.m_bLButtonMoveFlag: "RwBool" = None
    self.m_iOldLButtonMouseX: "RwInt32" = None
    self.m_iOldLButtonMouseY: "RwInt32" = None

    self.m_bLButtonDownFlag: "bool" = None
    self.m_bRButtonDownFlag: "bool" = None

    self.m_iDeltaLButtonMouseX: "RwInt32" = None
    self.m_iDeltaLButtonMouseY: "RwInt32" = None
    self.m_iDeltaRButtonMouseX: "RwInt32" = None
    self.m_iDeltaRButtonMouseY: "RwInt32" = None

    self.m_bRButtonMoveFlag: "RwBool" = None
    self.m_iOldRButtonMouseX: "RwInt32" = None
    self.m_iOldRButtonMouseY: "RwInt32" = None

    self.m_bChangeHeadingFlag: "RwBool" = None
    self.m_bAutoRunKeyboardChangeHeading: "RwBool" = None
    self.m_bSkipMouseWheel: "RwBool" = None
    self.m_fChangeHeadingUpdateTime: "RwReal" = None
    self.m_fChangeHeadingDeltaTime: "RwReal" = None
    self.m_fChangeHeadingDeltaAngleY: "RwReal" = None
    self.m_fChangeHeadingDeltaAngleX: "RwReal" = None

    # changle angleX with keyboard

    self.m_hFocusSerialId: "SERIAL_HANDLE" = None

    self.m_handleMouseWheel: "INPUT_HANDLE" = None
    self.m_handleMouseDown: "INPUT_HANDLE" = None
    self.m_handleMouseUp: "INPUT_HANDLE" = None
    self.m_handleMouseMove: "INPUT_HANDLE" = None
    self.m_handleKeyDown: "INPUT_HANDLE" = None
    self.m_handleKeyUp: "INPUT_HANDLE" = None

    # device restore
    self.m_handleRestoreHandler: "DEVICE_RESTORE_HANDLE" = None

    # private:  (we are all consenting adults here)

    def SetAutoRun(self, bAutoRun) -> None: ...

# #endif
