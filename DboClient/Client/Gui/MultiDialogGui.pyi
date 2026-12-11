# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MultiDialogGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/MultiDialogGui.h` (296 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: MultiDialogGui.h
# Desc: MultiDialogGui
#		 대화와 여러 선택을 할수 있다.
#
# 2006.10.11 Peessi@hitel.net
#
# To Be Desired:
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __MULTI_DIALOG_GUI_H__  (preprocessor? i barely know her)
__MULTI_DIALOG_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from GuiLineTree import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from DboTSCoreDefine import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)

CCommandList = object  # forward declaration (python: "what is a forward declaration")
CCommandNode = object  # forward declaration (python: "what is a forward declaration")
CNtlSobNpc = object  # forward declaration (python: "what is a forward declaration")
CQuestGui = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class sMultiDialogData:
    class BALLOON_TYPE(IntEnum):
        TYPE_NONE = auto()
        TYPE_JUST_NPC_BALLOON = auto()
        TYPE_JUST_QUEST_BALLOON = auto()
        TYPE_NPC_BALLOON = auto()
        TYPE_QUEST_BALLOON = auto()
        TYPE_JUST_MSG = auto()

    def __init__(self, xFFFFFFFF):
        pass
    def Clear(self, arg1) -> "VOID":
        eBalloonType = TYPE_NONE
        bTimeProc = True
        uiQuestID = 0xFFFFFFFF
        wstrText.clear()

    self.eBalloonType: "RwInt32" = None
    self.bTimeProc: "RwBool" = None

    # Quest Balloon 용 데이터
    self.uiQuestID: "RwUInt32" = None
    # Quest Balloon, NPC Balloon 용 데이터
    self.wstrText: "str" = None

class CMultiDialogGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    #! Enum
    class DLGTYPE(IntEnum):
        TYPE_NONE = auto()
        TYPE_NPCTALK = auto()
        TYPE_QUESTCAT = auto()
        TYPE_USERSELECT = auto()
        TYPE_NPCQUESTTALK = auto()
        TYPE_OBJQUESTTALK = auto()
        TYPE_SERVERSELECT = auto()
        TYPE_GAMBLE = auto()

    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, pQuestGui) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def PositionAlign(self, nScreenWidth, nScreenHeight) -> "VOID": ...

    def SetDialogType(self, eType) -> "VOID":
        m_eDlgType = eType
    def GetDialogType(self, arg1) -> "DLGTYPE":
        return m_eDlgType
    def SetTargetSerial(self, uiSerial) -> "VOID":
        m_hTargetSerialID = uiSerial
    def GetTargetSerial(self, arg1) -> "RwUInt32":
        return m_hTargetSerialID

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def SendTriggerAction(self, pTriggerList, eEventGenType, uiOwnerID) -> "VOID": ...
    def ReserveDialog(self, wstrText, uiQuestID, eType, bTimeProc) -> "VOID": ...
    def ReserveDialog(self, wstrText, eType, bTimeProc) -> "VOID": ...

    def SetMsgBox(self, wstrText) -> "VOID": ...

    #! Callback
    #gui::CSlot		m_slotClickExitButton;
    self.m_slotCaptureMouseDown: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None

    self.m_slotMsgResize: "gui.CSlot" = None
    self.m_slotMsgMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    #VOID	OnClickExitButton( gui::CComponent* pComponent );
    def OnCaptureMouseDown(self, key) -> "VOID": ...
    def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID": ...

    def OnMsgResize(self, nOldCX, nOldCY) -> "VOID": ...
    def OnMsgMove(self, nOldX, nOldY) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...

    #! Variables
    self.m_pCommandList: "CCommandList" = None
    self.m_pstbMsg: "gui.CStaticBox" = None  # 타겟이 지정되지 않은 경우 메세지 출력.
    self.m_MsgBackImage: "CWindowby3" = None

    self.m_hTargetSerialID: "RwUInt32" = None
    self.m_pQuestGui: "CQuestGui" = None

    self.m_eDlgType: "DLGTYPE" = None

    self.m_stMultiDialogData: "sMultiDialogData" = None

