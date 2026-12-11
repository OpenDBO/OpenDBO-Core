# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GameGuiGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/GameGuiGroup.h` (314 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: GameGuiGroup.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 20
# Abstract		: DBO Game stage gui group.
#
# Desc         :
#

# #ifndef __GAME_GUI_GROUP_H__  (preprocessor? i barely know her)
__GAME_GUI_GROUP_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from gui_precomp import *  # noqa: F403 (it is fine)

CHpGui = object  # forward declaration (python: "what is a forward declaration")
CChatGui = object  # forward declaration (python: "what is a forward declaration")
CInventoryGui = object  # forward declaration (python: "what is a forward declaration")
CQuickSlotGui = object  # forward declaration (python: "what is a forward declaration")
CExpGui = object  # forward declaration (python: "what is a forward declaration")
CMainMenuGroup = object  # forward declaration (python: "what is a forward declaration")
CESCMenuGui = object  # forward declaration (python: "what is a forward declaration")
CMinimapGui = object  # forward declaration (python: "what is a forward declaration")
CTargetHpGui = object  # forward declaration (python: "what is a forward declaration")
CMsgBoxGui = object  # forward declaration (python: "what is a forward declaration")
CStatusWindowGui = object  # forward declaration (python: "what is a forward declaration")
CBagSlotGui = object  # forward declaration (python: "what is a forward declaration")
CSkillCustomizeGui = object  # forward declaration (python: "what is a forward declaration")
CPopupMenuGui = object  # forward declaration (python: "what is a forward declaration")
CCalcPopupGui = object  # forward declaration (python: "what is a forward declaration")
CTradeCart = object  # forward declaration (python: "what is a forward declaration")
CNPCShop = object  # forward declaration (python: "what is a forward declaration")
CScouterMeasureDlgGui = object  # forward declaration (python: "what is a forward declaration")
CScouterPCInfoViewerGui = object  # forward declaration (python: "what is a forward declaration")
CSubGaugeGui = object  # forward declaration (python: "what is a forward declaration")
CCommunityGui = object  # forward declaration (python: "what is a forward declaration")
CQuestGui = object  # forward declaration (python: "what is a forward declaration")
CItemChangeBattleAttributeGui = object  # forward declaration (python: "what is a forward declaration")
CWarehouseBarGui = object  # forward declaration (python: "what is a forward declaration")
CWarehouseGui = object  # forward declaration (python: "what is a forward declaration")
CWarehouseCommonGui = object  # forward declaration (python: "what is a forward declaration")
CCautionNotifyGui = object  # forward declaration (python: "what is a forward declaration")
CTerritoryNotifyGui = object  # forward declaration (python: "what is a forward declaration")
CPublicNotifyGui = object  # forward declaration (python: "what is a forward declaration")
CActionNotifyGui = object  # forward declaration (python: "what is a forward declaration")
CGroupNotifyGui = object  # forward declaration (python: "what is a forward declaration")
CWorldMapGui = object  # forward declaration (python: "what is a forward declaration")
COptionWindowGui = object  # forward declaration (python: "what is a forward declaration")
CHelpWindowGui = object  # forward declaration (python: "what is a forward declaration")
CHelpWindowGuiByEvent = object  # forward declaration (python: "what is a forward declaration")
CDropItemInfoGuiList = object  # forward declaration (python: "what is a forward declaration")
CDropItemInfoGui = object  # forward declaration (python: "what is a forward declaration")
CSideIconGui = object  # forward declaration (python: "what is a forward declaration")
CPrivateShopGui = object  # forward declaration (python: "what is a forward declaration")
CPrivateShopCartGui = object  # forward declaration (python: "what is a forward declaration")
CRBBoardGui = object  # forward declaration (python: "what is a forward declaration")
#class CRBChallengeGui;
CTMQBoardGui = object  # forward declaration (python: "what is a forward declaration")
CUltimateDungeonGui = object  # forward declaration (python: "what is a forward declaration")
CMailSystemGui = object  # forward declaration (python: "what is a forward declaration")
CMailSystemReadGui = object  # forward declaration (python: "what is a forward declaration")
CCinematicGui = object  # forward declaration (python: "what is a forward declaration")
CBackboardGui = object  # forward declaration (python: "what is a forward declaration")
CPortalGui = object  # forward declaration (python: "what is a forward declaration")
CObjectClickGui = object  # forward declaration (python: "what is a forward declaration")
CFlashNotifyGui = object  # forward declaration (python: "what is a forward declaration")
CFriendListGui = object  # forward declaration (python: "what is a forward declaration")
CInterfaceShakeGui = object  # forward declaration (python: "what is a forward declaration")
CRankBoardGui = object  # forward declaration (python: "what is a forward declaration")
CCommuTargetGui = object  # forward declaration (python: "what is a forward declaration")
CTimeNotifyGui = object  # forward declaration (python: "what is a forward declaration")
CSideDialogControlGui = object  # forward declaration (python: "what is a forward declaration")
CTutorialDialogFocus = object  # forward declaration (python: "what is a forward declaration")
CTutorialExampleGui = object  # forward declaration (python: "what is a forward declaration")
CTutorialMessageGui = object  # forward declaration (python: "what is a forward declaration")
CTutorialConfirmGui = object  # forward declaration (python: "what is a forward declaration")
CTBGambleResultGui = object  # forward declaration (python: "what is a forward declaration")
CChannelChangeGui = object  # forward declaration (python: "what is a forward declaration")
CGroupChatManager = object  # forward declaration (python: "what is a forward declaration")
CGMChatGui = object  # forward declaration (python: "what is a forward declaration")
CPetitionGui = object  # forward declaration (python: "what is a forward declaration")
CPetitionSatisfaction = object  # forward declaration (python: "what is a forward declaration")
CBroadCastGui = object  # forward declaration (python: "what is a forward declaration")
CBroadCastSystem = object  # forward declaration (python: "what is a forward declaration")
CPartyMenu = object  # forward declaration (python: "what is a forward declaration")
CNameNotifyGui = object  # forward declaration (python: "what is a forward declaration")
CSkillAbilitySetGui = object  # forward declaration (python: "what is a forward declaration")
CSkillAbilityUseGui = object  # forward declaration (python: "what is a forward declaration")
CSkillHTBRpResult = object  # forward declaration (python: "what is a forward declaration")
CSkillHtbRpUse = object  # forward declaration (python: "what is a forward declaration")
CVehicleGui = object  # forward declaration (python: "what is a forward declaration")
CDeveloperPreviewGui = object  # forward declaration (python: "what is a forward declaration")
CDojoInfoGui = object  # forward declaration (python: "what is a forward declaration")
CDogiGui = object  # forward declaration (python: "what is a forward declaration")
CDojoUpradeGui = object  # forward declaration (python: "what is a forward declaration")
CScrambleStatusGui = object  # forward declaration (python: "what is a forward declaration")
CScrambleNotifyGui = object  # forward declaration (python: "what is a forward declaration")
CNetMarblePCBangGui = object  # forward declaration (python: "what is a forward declaration")
CNetPyShopGui = object  # forward declaration (python: "what is a forward declaration")
CNetPyShopCartGui = object  # forward declaration (python: "what is a forward declaration")
CGiftShopGui = object  # forward declaration (python: "what is a forward declaration")
CGiftShopCartGui = object  # forward declaration (python: "what is a forward declaration")
CDBScrambleConfirmGui = object  # forward declaration (python: "what is a forward declaration")
CDeliberationRankContainer = object  # forward declaration (python: "what is a forward declaration")
CCommercialExtendGui = object  # forward declaration (python: "what is a forward declaration")
CItemBindSealingGui = object  # forward declaration (python: "what is a forward declaration")
CHLShopGui = object  # forward declaration (python: "what is a forward declaration")
CYardratWarehouseGui = object  # forward declaration (python: "what is a forward declaration")
CHLShopBuyGui = object  # forward declaration (python: "what is a forward declaration")
CHLShopBuyConfirmGui = object  # forward declaration (python: "what is a forward declaration")
CHLShopGiftGui = object  # forward declaration (python: "what is a forward declaration")
CHLShopGiftConfirmGui = object  # forward declaration (python: "what is a forward declaration")
CWaguMachineInfoGui = object  # forward declaration (python: "what is a forward declaration")
CItemSwapGui = object  # forward declaration (python: "what is a forward declaration")
CItemSwapCartGui = object  # forward declaration (python: "what is a forward declaration")
CAuctionHouseGui = object  # forward declaration (python: "what is a forward declaration")
CItemUpgradeGui = object  # forward declaration (python: "what is a forward declaration")
CSmithyGui = object  # forward declaration (python: "what is a forward declaration")
CItemOptionRestructureGui = object  # forward declaration (python: "what is a forward declaration")
CQuickTeleportGui = object  # forward declaration (python: "what is a forward declaration")
CPlayerTitleGui = object  # forward declaration (python: "what is a forward declaration")
CCCBDBoardGui = object  # forward declaration (python: "what is a forward declaration")
CCCBDNotifyGui = object  # forward declaration (python: "what is a forward declaration")
CCCBDRewardGui = object  # forward declaration (python: "what is a forward declaration")
CDwcFieldListGui = object  # forward declaration (python: "what is a forward declaration")
CDwcChallengeGui = object  # forward declaration (python: "what is a forward declaration")
CDwcRewardGui = object  # forward declaration (python: "what is a forward declaration")
CDwcHeroInfoGui = object  # forward declaration (python: "what is a forward declaration")
CDwcScenarioInfoGui = object  # forward declaration (python: "what is a forward declaration")
CDwcScenarioMainGui = object  # forward declaration (python: "what is a forward declaration")
CDwcPrologGui = object  # forward declaration (python: "what is a forward declaration")
CDwcBackGroundGui = object  # forward declaration (python: "what is a forward declaration")
CEventRewardMainGui = object  # forward declaration (python: "what is a forward declaration")
CEventRewardSubGui = object  # forward declaration (python: "what is a forward declaration")
CHoiPoiMixRecipeGui = object  # forward declaration (python: "what is a forward declaration")
CHoiPoiMixCraftGui = object  # forward declaration (python: "what is a forward declaration")

# Mascot
CMascotGui = object  # forward declaration (python: "what is a forward declaration")
CMascotFusion = object  # forward declaration (python: "what is a forward declaration")
CMascotSkillReMake = object  # forward declaration (python: "what is a forward declaration")
CMascotStatusBarGui = object  # forward declaration (python: "what is a forward declaration")
CMascotRemoteSellGui = object  # forward declaration (python: "what is a forward declaration")

CGMGuiGroup = object  # forward declaration (python: "what is a forward declaration")

class CGameGuiGroup(RWS.CEventHandler):
    # private:  (we are all consenting adults here)

    self.m_pHp: "CHpGui" = None
    self.m_pChat: "CChatGui" = None
    self.m_pQuickSlot: "CQuickSlotGui" = None
    self.m_pExp: "CExpGui" = None
    self.m_pMainMenu: "CMainMenuGroup" = None
    self.m_pESCMenu: "CESCMenuGui" = None
    self.m_pMinimap: "CMinimapGui" = None
    self.m_pTargetHp: "CTargetHpGui" = None
    self.m_pStatusWindow: "CStatusWindowGui" = None
    self.m_pBagSlot: "CBagSlotGui" = None
    self.m_pSkillWindow: "CSkillCustomizeGui" = None
    self.m_pPopupMenu: "CPopupMenuGui" = None
    self.m_pCalcPopup: "CCalcPopupGui" = None
    self.m_pTradeCart: "CTradeCart" = None
    self.m_pNPCShop: "CNPCShop" = None
    self.m_pScouterMeasureDlg: "CScouterMeasureDlgGui" = None
    self.m_pScouterPCInfoViewer: "CScouterPCInfoViewerGui" = None
    self.m_pSubGauge: "CSubGaugeGui" = None
    self.m_pCommunity: "CCommunityGui" = None
    self.m_pPlayerTitle: "CPlayerTitleGui" = None
    self.m_pQuest: "CQuestGui" = None
    self.m_pItemChangeBattleAttribute: "CItemChangeBattleAttributeGui" = None
    self.m_pItemUpgrade: "CItemUpgradeGui" = None
    self.m_pSmithy: "CSmithyGui" = None
    self.m_pWarehouseBar: "CWarehouseBarGui" = None
    self.m_pWarehouse_1: "CWarehouseGui" = None
    self.m_pWarehouse_2: "CWarehouseGui" = None
    self.m_pWarehouse_3: "CWarehouseGui" = None
    self.m_pWarehouseCommon: "CWarehouseCommonGui" = None
    self.m_pCautionNotify: "CCautionNotifyGui" = None
    self.m_pTerritoryNotify: "CTerritoryNotifyGui" = None
    self.m_pPublicNotify: "CPublicNotifyGui" = None
    self.m_pActionNotify: "CActionNotifyGui" = None
    self.m_pGroupNotify: "CGroupNotifyGui" = None
    self.m_pWorldMap: "CWorldMapGui" = None
    self.m_pOptionWindowGui: "COptionWindowGui" = None
    self.m_pHelpWindowGui: "CHelpWindowGui" = None
    self.m_pHelpWindowGuiByEvent: "CHelpWindowGuiByEvent" = None
    self.m_pDropItemInfoGuiList: "CDropItemInfoGuiList" = None
    self.m_pDropItemInfoGui: "CDropItemInfoGui" = None
    self.m_pSideIconGui: "CSideIconGui" = None
    self.m_pPrivateShopGui: "CPrivateShopGui" = None
    self.m_pPrivateShopCartGui: "CPrivateShopCartGui" = None
    self.m_pRBBoardGui: "CRBBoardGui" = None
    # CRBChallengeGui*			m_pRBChallengeGui;
    self.m_pTMQBoard: "CTMQBoardGui" = None
    self.m_pUDBoard: "CUltimateDungeonGui" = None
    self.m_pMailSystemGui: "CMailSystemGui" = None
    self.m_pMailSystemReadGui: "CMailSystemReadGui" = None
    self.m_pCinematicGui: "CCinematicGui" = None
    self.m_pBackboardGui: "CBackboardGui" = None
    self.m_pPortalGui: "CPortalGui" = None
    self.m_pObjectClickGui: "CObjectClickGui" = None
    self.m_pFlashNotify: "CFlashNotifyGui" = None
    self.m_pFriendListGui: "CFriendListGui" = None
    self.m_pInterfaceShakeGui: "CInterfaceShakeGui" = None
    self.m_pRankBoardGui: "CRankBoardGui" = None
    self.m_pCommuTargetGui: "CCommuTargetGui" = None
    self.m_pTimeNotifyGui: "CTimeNotifyGui" = None
    self.m_pSideDialogControl: "CSideDialogControlGui" = None
    self.m_pTutorialDialogFocus: "CTutorialDialogFocus" = None
    self.m_pTutorialExample: "CTutorialExampleGui" = None
    self.m_pTutorialMessage: "CTutorialMessageGui" = None
    self.m_pToturialConfirm: "CTutorialConfirmGui" = None
    self.m_pTBGambleResult: "CTBGambleResultGui" = None
    self.m_pChannelChange: "CChannelChangeGui" = None
    self.m_pGroupChatManager: "CGroupChatManager" = None
    self.m_pGMChatting: "CGMChatGui" = None
    self.m_pPetition: "CPetitionGui" = None
    self.m_pPetitionSatisfaction: "CPetitionSatisfaction" = None
    self.m_pBroadCastGui: "CBroadCastGui" = None
    self.m_pBroadCastSystem: "CBroadCastSystem" = None
    self.m_pPartyMenu: "CPartyMenu" = None
    self.m_pNameNotify: "CNameNotifyGui" = None
    self.m_pSkillAbilitySetGui: "CSkillAbilitySetGui" = None
    self.m_pSkillAbilityUseGui: "CSkillAbilityUseGui" = None
    self.m_pHTBRpResult: "CSkillHTBRpResult" = None
    self.m_pHTBRpUse: "CSkillHtbRpUse" = None
    self.m_pVehicle: "CVehicleGui" = None
    self.m_pDeveloperPreviewGui: "CDeveloperPreviewGui" = None
    self.m_pDojoInfoGui: "CDojoInfoGui" = None
    self.m_pDogiGui: "CDogiGui" = None
    self.m_pDojoUpgrade: "CDojoUpradeGui" = None
    self.m_pScrambleStatusGui: "CScrambleStatusGui" = None
    self.m_uiScrambleStatusDojoIdx: "RwUInt32" = None  #/< dojo the scramble status panel was opened for
    self.m_pScrambleNotify: "CScrambleNotifyGui" = None
    self.m_pNetMablePCBangGui: "CNetMarblePCBangGui" = None
    self.m_pNetPyShopGui: "CNetPyShopGui" = None
    self.m_pNetPyShopCartGui: "CNetPyShopCartGui" = None
    self.m_pGiftShopGui: "CGiftShopGui" = None
    self.m_pGiftShopCartGui: "CGiftShopCartGui" = None
    self.m_pDBScrambleConfirmGui: "CDBScrambleConfirmGui" = None
    self.m_pDeliverationRankContainer: "CDeliberationRankContainer" = None
    self.m_pCommercialExtendGui: "CCommercialExtendGui" = None

    self.m_pGMGuiGroup: "CGMGuiGroup" = None

    self.m_pItemBindSealingGui: "CItemBindSealingGui" = None
    self.m_pHoiPoiMixRecipeGui: "CHoiPoiMixRecipeGui" = None
    self.m_pHoiPoiMixCraftGui: "CHoiPoiMixCraftGui" = None
    self.m_pHLShopGui: "CHLShopGui" = None
    self.m_pYardratWarehouseGui: "CYardratWarehouseGui" = None
    self.m_pHLShopBuyGui: "CHLShopBuyGui" = None
    self.m_pHLShopBuyConfirmGui: "CHLShopBuyConfirmGui" = None
    self.m_pHLShopGiftGui: "CHLShopGiftGui" = None
    self.m_pHLShopGiftConfirmGui: "CHLShopGiftConfirmGui" = None
    self.m_pWaguMachineInfoGui: "CWaguMachineInfoGui" = None
    self.m_pItemSwapGui: "CItemSwapGui" = None
    self.m_pItemSwapCartGui: "CItemSwapCartGui" = None

    self.m_pAuctionHouseGui: "CAuctionHouseGui" = None
    self.m_pItemOptionRestructureGui: "CItemOptionRestructureGui" = None
    self.m_pQuickTeleportGui: "CQuickTeleportGui" = None

    self.m_pCCBDBoardGui: "CCCBDBoardGui" = None
    self.m_pCCBDNotifyGui: "CCCBDNotifyGui" = None
    self.m_pCCBDRewardGui: "CCCBDRewardGui" = None

    # Dragon World Challenge
    self.m_pDwcFieldListGui: "CDwcFieldListGui" = None
    self.m_pDwcChallengeGui: "CDwcChallengeGui" = None
    self.m_pDwcRewardGui: "CDwcRewardGui" = None
    self.m_pDwcHeroInfoGui: "CDwcHeroInfoGui" = None
    self.m_pDwcScenarioInfoGui: "CDwcScenarioInfoGui" = None
    self.m_pDwcScenarioMainGui: "CDwcScenarioMainGui" = None
    self.m_pDwcPrologGui: "CDwcPrologGui" = None
    self.m_pDwcBackGroundGui: "CDwcBackGroundGui" = None

    # Event reward
    self.m_pEventRewardMainGui: "CEventRewardMainGui" = None
    self.m_pEventRewardSubGui: "CEventRewardSubGui" = None

    # Mascot
    self.m_pMascotGui: "CMascotGui" = None
    self.m_pMascotFusion: "CMascotFusion" = None
    self.m_pMascotSkillReMake: "CMascotSkillReMake" = None
    self.m_pMascotStatusBarGui: "CMascotStatusBarGui" = None
    self.m_pMascotRemoteSellGui: "CMascotRemoteSellGui" = None

    self.m_slotPaint: "gui.CSlot" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def OnPaint(self) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    # protected:  (we are all consenting adults here)
    def LoadCommonScript(self) -> None: ...
    def UnloadCommonScript(self) -> None: ...


# #endif