class CCommandList(CGuiLineTree):
    # public:  (we are all consenting adults here)
    #! enum
    enum COMMAND_ID { MERCHANT_COMMAND, SKILLTRAINER_COMMAND, BANKER_COMMAND, BUY_BANK_COMMAND, QUEST_COMMAND, UPGRADE_COMMAND, GUILD_COMMAND, TMQ_COMMAND,
    UD_COMMAND,
    GUILD_MAKE, GUILD_DISSOLVE, GUILD_CANCEL_DISSOLVE, GUILD_POINTUSE, GUILD_CHANGE_NAME,
    GUILD_CONTRIBUTION_ZENNY, GUILD_BANK_COMMAND, BUDOHSI_MERCHANT_COMMAND,

    EVENT_ITEM_EXCHANGE_COMMAND,
    EVENT_REWARD_COMMAND,

    # Dojo
    GUILD_DOJO_ESTABLISHMENT, GUILD_DOJO_INFO, GUILD_DOJO_POINTUSE,
    GUILD_DOJO_ACCOUNT, GUILD_DOGI,

    # guild contribution
    GUILD_CONTRIBUTION_CONTRIBUTION_50000,
    GUILD_CONTRIBUTION_CONTRIBUTION_100000, GUILD_CONTRIBUTION_CONTRIBUTION_500000,
    GUILD_CONTRIBUTION_CONTRIBUTION_1000000, GUILD_CONTRIBUTION_CONTRIBUTION_10000000,

    # guild function start
    GUILDFUNCTION_MAX_MEMBER_30, GUILDFUNCTION_MAX_SECOND_MASTER_1,
    GUILDFUNCTION_NOTICE_BOARD, GUILDFUNCTION_POST,
    GUILDFUNCTION_WAREHOUSE, GUILDFUNCTION_MAX_MEMBER_50,
    GUILDFUNCTION_MAX_SECOND_MASTER_2, GUILDFUNCTION_MAX_MEMBER_70,
    GUILDFUNCTION_MAX_MEMBER_90, GUILDFUNCTION_MAX_SECOND_MASTER_3,
    GUILDFUNCTION_CAN_SET_EMBLEM, GUILDFUNCTION_MAX_MEMBER_110,
    GUILDFUNCTION_MAX_MEMBER_130, GUILDFUNCTION_MAX_SECOND_MASTER_4,
    GUILDFUNCTION_CAN_HAVE_DOJO, GUILDFUNCTION_CAN_USE_DOJO_TELEPORT,
    GUILDFUNCTION_MAX_MEMBER_150, GUILDFUNCTION_DOJO_UPGRADE_1,
    GUILDFUNCTION_CAN_MAKE_DOGI, GUILDFUNCTION_CAN_CHANGE_EMBLEM,
    GUILDFUNCTION_DOJO_UPGRADE_2, GUILDFUNCTION_TENKAICHI_SEED,
    GUILDFUNCTION_MAX_MEMBER_170, GUILDFUNCTION_DOJO_UPGRADE_3,
    GUILDFUNCTION_DOJO_QUEST_1, GUILDFUNCTION_DOJO_MIX_RATE_UP_1,
    GUILDFUNCTION_MAX_MEMBER_190, GUILDFUNCTION_DOJO_UPGRADE_4,
    GUILDFUNCTION_DOJO_UPGRADE_5, GUILDFUNCTION_DOJO_QUEST_2,
    GUILDFUNCTION_DOJO_VEHICLE, GUILDFUNCTION_DOJO_UPGRADE_6,
    GUILDFUNCTION_CAN_HAVE_BOOK, GUILDFUNCTION_DOJO_UPGRADE_7,
    GUILDFUNCTION_DOJO_MIX_RATE_UP_2,
    # guild function end

    PORTAL_COMMAND, GAMBLE_BUY_COMMNAD, CCBD_COMMAND,

    # HoipoiMix Command
    HOIPOIMIX_CREATE_COMMAND,

    DWC_COMMAND,
    DWC_INFO_COMMAND,

    SMITH_CHANGE_BATTLE_ATTRIBUTE_COMMAND,
    SMITH_TRANSFER_ITEM_GRADE,
    SMITH_DISASSEMBLE_COMMAND,

    ITEM_SEAL_COMMAND,

    BUY_PUBLIC_BAG = 0xFFFFFFFE, EXIT_COMMAND = 0xFFFFFFFF,
    GUILDFUNCTION_START = GUILDFUNCTION_MAX_MEMBER_30}

    #! Constructor & Destructor
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    def Create(self, rect, pParent, nLineHeight, nLineMargin, nChildXMargin, nScrollBarWidth, pOwnerGui) -> "RwBool": ...
    def RegistCommand(self, nID, ucJob=0xFF) -> "VOID": ...  # NPC Table에서 읽어올 Command
    def RegistQuestCommand(self, nTextID, nTCIDz) -> "VOID": ...  # Quest에서 날라올 Command
    def RegistServerSelectCommand(self, nID, pText, wCurrentUserCount) -> "VOID": ...  # Server Select Command
    def RegistExitCommand(self, eNodeType) -> "VOID": ...  # 어떤 곳에서든 쓰일 Exit Command

    #! Attribute
    def GetID(self, arg1) -> "RwUInt32": ...
    def GetInputType(self, arg1) -> "RwUInt8": ...
    def GetTSKey(self, arg1) -> "sTS_KEY": ...
    def GetTCUnit(self, arg1) -> "CNtlTCUnit": ...
    def GetOwnerGui(self, arg1) -> "CMultiDialogGui":
        return m_pOwnerGui

    def SetID(self, uiId) -> "VOID": ...
    def SetInputType(self, byInputType) -> "VOID": ...
    def SetTSKey(self, TSKey) -> "VOID": ...
    def SetTCUnit(self, pTCUnit) -> "VOID": ...

    #! Operation
    def SelfClearNodes(self, arg1) -> "VOID": ...
    def SendQuest(self, arg1) -> "VOID": ...
    def TriggerObjectSendQuest(self) -> None: ...
    def SendGuild(self, arg1) -> "VOID": ...
    def SendGuildPoint(self, arg1) -> "VOID": ...
    def SendGuildContribution(self, arg1) -> "VOID": ...
    def SendBuyBankMenu(self, arg1) -> "VOID": ...

    def SendUserSelect(self, nSelectID, bResult) -> "VOID": ...

    # private:  (we are all consenting adults here)
    #! Implementation
    def ClearState_No(self, arg1) -> "VOID": ...
    def ClearState_Just(self, arg1) -> "VOID": ...
    def ClearState_ClearAndMakeQuest(self, arg1) -> "VOID": ...
    def ClearState_ClearAndMakeGuildMenu(self, arg1) -> "VOID": ...
    def ClearState_ClearAndMakeGuildPointMenu(self, arg1) -> "VOID": ...
    def ClearState_ClearAndMakeGuildContributionMenu(self, arg1) -> "VOID": ...
    def ClearState_ClearAndMakeBuyBankMenu(self, arg1) -> "VOID": ...


    #! Callback
    def OnClear(self, arg1) -> "VOID": ...  # Clear를 위함.

    self.m_slotPaint: "gui.CSlot" = None

    def VOID(self, ClearProc): ...

    self.m_uiId: "RwUInt32" = None  # Resources to pass to Quest.
    self.m_byInputType: "RwUInt8" = None

    self.m_TSKey: "sTS_KEY" = None
    self.m_pTCUnit: "CNtlTCUnit" = None

    self.m_pOwnerGui: "CMultiDialogGui" = None

class CCommandNode(CGuiLineTreeNode):
    # public:  (we are all consenting adults here)
    #! typedef
    enum NODE_TYPE { MULTIDIALOG_NODE, QUESTCATALOG_NODE, QUESTDIALOG_NODE, BRANCHDIALOG_NODE, GUILD_MODE, GUILDPOINT_MODE,
    GUILDCONTRIBUTION_MODE, BUYBANK_MODE, SERVERSELECT_MODE }
    #! Constructor & Destructor
    def __init__(self, pTree, nID, surface, wstrText, eType): ...
    def __init__(self, pTree, nID, surface, wstrText, eType): ...
    def __init__(self, pTree, nID, surface, nTextID): ...
    def __init__(self, pTree, nID, surface, sData): ...
    def __del__(self, arg1): ...

    # protected:  (we are all consenting adults here)
    #! Override
    def ShowProc(self, arg1) -> "VOID": ...
    def HideProc(self, arg1) -> "VOID": ...

    #! Callback
    def OnClickCommand(self, pComponent) -> "VOID": ...
    def OnPressedCommand(self, pComponent) -> "VOID": ...
    def OnReleasedCommand(self, pComponent) -> "VOID": ...

    self.m_slotClickCommand: "gui.CSlot" = None
    self.m_slotPressedCommand: "gui.CSlot" = None
    self.m_slotReleasedCommand: "gui.CSlot" = None

    #! Variable
    self.m_pbtnCommand: "gui.CButton" = None
    self.m_ppnlIcon: "gui.CPanel" = None

    self.m_posIcon: "CPos" = None

    self.m_eNodeType: "NODE_TYPE" = None

    self.m_sData: "sQUEST_INFO" = None

class CServerSelectNode(CGuiLineTreeNode):
    # public:  (we are all consenting adults here)
    def __init__(self, pTree, nID, pText, nCurrentUserCount): ...
    def __del__(self, arg1): ...

    # protected:  (we are all consenting adults here)
    #! Override
    def ShowProc(self, arg1) -> "VOID": ...
    def HideProc(self, arg1) -> "VOID": ...

    #! Callback
    def OnClickCommand(self, pComponent) -> "VOID": ...
    def OnPressedCommand(self, pComponent) -> "VOID": ...
    def OnReleasedCommand(self, pComponent) -> "VOID": ...

    self.m_slotClickCommand: "gui.CSlot" = None
    self.m_slotPressedCommand: "gui.CSlot" = None
    self.m_slotReleasedCommand: "gui.CSlot" = None

    #! Variable
    self.m_pbtnCommand: "gui.CButton" = None
    self.m_ppnlIcon: "gui.CPanel" = None
    self.m_ppnlUserCountBack: "gui.CPanel" = None
    self.m_ppgbUserCount: "gui.CProgressBar" = None

    self.m_posIcon: "CPos" = None
    self.m_posUserCount: "CPos" = None

# #endif//__MULTI_DIALOG_GUI_H__
