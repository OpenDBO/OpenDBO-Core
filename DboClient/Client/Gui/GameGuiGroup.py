# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GameGuiGroup.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GameGuiGroup.cpp` (1557 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GameGuiGroup import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

# simulation
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSLTMQ import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from PopupManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)

from HpGui import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)
from QuickSlotGui import *  # noqa: F403 (it is fine)
from ExpGui import *  # noqa: F403 (it is fine)
from MainMenuGui import *  # noqa: F403 (it is fine)
from ESCMenuGui import *  # noqa: F403 (it is fine)
from MinimapGui import *  # noqa: F403 (it is fine)
from TargetHpGui import *  # noqa: F403 (it is fine)
from StatusWindowGui import *  # noqa: F403 (it is fine)
from BagGui import *  # noqa: F403 (it is fine)
from SkillCustomizeGui import *  # noqa: F403 (it is fine)
from PopupMenuGui import *  # noqa: F403 (it is fine)
from TradeCart import *  # noqa: F403 (it is fine)
from NPCShop import *  # noqa: F403 (it is fine)
from ScouterMeasureDlgGui import *  # noqa: F403 (it is fine)
from ScouterPCInfoViewer import *  # noqa: F403 (it is fine)
from ChatBalloonManager import *  # noqa: F403 (it is fine)
from SubGaugeGui import *  # noqa: F403 (it is fine)
from CommunityGui import *  # noqa: F403 (it is fine)
from PartyMenuGui import *  # noqa: F403 (it is fine)
from QuestGui import *  # noqa: F403 (it is fine)
from ItemChangeBattleAttributeGui import *  # noqa: F403 (it is fine)
from ItemUpgradeGui import *  # noqa: F403 (it is fine)
from SmithyGui import *  # noqa: F403 (it is fine)
from WareHouseGui import *  # noqa: F403 (it is fine)
from CautionNotifyGui import *  # noqa: F403 (it is fine)
from TerritoryNotifyGui import *  # noqa: F403 (it is fine)
from PublicNotifyGui import *  # noqa: F403 (it is fine)
from ActionNotifyGui import *  # noqa: F403 (it is fine)
from GroupNotifyGui import *  # noqa: F403 (it is fine)
from NameNotifyGui import *  # noqa: F403 (it is fine)
from WorldMap import *  # noqa: F403 (it is fine)
from OptionWindowGui import *  # noqa: F403 (it is fine)
from HelpWindowGui import *  # noqa: F403 (it is fine)
from HelpWindowGuiByEvent import *  # noqa: F403 (it is fine)
from DropItemInfoGuiList import *  # noqa: F403 (it is fine)
from DropItemInfoGui import *  # noqa: F403 (it is fine)
from SideIconGui import *  # noqa: F403 (it is fine)
from AltarGui import *  # noqa: F403 (it is fine)
from DBCRewardGUI import *  # noqa: F403 (it is fine)
from PrivateShopGui import *  # noqa: F403 (it is fine)
from PrivateShopCartGui import *  # noqa: F403 (it is fine)
from TMQBoardGui import *  # noqa: F403 (it is fine)
from DBCNarrationGui import *  # noqa: F403 (it is fine)
from RBBoardGui import *  # noqa: F403 (it is fine)
from RBChallengeGui import *  # noqa: F403 (it is fine)
from MailSystemGui import *  # noqa: F403 (it is fine)
from CinematicGui import *  # noqa: F403 (it is fine)
from BackboardGui import *  # noqa: F403 (it is fine)
from TMQRewardGui import *  # noqa: F403 (it is fine)
from TMQStatusGui import *  # noqa: F403 (it is fine)
from PetStatusBarGui import *  # noqa: F403 (it is fine)
from PetSkillWindowGui import *  # noqa: F403 (it is fine)
from PetStatusBarGui import *  # noqa: F403 (it is fine)
from PetSkillWindowGui import *  # noqa: F403 (it is fine)
from RBGui import *  # noqa: F403 (it is fine)
from TBGui import *  # noqa: F403 (it is fine)
from PortalGui import *  # noqa: F403 (it is fine)
from ObjectClickGui import *  # noqa: F403 (it is fine)
from FlashNotifyGui import *  # noqa: F403 (it is fine)
from FriendListGui import *  # noqa: F403 (it is fine)
from InterfaceShakeGui import *  # noqa: F403 (it is fine)
from RankBoardGui import *  # noqa: F403 (it is fine)
from CommuTargetGui import *  # noqa: F403 (it is fine)
from TimeNotifyGui import *  # noqa: F403 (it is fine)
from SideDialogControlGui import *  # noqa: F403 (it is fine)
from GuildWarehouseGui import *  # noqa: F403 (it is fine)
from TutorialDialogFocusGui import *  # noqa: F403 (it is fine)
from TutorialExampleGui import *  # noqa: F403 (it is fine)
from TutorialMessageGui import *  # noqa: F403 (it is fine)
from TutorialConfirmGui import *  # noqa: F403 (it is fine)
from DiceManager import *  # noqa: F403 (it is fine)
from TBGambleResult import *  # noqa: F403 (it is fine)
from ChannelChangeGui import *  # noqa: F403 (it is fine)
from GMChatGui import *  # noqa: F403 (it is fine)
from PetitionGui import *  # noqa: F403 (it is fine)
from PetitionSatisfactionGui import *  # noqa: F403 (it is fine)
from BroadCastGui import *  # noqa: F403 (it is fine)
from BroadCastSystem import *  # noqa: F403 (it is fine)
from SkillAbilitySetGui import *  # noqa: F403 (it is fine)
from SkillAbilityUseGui import *  # noqa: F403 (it is fine)
from SkillHTBRpResult import *  # noqa: F403 (it is fine)
from SkillHTBRpUse import *  # noqa: F403 (it is fine)
from VehicleGui import *  # noqa: F403 (it is fine)
from DeveloperPreviewGui import *  # noqa: F403 (it is fine)
from DojoInfoGui import *  # noqa: F403 (it is fine)
from DogiGui import *  # noqa: F403 (it is fine)
from DojoUpgradeGui import *  # noqa: F403 (it is fine)
from ScrambleNotifyGui import *  # noqa: F403 (it is fine)
from ScrambleStatusGui import *  # noqa: F403 (it is fine)
from NetPyShopGui import *  # noqa: F403 (it is fine)
from NetPyShopCartGui import *  # noqa: F403 (it is fine)
from GiftShopGui import *  # noqa: F403 (it is fine)
from GiftShopCartGui import *  # noqa: F403 (it is fine)
from DBScrambleConfirmGui import *  # noqa: F403 (it is fine)
from DeliberationRankGui import *  # noqa: F403 (it is fine)
from DeliberationRankGui import *  # noqa: F403 (it is fine)
from CommercialExtendGui import *  # noqa: F403 (it is fine)

from GMGuiGroup import *  # noqa: F403 (it is fine)
from GroupChatManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from SideDialogManager import *  # noqa: F403 (it is fine)
from PetitionManager import *  # noqa: F403 (it is fine)
from DBCDragonDialogGui import *  # noqa: F403 (it is fine)

from ItemBindSealingGui import *  # noqa: F403 (it is fine)
from HLShopGui import *  # noqa: F403 (it is fine)
from WaguMachineInfo import *  # noqa: F403 (it is fine)
from YardratWarehouseGui import *  # noqa: F403 (it is fine)
from HLShopBuyGui import *  # noqa: F403 (it is fine)
from HLShopBuyConfirmGui import *  # noqa: F403 (it is fine)
from HLShopGiftGui import *  # noqa: F403 (it is fine)
from HLShopGiftConfirmGui import *  # noqa: F403 (it is fine)
from ItemSwapGui import *  # noqa: F403 (it is fine)
from ItemSwapCartGui import *  # noqa: F403 (it is fine)
from AuctionHouseGui import *  # noqa: F403 (it is fine)
from ItemOptionRestructureGui import *  # noqa: F403 (it is fine)
from PlayerTitleGui import *  # noqa: F403 (it is fine)
from CCBDBoardGui import *  # noqa: F403 (it is fine)
from CCBDStatusGui import *  # noqa: F403 (it is fine)
from CCBDNotifyGui import *  # noqa: F403 (it is fine)
from CCBDRewardGui import *  # noqa: F403 (it is fine)
from DwcFieldListGui import *  # noqa: F403 (it is fine)
from DwcChallengeGui import *  # noqa: F403 (it is fine)
from DwcRewardGui import *  # noqa: F403 (it is fine)
from DwcStatusGui import *  # noqa: F403 (it is fine)
from DwcHeroInfoGui import *  # noqa: F403 (it is fine)
from DwcScenarioInfoGui import *  # noqa: F403 (it is fine)
from DwcScenarioMainGui import *  # noqa: F403 (it is fine)
from DwcPrologGui import *  # noqa: F403 (it is fine)
from EventRewardMainGui import *  # noqa: F403 (it is fine)
from EventRewardSubGui import *  # noqa: F403 (it is fine)
from DwcBackGroundGui import *  # noqa: F403 (it is fine)
from UltimateDungeonGui import *  # noqa: F403 (it is fine)
from HoiPoiMixCraftGui import *  # noqa: F403 (it is fine)
from HoiPoiMixRecipeGui import *  # noqa: F403 (it is fine)
from QuickTeleportGui import *  # noqa: F403 (it is fine)

# Mascot
from MascotGui import *  # noqa: F403 (it is fine)
from MascotFusion import *  # noqa: F403 (it is fine)
from MascotSkillReMake import *  # noqa: F403 (it is fine)
from MascotStatusBarGui import *  # noqa: F403 (it is fine)
from MascotRemoteSellGui import *  # noqa: F403 (it is fine)


# 2007.11.17 by agebreak
# A macro function that creates a dialog and registers it in the dialog manager.
AddDialog = lambda pGui, classname, szName, id: None
{ \
pGui = NTL_NEW classname(szName);\
if not pGui.Create():
    \
{ \
pGui.Destroy(); \
NTL_DELETE(pGui); \
NTL_RETURN(False); \
\
CNtlPLGuiManager.GetInstance().AddGui(pGui); \
GetDialogManager().RegistDialog(id, pGui, classname.SwitchDialog); \

AddDialog_no_return = lambda pGui, classname, szName, id: None
{ \
pGui = NTL_NEW classname(szName);\
if not pGui.Create():
    \
{ \
pGui.Destroy(); \
NTL_DELETE(pGui); \
\
CNtlPLGuiManager.GetInstance().AddGui(pGui); \
GetDialogManager().RegistDialog(id, pGui, classname.SwitchDialog); \

# A macro function that creates a dialog and registers it with the side dialog manager.
AddSideDialog = lambda pGui, classname, szName, id: None
{ \
pGui = NTL_NEW classname(szName);\
if not pGui.Create():
    \
{ \
pGui.Destroy(); \
NTL_DELETE(pGui); \
NTL_RETURN(False); \
\
CNtlPLGuiManager.GetInstance().AddGui(pGui); \
GetSideDialogManager().RegistDialog(id, pGui, classname.SwitchDialog); \

AddSideDialog_no_return = lambda pGui, classname, szName, id: None
{ \
pGui = NTL_NEW classname(szName);\
if not pGui.Create():
    \
{ \
pGui.Destroy(); \
NTL_DELETE(pGui); \
\
CNtlPLGuiManager.GetInstance().AddGui(pGui); \
GetSideDialogManager().RegistDialog(id, pGui, classname.SwitchDialog); \

# Macro function to remove dialog
RemoveDialog = lambda pGui: None
{ \
if pGui:
    \
{ \
CNtlPLGuiManager.GetInstance().RemoveGui(pGui); \
pGui.Destroy(); \
NTL_DELETE(pGui); \
\


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pHp(NULL)
    ,m_pChat(None)
,m_pQuickSlot(None)
,m_pExp(None)
,m_pMainMenu(None)
,m_pESCMenu(None)
,m_pMinimap(None)
,m_pTargetHp(None)
,m_pStatusWindow(None)
,m_pBagSlot(None)
,m_pSkillWindow(None)
def m_pPopupMenu(arg0) -> ",":
    def m_pCalcPopup(arg0) -> ",":
        def m_pTradeCart(arg0) -> ",":
            def m_pNPCShop(arg0) -> ",":
                def m_pScouterMeasureDlg(arg0) -> ",":
                    def m_pScouterPCInfoViewer(arg0) -> ",":
                        def m_pSubGauge(arg0) -> ",":
                            def m_pCommunity(arg0) -> ",":
                                def m_pPlayerTitle(arg0) -> ",":
                                    def m_pQuest(arg0) -> ",":
                                        def m_pItemChangeBattleAttribute(arg0) -> ",":
                                            def m_pItemUpgrade(arg0) -> ",":
                                                def m_pSmithy(arg0) -> ",":
                                                    def m_pWarehouseBar(arg0) -> ",":
                                                        def m_pWarehouse_1(arg0) -> ",":
                                                            def m_pWarehouse_2(arg0) -> ",":
                                                                def m_pWarehouse_3(arg0) -> ",":
                                                                    def m_pWarehouseCommon(arg0) -> ",":
                                                                        def m_pCautionNotify(arg0) -> ",":
                                                                            def m_pTerritoryNotify(arg0) -> ",":
                                                                                def m_pPublicNotify(arg0) -> ",":
                                                                                    def m_pActionNotify(arg0) -> ",":
                                                                                        def m_pGroupNotify(arg0) -> ",":
                                                                                            def m_pNameNotify(arg0) -> ",":
                                                                                                def m_pWorldMap(arg0) -> ",":
                                                                                                    def m_pOptionWindowGui(arg0) -> ",":
                                                                                                        def m_pHelpWindowGui(arg0) -> ",":
                                                                                                            def m_pHelpWindowGuiByEvent(arg0) -> ",":
                                                                                                                def m_pDropItemInfoGuiList(arg0) -> ",":
                                                                                                                    def m_pDropItemInfoGui(arg0) -> ",":
                                                                                                                        def m_pSideIconGui(arg0) -> ",":
                                                                                                                            def m_pPrivateShopGui(arg0) -> ",":
                                                                                                                                def m_pPrivateShopCartGui(arg0) -> ",":
                                                                                                                                    def m_pRBBoardGui(arg0) -> ",":
                                                                                                                                        #,m_pRBChallengeGui(NULL)
                                                                                                                                        def m_pTMQBoard(arg0) -> ",":
                                                                                                                                            def m_pUDBoard(arg0) -> ",":
                                                                                                                                                def m_pMailSystemGui(arg0) -> ",":
                                                                                                                                                    def m_pMailSystemReadGui(arg0) -> ",":
                                                                                                                                                        def m_pBackboardGui(arg0) -> ",":
                                                                                                                                                            def m_pPortalGui(arg0) -> ",":
                                                                                                                                                                def m_pObjectClickGui(arg0) -> ",":
                                                                                                                                                                    def m_pFlashNotify(arg0) -> ",":
                                                                                                                                                                        def m_pFriendListGui(arg0) -> ",":
                                                                                                                                                                            def m_pInterfaceShakeGui(arg0) -> ",":
                                                                                                                                                                                def m_pRankBoardGui(arg0) -> ",":
                                                                                                                                                                                    def m_pCommuTargetGui(arg0) -> ",":
                                                                                                                                                                                        def m_pTimeNotifyGui(arg0) -> ",":
                                                                                                                                                                                            def m_pCinematicGui(arg0) -> ",":
                                                                                                                                                                                                #,m_pNetConnectBox(NULL)
                                                                                                                                                                                                def m_pSideDialogControl(arg0) -> ",":
                                                                                                                                                                                                    def m_pTutorialDialogFocus(arg0) -> ",":
                                                                                                                                                                                                        def m_pTutorialExample(arg0) -> ",":
                                                                                                                                                                                                            def m_pTutorialMessage(arg0) -> ",":
                                                                                                                                                                                                                def m_pToturialConfirm(arg0) -> ",":
                                                                                                                                                                                                                    def m_pTBGambleResult(arg0) -> ",":
                                                                                                                                                                                                                        def m_pChannelChange(arg0) -> ",":
                                                                                                                                                                                                                            def m_pGroupChatManager(arg0) -> ",":
                                                                                                                                                                                                                                def m_pGMChatting(arg0) -> ",":
                                                                                                                                                                                                                                    def m_pPetition(arg0) -> ",":
                                                                                                                                                                                                                                        def m_pPetitionSatisfaction(arg0) -> ",":
                                                                                                                                                                                                                                            def m_pBroadCastGui(arg0) -> ",":
                                                                                                                                                                                                                                                def m_pBroadCastSystem(arg0) -> ",":
                                                                                                                                                                                                                                                    def m_pPartyMenu(arg0) -> ",":
                                                                                                                                                                                                                                                        def m_pSkillAbilitySetGui(arg0) -> ",":
                                                                                                                                                                                                                                                            def m_pSkillAbilityUseGui(arg0) -> ",":
                                                                                                                                                                                                                                                                def m_pHTBRpResult(arg0) -> ",":
                                                                                                                                                                                                                                                                    def m_pHTBRpUse(arg0) -> ",":
                                                                                                                                                                                                                                                                        def m_pVehicle(arg0) -> ",":
                                                                                                                                                                                                                                                                            def m_pGMGuiGroup(arg0) -> ",":
                                                                                                                                                                                                                                                                                def m_pDeveloperPreviewGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                    def m_pDojoInfoGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                        def m_pDogiGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                            def m_pDojoUpgrade(arg0) -> ",":
                                                                                                                                                                                                                                                                                                def m_pScrambleStatusGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                    def m_uiScrambleStatusDojoIdx(arg0) -> ",":
                                                                                                                                                                                                                                                                                                        def m_pScrambleNotify(arg0) -> ",":
                                                                                                                                                                                                                                                                                                            def m_pNetMablePCBangGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                def m_pNetPyShopGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                    def m_pDBScrambleConfirmGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                        def m_pNetPyShopCartGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                            def m_pDeliverationRankContainer(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                def m_pCommercialExtendGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                    def m_pItemBindSealingGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                        def m_pHoiPoiMixRecipeGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                            def m_pHoiPoiMixCraftGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                def m_pHLShopGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                    def m_pYardratWarehouseGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                        def m_pHLShopBuyGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                            def m_pHLShopBuyConfirmGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                def m_pHLShopGiftGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                    def m_pHLShopGiftConfirmGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                        def m_pWaguMachineInfoGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                            def m_pItemSwapGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                def m_pItemSwapCartGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                    def m_pAuctionHouseGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                        def m_pItemOptionRestructureGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                            def m_pQuickTeleportGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                def m_pCCBDBoardGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                    def m_pCCBDNotifyGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                        def m_pCCBDRewardGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                            def m_pDwcFieldListGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                                def m_pDwcChallengeGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                                    def m_pDwcRewardGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                                        def m_pDwcHeroInfoGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                                            def m_pDwcScenarioInfoGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                                                def m_pDwcScenarioMainGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                                                    def m_pDwcPrologGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                                                        def m_pDwcBackGroundGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                                                            def m_pEventRewardMainGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                                                                def m_pEventRewardSubGui(arg0) -> ",":

                                                                                                                                                                                                                                                                                                                                                                                                                                                    # Mascot
                                                                                                                                                                                                                                                                                                                                                                                                                                                    def m_pMascotGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                                                                        def m_pMascotFusion(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                                                                            def m_pMascotSkillReMake(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                                                                                def m_pMascotStatusBarGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                                                                                    def m_pMascotRemoteSellGui(arg0) -> ",":
                                                                                                                                                                                                                                                                                                                                                                                                                                                                        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CGameGuiGroup::Create")

    pAvatarInfo = GetNtlSLGlobal().GetAvatarInfo()

    # Dialog manager
    GetDialogManager().CreateInstance( CNtlPLGuiManager.GetInstance().GetGuiManager() )

    # 종족별 리소스 폴더 지정
    LoadCommonScript()

    # PLGuiGroup
    GetNtlGuiManager().CreatePLGuiGroup()

    # Popup
    CPopupManager.CreateInstance()

    # InfoWindow
    CInfoWndManager.CreateInstance()

    # Icon Move Manager
    CIconMoveManager.CreateInstance( CNtlPLGuiManager.GetInstance().GetGuiManager() )

    # Balloon Manager
    CBalloonManager.CreateInstance()

    # RankBattle UI Manager.
    CRBGui.CreateInstance()

    # Budokai UI Manager.
    CTBGui.CreateInstance()
    GetTBGuiInstance().CreateBudokaiNewsOnce()

    # Dice Manager
    CDiceManager.CreateInstance()

    # DropItemInfoGuiList
    m_pDropItemInfoGuiList = NTL_NEW CDropItemInfoGuiList("DropItemInfoGuiList")
    if not m_pDropItemInfoGuiList.Create():
        m_pDropItemInfoGuiList.Destroy()
        NTL_DELETE(m_pDropItemInfoGuiList)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pDropItemInfoGuiList)


    AddDialog(m_pScouterMeasureDlg, CScouterMeasureDlgGui, "ScouterMeasure", DIALOG_SCOUTER_MEASURE)

    # rp cast gauge
    m_pSubGauge = NTL_NEW CSubGaugeGui( "SubGaugeGui" )
    if not m_pSubGauge.Create():
        m_pSubGauge.Destroy()
        NTL_DELETE( m_pSubGauge )
        NTL_RETURN( False )
    CNtlPLGuiManager.GetInstance().AddGui( m_pSubGauge )

    # hp/mp/cp
    AddDialog(m_pHp, CHpGui, "HpGui", DIALOG_HP)

    # chatting
    m_pChat = NTL_NEW CChatGui("ChatGui")
    if not m_pChat.Create():
        m_pChat.Destroy()
        NTL_DELETE(m_pChat)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pChat)
    GetDialogManager().RegistDialog( DIALOG_CHAT, m_pChat, CChatGui.SwitchDialog )

    # quick slot
    m_pQuickSlot = NTL_NEW CQuickSlotGui("QuickSlotGui")
    if not m_pQuickSlot.Create():
        m_pQuickSlot.Destroy()
        NTL_DELETE(m_pQuickSlot)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pQuickSlot)
    GetDialogManager().RegistDialog( DIALOG_QUICKSLOT, m_pQuickSlot, CQuickSlotGui.SwitchDialog )

    # exp
    m_pExp = NTL_NEW CExpGui("ExpGui")
    if not m_pExp.Create():
        m_pExp.Destroy()
        NTL_DELETE(m_pExp)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pExp)
    GetDialogManager().RegistDialog( DIALOG_EXP, m_pExp, CExpGui.SwitchDialog )

    # main menu
    m_pMainMenu = NTL_NEW CMainMenuGroup()
    if not m_pMainMenu.Create():
        m_pMainMenu.Destroy()
        NTL_DELETE(m_pMainMenu)
        NTL_RETURN(False)

    AddDialog( m_pESCMenu, CESCMenuGui, "ESCMenu", DIALOG_ESCMENU )

    AddDialog(m_pMinimap, CMinimapGui, "Minimap", DIALOG_MINIMAP)

    # target hp
    AddDialog(m_pTargetHp, CTargetHpGui, "TargetHp", DIALOG_TARGER_UI)


    # StatusWindow
    AddDialog(m_pStatusWindow, CStatusWindowGui, "StatusWindowGui", DIALOG_STATUS)


    # BagSlot
    m_pBagSlot = NTL_NEW CBagSlotGui( "BagSlot" )
    if not m_pBagSlot.Create():
        m_pBagSlot.Destroy()
        NTL_DELETE( m_pBagSlot )
        NTL_RETURN( False )
    CNtlPLGuiManager.GetInstance().AddGui(m_pBagSlot)
    GetDialogManager().RegistDialog(DIALOG_BAGSLOT, m_pBagSlot, CBagSlotGui.SwitchDialog)

    # SkillWindow
    #m_pSkillWindow = NTL_NEW CSkillWindowGui( "SkillWindow" );
    #if( !m_pSkillWindow->Create() )
    #{
    #	m_pSkillWindow->Destroy();
    #	NTL_DELETE( m_pSkillWindow );
    #	NTL_RETURN( FALSE );
    #}
    #CNtlPLGuiManager::GetInstance()->AddGui(m_pSkillWindow);
    #GetDialogManager()->RegistDialog( DIALOG_SKILL, m_pSkillWindow, &CSkillWindowGui::SwitchDialog );
    m_pSkillWindow = NTL_NEW CSkillCustomizeGui( "SkillWindow" )
    if not m_pSkillWindow.Create():
        m_pSkillWindow.Destroy()
        NTL_DELETE( m_pSkillWindow )
        NTL_RETURN( False )
    CNtlPLGuiManager.GetInstance().AddGui(m_pSkillWindow)
    GetDialogManager().RegistDialog( DIALOG_SKILL, m_pSkillWindow, CSkillCustomizeGui.SwitchDialog )

    AddDialog(m_pNPCShop, CNPCShop, "NPCShop", DIALOG_NPCSHOP)

    # avooo's comment: I am usually registered as a cart in a shop,
    # Release and register with user trade cart
    AddDialog(m_pTradeCart, CTradeCart, "TradeCart", DIALOG_SHOPING_CART)

    # scouter
    AddSideDialog(m_pScouterPCInfoViewer, CScouterPCInfoViewerGui, "ScouterPCInfoViewer", SDIALOG_SCOUTER_PC_VIEWER)

    AddDialog(m_pCommunity, CCommunityGui, "Community", DIALOG_COMMUNITY)

    # Change Item battle attribute
    AddDialog(m_pItemChangeBattleAttribute, CItemChangeBattleAttributeGui, "ItemChangeBattleAttribute", DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE)

    # Upgrade item
    AddDialog(m_pItemUpgrade, CItemUpgradeGui, "ItemUpgrade", DIALOG_ITEMUPGRADE)

    # Smithy of the upgrade npc (item disassemble)
    AddDialog(m_pSmithy, CSmithyGui, "Smithy", DIALOG_SMITHY)

    # Quest Group
    m_pQuest = NTL_NEW CQuestGui()
    if not m_pQuest.Create():
        m_pQuest.Destroy()
        NTL_DELETE(m_pQuest)
        NTL_RETURN(False)

    AddDialog(m_pWarehouseBar, CWarehouseBarGui, "WarehouseBarGui", DIALOG_WAREHOUSEBAR)

    # 창고 1
    m_pWarehouse_1 = NTL_NEW CWarehouseGui("WarehouseGui_1")
    m_pWarehouse_1.RegisterWarehouseIndex(0)
    if not m_pWarehouse_1.Create():
        m_pWarehouse_1.Destroy()
        NTL_DELETE(m_pWarehouse_1)
        NTL_RETURN(False)
    m_pWarehouseBar.RegisterWarehouse(0, m_pWarehouse_1)
    CNtlPLGuiManager.GetInstance().AddGui(m_pWarehouse_1)
    GetDialogManager().RegistDialog(DIALOG_WAREHOUSE_1, m_pWarehouse_1, CWarehouseGui.SwitchDialog)

    # 창고 2
    m_pWarehouse_2 = NTL_NEW CWarehouseGui("WarehouseGui_2")
    m_pWarehouse_2.RegisterWarehouseIndex(1)
    if not m_pWarehouse_2.Create():
        m_pWarehouse_2.Destroy()
        NTL_DELETE(m_pWarehouse_2)
        NTL_RETURN(False)
    m_pWarehouseBar.RegisterWarehouse(1, m_pWarehouse_2)
    CNtlPLGuiManager.GetInstance().AddGui(m_pWarehouse_2)
    GetDialogManager().RegistDialog(DIALOG_WAREHOUSE_2, m_pWarehouse_2, CWarehouseGui.SwitchDialog)

    # 창고 3
    m_pWarehouse_3 = NTL_NEW CWarehouseGui("WarehouseGui_3")
    m_pWarehouse_3.RegisterWarehouseIndex(2)
    if not m_pWarehouse_3.Create():
        m_pWarehouse_3.Destroy()
        NTL_DELETE(m_pWarehouse_3)
        NTL_RETURN(False)
    m_pWarehouseBar.RegisterWarehouse(2, m_pWarehouse_3)
    CNtlPLGuiManager.GetInstance().AddGui(m_pWarehouse_3)
    GetDialogManager().RegistDialog(DIALOG_WAREHOUSE_3, m_pWarehouse_3, CWarehouseGui.SwitchDialog)

    # 공유창고
    m_pWarehouseCommon = NTL_NEW CWarehouseCommonGui("WarehouseCommonGui")
    m_pWarehouseCommon.RegisterWarehouseIndex(3)
    if not m_pWarehouseCommon.Create():
        m_pWarehouseCommon.Destroy()
        NTL_DELETE(m_pWarehouseCommon)
        NTL_RETURN(False)
    m_pWarehouseBar.RegisterWarehouse(3, m_pWarehouseCommon)
    CNtlPLGuiManager.GetInstance().AddGui(m_pWarehouseCommon)
    GetDialogManager().RegistDialog(DIALOG_WAREHOUSE_COMMON, m_pWarehouseCommon, CWarehouseCommonGui.SwitchDialog)

    # caution notify
    m_pCautionNotify = NTL_NEW CCautionNotifyGui("CautionNotifyGui")
    if not m_pCautionNotify.Create():
        m_pCautionNotify.Destroy()
        NTL_DELETE(m_pCautionNotify)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pCautionNotify)

    # Territory notify
    m_pTerritoryNotify = NTL_NEW CTerritoryNotifyGui("TerritoryNotifyGui")
    if not m_pTerritoryNotify.Create():
        m_pTerritoryNotify.Destroy()
        NTL_DELETE(m_pTerritoryNotify)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pTerritoryNotify)

    # Public Notify
    m_pPublicNotify = NTL_NEW CPublicNotifyGui("PublicNotifyGui")
    if not m_pPublicNotify.Create():
        m_pPublicNotify.Destroy()
        NTL_DELETE(m_pPublicNotify)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pPublicNotify)

    # Action Notify
    m_pActionNotify = NTL_NEW CActionNotifyGui("ActionNotifyGui")
    if not m_pActionNotify.Create():
        m_pActionNotify.Destroy()
        NTL_DELETE(m_pActionNotify)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pActionNotify)

    # Group Notify
    m_pGroupNotify = NTL_NEW CGroupNotifyGui("GroupNotifyGui")
    if not m_pGroupNotify.Create():
        m_pGroupNotify.Destroy()
        NTL_DELETE(m_pGroupNotify)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pGroupNotify)

    # Name Notify
    m_pNameNotify = NTL_NEW CNameNotifyGui("NameNotifyGui")
    if not m_pNameNotify.Create():
        m_pNameNotify.Destroy()
        NTL_DELETE(m_pNameNotify)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pNameNotify)

    # HTB RP Result
    m_pHTBRpResult = NTL_NEW CSkillHTBRpResult("SkillHTBRpResult")
    if not m_pHTBRpResult.Create():
        m_pHTBRpResult.Destroy()
        NTL_DELETE(m_pHTBRpResult)
        NTL_RETURN(False)
    CNtlPLGuiManager.GetInstance().AddGui(m_pHTBRpResult)

    AddDialog(m_pWorldMap, CWorldMapGui, "CWorldMapGui", DIALOG_WORLDMAP)

    # Option Window, Help Window, Side Icon
    AddDialog( m_pOptionWindowGui, COptionWindowGui, "OptionWndGui", DIALOG_OPTIONWND )

    AddDialog( m_pHelpWindowGui, CHelpWindowGui, "HelpWndGui", DIALOG_HELPWND )

    # tw: flight practice tutorial flashes
    m_pHelpWindowGuiByEvent = NTL_NEW CHelpWindowGuiByEvent( "HelpWndGuiByEvent" )
    if not m_pHelpWindowGuiByEvent.Create():
        m_pHelpWindowGuiByEvent.Destroy()
        NTL_DELETE( m_pHelpWindowGuiByEvent )
        NTL_RETURN( False )
    CNtlPLGuiManager.GetInstance().AddGui( m_pHelpWindowGuiByEvent )

    AddDialog( m_pSideIconGui, CSideIconGui, "SideIconGui", DIALOG_SIDEICON )

    # Private Shop
    AddDialog( m_pPrivateShopGui, CPrivateShopGui, "PrivateShopGui", DIALOG_PRIVATESHOP )
    AddDialog( m_pPrivateShopCartGui, CPrivateShopCartGui, "PrivateShopCartGui", DIALOG_PRIVATESHOP_CART )

    AddDialog(m_pRBBoardGui, CRBBoardGui, "RBBoardGui", DIALOG_RBBOARD)

    # AddDialog(m_pRBChallengeGui, CRBChallengeGui, "RBChallengeGui", DIALOG_RBCHALLENGE);

    AddDialog(m_pTMQBoard, CTMQBoardGui, "TMQBoardGui", DIALOG_TMQBOARD)

    AddDialog(m_pUDBoard, CUltimateDungeonGui, "UltimateDungeonGui", DIALOG_ULTIMATEDUNGEON)

    # Post System Gui (Mail)
    AddDialog( m_pMailSystemGui, CMailSystemGui, "MailSystemGui", DIALOG_MAILSYSTEM )

    AddDialog( m_pMailSystemReadGui, CMailSystemReadGui, "MailSystemReadGui", DIALOG_MAILSYSTEM_READ )

    # CinematicGui
    m_pCinematicGui = NTL_NEW CCinematicGui()
    if not m_pCinematicGui.Create():
        m_pCinematicGui.Destroy()
        NTL_DELETE( m_pCinematicGui )
        NTL_RETURN( False )

    AddDialog(m_pBackboardGui, CBackboardGui, "Backboard", DIALOG_BACKBOARD)

    AddDialog(m_pPortalGui, CPortalGui, "PortalGui", DIALOG_PORTAL)

    AddDialog(m_pObjectClickGui, CObjectClickGui, "ObjectClickGui", DIALOG_OBJECT_CLICK)

    AddDialog(m_pFlashNotify, CFlashNotifyGui, "FlashNotifyGui", DIALOG_FLASH_NOTIFY)

    AddDialog(m_pFriendListGui, CFriendListGui, "FriendListGui", DIALOG_FRIEND_LIST)

    AddDialog(m_pCommuTargetGui, CCommuTargetGui, "CommuTargetGui", DIALOG_COMMU_TARGET)

    AddDialog(m_pTimeNotifyGui, CTimeNotifyGui, "TimeNotifyGui", DIALOG_TIME_NOTIFY)

    # Interface Shake
    AddDialog(m_pInterfaceShakeGui, CInterfaceShakeGui, "InterfaceShakeGui", DIALOG_INTERFACE_SHAKE )

    # RankBoard Gui
    AddDialog(m_pRankBoardGui, CRankBoardGui, "RankBoardGui", DIALOG_RANKBOARD )

    AddDialog(m_pTBGambleResult, CTBGambleResultGui, "TBGambleResultGui", DIALOG_TBGAMBLERESULT )

    AddDialog(m_pChannelChange, CChannelChangeGui, "ChannelChangeGui", DIALOG_CHANNGEL_CHANGE )

    #AddDialog(m_pGroupChatManager, CGroupChatManager, "GroupChatManager", DIALOG_GROUP_CHAT_MANAGER );

    # Mascot Gui
    AddDialog(m_pMascotGui, CMascotGui, "MascotGui", DIALOG_MASCOT)
    AddDialog(m_pMascotFusion, CMascotFusion, "CMascotFusion", DIALOG_MASCOT_FUSION)
    AddDialog(m_pMascotSkillReMake, CMascotSkillReMake, "CMascotSkillReMake", DIALOG_MASCOT_SKILL_REMAKE)
    m_pMascotGui.Link(m_pMascotFusion.GetDialog())
    m_pMascotGui.Link(m_pMascotSkillReMake.GetDialog())
    AddDialog(m_pMascotRemoteSellGui, CMascotRemoteSellGui, "MascotRemoteSellGui", DIALOG_MASCOT_REMOTE_SELL)

    # party
    AddDialog(m_pPartyMenu, CPartyMenu, "PartyMenuGui", DIALOG_PARTYMENU )

    # 사이드 다이얼로그 컨트롤
    AddDialog(m_pSideDialogControl, CSideDialogControlGui, "SideDialogControlGui", DIALOG_SIDEDIALOG_CONTROLLER )

    # BroadCast Gui
    AddDialog(m_pBroadCastGui, CBroadCastGui, "BroadCastGui", DIALOG_BROADCAST )

    AddDialog(m_pBroadCastSystem, CBroadCastSystem, "BroadCastSystem", DIALOG_BROADCAST_SYSTEM)

    AddDialog(m_pSkillAbilitySetGui, CSkillAbilitySetGui, "SkillAbilitySetGui", DIALOG_SKILLABILITYSET )

    AddDialog(m_pSkillAbilityUseGui, CSkillAbilityUseGui, "SkillAbilityUseGui", DIALOG_SKILLABILITYUSE )

    AddDialog(m_pHTBRpUse, CSkillHtbRpUse, "SkillHtbRpUse", DIALOG_SKILL_HTB_RPUSE )

    # GM Gui Group
    if pAvatarInfo.sCharPf.bIsGameMaster:
        m_pGMGuiGroup = NTL_NEW CGMGuiGroup
        if not m_pGMGuiGroup.Create():
            m_pGMGuiGroup.Destroy()
            NTL_DELETE(m_pGMGuiGroup)

    # NetPyShop
    AddDialog(m_pNetPyShopGui, CNetPyShopGui, "NetPyShopGui", DIALOG_NETPYSHOP)
    AddDialog(m_pNetPyShopCartGui, CNetPyShopCartGui, "NetPyShopCartGui", DIALOG_NETPYSHOP_TRADE)

    # Gift Shop (Wagu Point Shop)
    AddDialog(m_pGiftShopGui, CGiftShopGui, "GiftShopGui", DIALOG_GIFTSHOP)
    AddDialog(m_pGiftShopCartGui, CGiftShopCartGui, "GiftShopCartGui", DIALOG_GIFTSHOP_TRADE)

    # Dragonball scramble
    AddDialog(m_pDBScrambleConfirmGui, CDBScrambleConfirmGui, "DBScrambleConfirmGui", DIALOG_DBSCRAMBLE_CONFIRM)

    # Link Move
    m_pNPCShop.Link( m_pTradeCart.GetDialog() )
    m_pNetPyShopGui.Link( m_pNetPyShopCartGui.GetDialog() )
    m_pGiftShopGui.Link( m_pGiftShopCartGui.GetDialog() )
    m_pWarehouseBar.Link( m_pWarehouse_1.GetDialog() )
    m_pWarehouseBar.Link( m_pWarehouse_2.GetDialog() )
    m_pWarehouseBar.Link( m_pWarehouse_3.GetDialog() )
    m_pWarehouseBar.Link( m_pWarehouseCommon.GetDialog() )


    #Show rating
    #if( eDBO_SERVICE_PUBLISHER_CJI_KOR == eService ) // by daneos
    if True:  # scoped block (python does not have those, so here is an if)
        m_pDeliverationRankContainer = NTL_NEW CDeliberationRankContainer
        if not m_pDeliverationRankContainer.Create():
            m_pDeliverationRankContainer.Destroy()
            NTL_DELETE(m_pDeliverationRankContainer)
            NTL_RETURN(False)

    # Commercial extend confirm dialog
    AddDialog(m_pCommercialExtendGui, CCommercialExtendGui, "CommercialExtendGui", DIALOG_DURATION_EXTEND_CONFIRM)


    # by daneos
    AddDialog(m_pHoiPoiMixRecipeGui, CHoiPoiMixRecipeGui, "CHoiPoiMixRecipeGui", DIALOG_HOIPOIMIX_RECIPE)
    AddDialog(m_pHoiPoiMixCraftGui, CHoiPoiMixCraftGui, "CHoiPoiMixCraftGui", DIALOG_HOIPOIMIX_CRAFT)
    m_pHoiPoiMixRecipeGui.Link(m_pHoiPoiMixCraftGui.GetDialog())

    AddDialog(m_pItemBindSealingGui, CItemBindSealingGui, "ItemBindSealingGui", DIALOG_BIND_SEALING)

    AddDialog(m_pHLShopGui, CHLShopGui, "HLShopGui", DIALOG_HLSHOP)
    AddDialog(m_pYardratWarehouseGui, CYardratWarehouseGui, "CYardratWarehouseGui", DIALOG_HLSHOP_WAREHOUSE)
    m_pHLShopGui.Link(m_pYardratWarehouseGui.GetDialog())
    AddDialog(m_pHLShopBuyGui, CHLShopBuyGui, "HLShopBuyGui", DIALOG_HLSHOP_BUY)
    AddDialog(m_pHLShopBuyConfirmGui, CHLShopBuyConfirmGui, "HLShopBuyConfirmGui", DIALOG_HLSHOP_BUY_CONFIRM)
    AddDialog(m_pHLShopGiftGui, CHLShopGiftGui, "HLShopGiftGui", DIALOG_HLSHOP_GIFT)
    AddDialog(m_pHLShopGiftConfirmGui, CHLShopGiftConfirmGui, "HLShopGiftConfirmGui", DIALOG_HLSHOP_GIFT_CONFIRM)
    AddDialog(m_pWaguMachineInfoGui, CWaguMachineInfoGui, "WaguMachineInfoGui", DIALOG_HLSHOP_WAGU_INFO)
    m_pHLShopGui.Link(m_pWaguMachineInfoGui.GetDialog())

    AddDialog(m_pItemSwapGui, CItemSwapGui, "ItemSwapGui", DIALOG_ITEM_EXCHANGE_SHOP)
    AddDialog(m_pItemSwapCartGui, CItemSwapCartGui, "ItemSwapCartGui", DIALOG_ITEM_EXCHANGE_CART)
    m_pItemSwapGui.Link(m_pItemSwapCartGui.GetDialog())

    AddDialog(m_pAuctionHouseGui, CAuctionHouseGui, "AuctionHouseGui", DIALOG_AUCTION_HOUSE)

    AddDialog(m_pItemOptionRestructureGui, CItemOptionRestructureGui, "CItemOptionRestructureGui", DIALOG_ITEM_OPTIONRESTRUCTURE)
    AddDialog(m_pQuickTeleportGui, CQuickTeleportGui, "CQuickTeleportGui", DIALOG_QUICK_TELEPORT)

    AddDialog(m_pPlayerTitle, CPlayerTitleGui, "PlayerTitleGui", DIALOG_PLAYER_TITLE)

    AddDialog(m_pCCBDBoardGui, CCCBDBoardGui, "CCBDBoardGui", DIALOG_CCBD_BOARD)

    # Dragon World Challenge, the reward stays when the dwc world is left right after it
    AddDialog(m_pDwcFieldListGui, CDwcFieldListGui, "DwcFieldListGui", DIALOG_DWC_FIELDLIST)
    AddDialog(m_pDwcChallengeGui, CDwcChallengeGui, "DwcChallengeGui", DIALOG_DWC_CHALLENGE)
    AddDialog(m_pDwcRewardGui, CDwcRewardGui, "DwcRewardGui", DIALOG_DWC_REWARD)
    AddDialog(m_pDwcHeroInfoGui, CDwcHeroInfoGui, "DwcHeroInfoGui", DIALOG_DWC_HEROINFO)
    AddDialog(m_pDwcScenarioInfoGui, CDwcScenarioInfoGui, "DwcScenarioInfoGui", DIALOG_DWC_SCENARIO_INFO)
    AddDialog(m_pDwcScenarioMainGui, CDwcScenarioMainGui, "DwcScenarioMainGui", DIALOG_DWC_SCENARIO_MAIN)
    AddDialog(m_pDwcPrologGui, CDwcPrologGui, "DwcPrologGui", DIALOG_DWC_PROLOG)
    AddDialog(m_pDwcBackGroundGui, CDwcBackGroundGui, "DwcBackGroundGui", DIALOG_DWC_BACKGROUND)

    # Event reward of the event manager npc
    AddDialog(m_pEventRewardMainGui, CEventRewardMainGui, "EventRewardMainGui", DIALOG_EVENTREWARD_MAIN)
    AddDialog(m_pEventRewardSubGui, CEventRewardSubGui, "EventRewardSubGui", DIALOG_EVENTREWARD_SUB)



    # gui manager signal
    pGuiMgr = CNtlPLGuiManager.GetInstance().GetGuiManager()
    m_slotPaint = pGuiMgr.SigPaint().Connect(self, CGameGuiGroup.OnPaint)

    LinkMsg(g_EventSobInfoUpdate)
    LinkMsg(g_EventSummonPet)
    LinkMsg(g_EventChangeWorldConceptState)
    LinkMsg(g_EventTMQCleintState)
    LinkMsg(g_EventPartyUpdateValue)
    LinkMsg(g_EventGameServerChangeOut)
    LinkMsg(g_EventGuildWarehouseNotify)
    LinkMsg(g_EventNotifyGuild)
    LinkMsg(g_EventTransform)
    LinkMsg(g_EventPetition)
    LinkMsg(g_EventSobVehicleEngine)
    LinkMsg(g_EventDebug_for_Developer)
    LinkMsg(g_EventDialog)
    LinkMsg(g_EventDojoStateNotify)

    # Mascot events
    LinkMsg(g_EventMascotSummon)
    LinkMsg(g_EventMascotUnSummon)

    GetDialogManager().OpenDefaultDialog()

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CGameGuiGroup::Destroy")

    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventSummonPet)
    UnLinkMsg(g_EventChangeWorldConceptState)
    UnLinkMsg(g_EventTMQCleintState)
    UnLinkMsg(g_EventPartyUpdateValue)
    UnLinkMsg(g_EventGameServerChangeOut)
    UnLinkMsg(g_EventGuildWarehouseNotify)
    UnLinkMsg(g_EventNotifyGuild)
    UnLinkMsg(g_EventTransform)
    UnLinkMsg(g_EventPetition)
    UnLinkMsg(g_EventSobVehicleEngine)
    UnLinkMsg(g_EventDebug_for_Developer)
    UnLinkMsg(g_EventDialog)
    UnLinkMsg(g_EventDojoStateNotify)

    # Mascot
    UnLinkMsg(g_EventMascotSummon)
    UnLinkMsg(g_EventMascotUnSummon)

    CTBGui.DeleteInstance()
    CRBGui.DeleteInstance()

    CDBCNarrationGui.DeleteInstance()
    CBalloonManager.DeleteInstance()
    CPetStatusBarGui.DeleteInstance()
    CPetSkillWindowGui.DeleteInstance()

    # Mascot
    CMascotStatusBarGui.DeleteInstance()

    RemoveDialog(m_pItemOptionRestructureGui)
    RemoveDialog(m_pQuickTeleportGui)

    CTMQRewardGui.DestroyInstance()
    CTMQStatusGui.DestroyInstance()

    CCCBDStatusGui.DestroyInstance()
    CDwcStatusGui.DestroyInstance()

    CGuildWarehouseBar.DestroyInstance()

    RemoveDialog(m_pDropItemInfoGuiList)
    RemoveDialog(m_pDropItemInfoGui)
    RemoveDialog(m_pSubGauge)
    RemoveDialog(m_pHp)
    RemoveDialog(m_pChat)
    RemoveDialog(m_pQuickSlot)
    RemoveDialog(m_pExp)

    if m_pMainMenu:
        m_pMainMenu.Destroy()
        NTL_DELETE(m_pMainMenu)

    RemoveDialog(m_pESCMenu)
    RemoveDialog(m_pMinimap)
    RemoveDialog(m_pTargetHp)
    RemoveDialog(m_pStatusWindow)
    RemoveDialog(m_pBagSlot)
    RemoveDialog(m_pSkillWindow)
    RemoveDialog(m_pNPCShop)
    RemoveDialog(m_pTradeCart)
    RemoveDialog(m_pScouterMeasureDlg)
    RemoveDialog(m_pScouterPCInfoViewer)
    RemoveDialog(m_pCommunity)
    RemoveDialog(m_pPlayerTitle)
    RemoveDialog(m_pItemChangeBattleAttribute)
    RemoveDialog(m_pItemUpgrade)
    RemoveDialog(m_pSmithy)

    if m_pQuest:
        m_pQuest.Destroy()
        NTL_DELETE( m_pQuest )

    RemoveDialog(m_pWarehouseBar)
    RemoveDialog(m_pWarehouse_1)
    RemoveDialog(m_pWarehouse_2)
    RemoveDialog(m_pWarehouse_3)
    RemoveDialog(m_pWarehouseCommon)
    RemoveDialog(m_pCautionNotify)
    RemoveDialog(m_pTerritoryNotify)
    RemoveDialog(m_pPublicNotify)
    RemoveDialog(m_pActionNotify)
    RemoveDialog(m_pGroupNotify)
    RemoveDialog(m_pNameNotify)
    RemoveDialog(m_pHTBRpResult)
    RemoveDialog(m_pWorldMap)
    RemoveDialog(m_pOptionWindowGui)
    RemoveDialog(m_pSideIconGui)
    RemoveDialog(m_pHelpWindowGui)
    RemoveDialog(m_pHelpWindowGuiByEvent)
    RemoveDialog(m_pPrivateShopGui)
    RemoveDialog(m_pPrivateShopCartGui)
    RemoveDialog(m_pRBBoardGui)
    # RemoveDialog(m_pRBChallengeGui);
    RemoveDialog(m_pTMQBoard)
    RemoveDialog(m_pUDBoard)
    RemoveDialog(m_pMailSystemGui)
    RemoveDialog(m_pMailSystemReadGui)
    RemoveDialog(m_pBackboardGui)
    RemoveDialog(m_pPortalGui)
    RemoveDialog(m_pObjectClickGui)
    RemoveDialog(m_pFlashNotify)
    RemoveDialog(m_pFriendListGui)
    RemoveDialog(m_pInterfaceShakeGui)
    RemoveDialog(m_pRankBoardGui)
    RemoveDialog(m_pMascotGui)
    RemoveDialog(m_pCommuTargetGui)
    RemoveDialog(m_pTimeNotifyGui)
    #RemoveDialog(m_pNetConnectBox);
    RemoveDialog(m_pSideDialogControl)
    RemoveDialog(m_pTutorialDialogFocus)
    RemoveDialog(m_pTutorialExample)
    RemoveDialog(m_pTutorialMessage)
    RemoveDialog(m_pToturialConfirm)
    RemoveDialog(m_pTBGambleResult)
    RemoveDialog(m_pChannelChange)
    RemoveDialog(m_pGroupChatManager)
    RemoveDialog(m_pGMChatting)
    RemoveDialog(m_pPetition)
    RemoveDialog(m_pPetitionSatisfaction)
    RemoveDialog(m_pBroadCastGui)
    RemoveDialog(m_pBroadCastSystem)
    RemoveDialog(m_pPartyMenu)
    RemoveDialog(m_pSkillAbilitySetGui)
    RemoveDialog(m_pSkillAbilityUseGui)
    RemoveDialog(m_pHTBRpUse)
    RemoveDialog(m_pVehicle)
    RemoveDialog(m_pDeveloperPreviewGui)
    RemoveDialog(m_pDojoInfoGui)
    RemoveDialog(m_pDogiGui)
    RemoveDialog(m_pDojoUpgrade)
    RemoveDialog(m_pScrambleStatusGui)
    RemoveDialog(m_pScrambleNotify)
    RemoveDialog(m_pNetPyShopGui)
    RemoveDialog(m_pNetPyShopCartGui)
    RemoveDialog(m_pGiftShopGui)
    RemoveDialog(m_pGiftShopCartGui)
    RemoveDialog(m_pDBScrambleConfirmGui)
    RemoveDialog(m_pCommercialExtendGui)
    RemoveDialog(m_pItemBindSealingGui)
    RemoveDialog(m_pHoiPoiMixRecipeGui)
    RemoveDialog(m_pHoiPoiMixCraftGui)
    RemoveDialog(m_pHLShopGui)
    RemoveDialog(m_pYardratWarehouseGui)
    RemoveDialog(m_pHLShopBuyGui)
    RemoveDialog(m_pHLShopBuyConfirmGui)
    RemoveDialog(m_pHLShopGiftGui)
    RemoveDialog(m_pHLShopGiftConfirmGui)
    RemoveDialog(m_pWaguMachineInfoGui)
    RemoveDialog(m_pItemSwapGui)
    RemoveDialog(m_pItemSwapCartGui)
    RemoveDialog(m_pAuctionHouseGui)
    RemoveDialog(m_pCCBDBoardGui)
    RemoveDialog(m_pCCBDNotifyGui)
    RemoveDialog(m_pCCBDRewardGui)
    RemoveDialog(m_pDwcFieldListGui)
    RemoveDialog(m_pDwcChallengeGui)
    RemoveDialog(m_pDwcRewardGui)
    RemoveDialog(m_pDwcHeroInfoGui)
    RemoveDialog(m_pDwcScenarioInfoGui)
    RemoveDialog(m_pDwcScenarioMainGui)
    RemoveDialog(m_pDwcPrologGui)
    RemoveDialog(m_pDwcBackGroundGui)
    RemoveDialog(m_pEventRewardMainGui)
    RemoveDialog(m_pEventRewardSubGui)

    # Mascot
    RemoveDialog(m_pMascotGui)
    RemoveDialog(m_pMascotFusion)
    RemoveDialog(m_pMascotSkillReMake)
    RemoveDialog(m_pMascotRemoteSellGui)

    if m_pCinematicGui:
        m_pCinematicGui.Destroy()
        NTL_DELETE( m_pCinematicGui )


    if m_pDeliverationRankContainer:
        m_pDeliverationRankContainer.Destroy()
        NTL_DELETE(m_pDeliverationRankContainer)


    if m_pGMGuiGroup:
        m_pGMGuiGroup.Destroy()
        NTL_DELETE(m_pGMGuiGroup)

    CDiceManager.DeleteInstance()

    CPopupManager.DeleteInstance()

    CInfoWndManager.DeleteInstance()

    CIconMoveManager.DeleteInstance()

    CAltarGui.DeleteInstance()
    CDBCRewardGUI.DeleteInstance()
    CDBCDragonDialogGUI.DeleteInstance()

    GetNtlGuiManager().DestroyPLGuiGroup()

    GetDialogManager().DestoryInstance()
    # disconnect gui manager signal
    pGuiMgr = CNtlPLGuiManager.GetInstance().GetGuiManager()

    pGuiMgr.SigPaint().Disconnect(m_slotPaint)

    UnloadCommonScript()

    NTL_RETURNVOID()

def HandleEvents(self, pMsg) -> None:
    NTL_FUNCTION("CGameGuiGroup::HandleEvents")

    if pMsg.Id == g_EventSobInfoUpdate:
        pUpdate = SNtlEventSobInfoUpdate(pMsg.pData)
        if pUpdate.uiUpdateType == EVENT_AIUT_DIE:
            if pUpdate.hSerialId == Logic_GetAvatarTargetHandle():
                Logic_SobTarget(INVALID_SERIAL_ID, INVALID_BYTE)

            # to do: check if regen box already shown
            Logic_ShowRegenBox()
    elif pMsg.Id == g_EventSummonPet:  # 소환수가 소환되면 소환수 UI들의 객체를 생성하고 표시한다.
        pData = SDboEventSummonPet(pMsg.pData)

        if pData.bCreate:
            GetDialogManager().RegistDialog( DIALOG_PET_STATUSBAR, CPetStatusBarGui.GetInstance(), CPetStatusBarGui.SwitchDialog )
            CPetStatusBarGui.GetInstance().SetPetID(pData.uiSerialID)

            GetDialogManager().RegistDialog( DIALOG_PET_SKILL_SLOT, CPetSkillWindowGui.GetInstance(), CPetSkillWindowGui.SwitchDialog )
            CPetSkillWindowGui.GetInstance().SetPetID(pData.uiSerialID, CPetSkillWindowGui.E_PET_TYPE_SUMMON)

            GetDialogManager().LocationDialogs(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

            GetDialogManager().OpenDialog(DIALOG_PET_STATUSBAR)
            GetDialogManager().OpenDialog(DIALOG_PET_SKILL_SLOT)
    elif pMsg.Id == g_EventTransform:
        GetDialogManager().RegistDialog( DIALOG_PET_SKILL_SLOT, CPetSkillWindowGui.GetInstance(), CPetSkillWindowGui.SwitchDialog )
        CPetSkillWindowGui.GetInstance().HandleEvents(pMsg)

        GetDialogManager().LocationDialogs(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())
    elif pMsg.Id == g_EventChangeWorldConceptState:
        pEvent = SNtlEventWorldConceptState( pMsg.pData )

        if pEvent.eWorldConcept == WORLD_PLAY_TIME_MACHINE:
            if pEvent.uiState == WORLD_STATE_ENTER:
                CTMQRewardGui.CreateInstance()
                CTMQStatusGui.CreateInstance()

                GetDialogManager().LocationDialogs(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())
            elif pEvent.uiState == WORLD_STATE_EXIT:
                GetDialogManager().CloseDialog(DIALOG_TELECAST)

                CTMQRewardGui.DestroyInstance()
                CTMQStatusGui.DestroyInstance()
        elif pEvent.eWorldConcept == WORLD_PLAY_TUTORIAL:
            if pEvent.uiState == WORLD_STATE_EXIT:
                GetDialogManager().UnRegistDialog(DIALOG_TUTORIAL_DIALOG_FOCUS)
                GetDialogManager().UnRegistDialog(DIALOG_TUTORIAL_EXAMPLE)
                GetDialogManager().UnRegistDialog(DIALOG_TUTORIAL_MESSAGE)
                GetDialogManager().UnRegistDialog(DIALOG_TUTORIAL_CONFIRM)

                RemoveDialog(m_pTutorialDialogFocus)
                RemoveDialog(m_pTutorialExample)
                RemoveDialog(m_pTutorialMessage)
                RemoveDialog(m_pToturialConfirm)
        elif pEvent.eWorldConcept == WORLD_PLAY_DOJO_SCRAMBLE:
            if pEvent.uiState == WORLD_STATE_ENTER:
                AddDialog_no_return(m_pScrambleNotify, CScrambleNotifyGui, "CScrambleNotifyGui", DIALOG_SCRAMBLE_NOTIFY)
                GetDialogManager().LocationDialogs(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())
            elif pEvent.uiState == WORLD_STATE_EXIT:
                GetDialogManager().UnRegistDialog(DIALOG_SCRAMBLE_NOTIFY)
                RemoveDialog(m_pScrambleNotify)
        elif pEvent.eWorldConcept == WORLD_PLAY_CCBD:
            if pEvent.uiState == WORLD_STATE_ENTER:
                CCCBDStatusGui.CreateInstance()
                AddDialog_no_return(m_pCCBDNotifyGui, CCCBDNotifyGui, "CCCBDNotifyGui", DIALOG_CCBD_NOTIFY)
                AddDialog_no_return(m_pCCBDRewardGui, CCCBDRewardGui, "CCCBDRewardGui", DIALOG_CCBD_REWARD)

                GetDialogManager().LocationDialogs(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())
            elif pEvent.uiState == WORLD_STATE_EXIT:
                GetDialogManager().UnRegistDialog(DIALOG_CCBD_NOTIFY)
                RemoveDialog(m_pCCBDNotifyGui)

                GetDialogManager().UnRegistDialog(DIALOG_CCBD_REWARD)
                RemoveDialog(m_pCCBDRewardGui)

                CCCBDStatusGui.DestroyInstance()
        elif pEvent.eWorldConcept == WORLD_PLAY_DWC:
            if pEvent.uiState == WORLD_STATE_ENTER:
                CDwcStatusGui.CreateInstance()

                GetDialogManager().LocationDialogs(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())
            elif pEvent.uiState == WORLD_STATE_EXIT:
                CDwcStatusGui.DestroyInstance()

                # the windows about the dwc played close with it (tw: also the reward of the last mission)
                GetDialogManager().CloseDialog(DIALOG_DWC_REWARD)
                GetDialogManager().CloseDialog(DIALOG_DWC_BACKGROUND)
                GetDialogManager().CloseDialog(DIALOG_DWC_SCENARIO_MAIN)
                GetDialogManager().CloseDialog(DIALOG_DWC_PROLOG)
    elif pMsg.Id == g_EventTMQCleintState:
        pEvent = SNtlEventTMQServerState( pMsg.pData )

        if pEvent.eWorldConcept != WORLD_PLAY_TUTORIAL:
            NTL_RETURNVOID()

        if pEvent.uiState == WORLD_STATE_TMQ_TERRAIN_READY:
            AddDialog_no_return(m_pTutorialDialogFocus, CTutorialDialogFocus, "CTutorialDialogFocus", DIALOG_TUTORIAL_DIALOG_FOCUS)
            AddDialog_no_return(m_pTutorialExample, CTutorialExampleGui, "CTutorialExample", DIALOG_TUTORIAL_EXAMPLE)
            AddDialog_no_return(m_pTutorialMessage, CTutorialMessageGui, "CTutorialMessage", DIALOG_TUTORIAL_MESSAGE)
            AddDialog_no_return(m_pToturialConfirm, CTutorialConfirmGui, "CTutorialConfirm", DIALOG_TUTORIAL_CONFIRM)

            GetDialogManager().LocationDialogs(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())
    elif pMsg.Id == g_EventPartyUpdateValue:
        pEvent = SNtlEventPartyUpdate(pMsg.pData)

        if pEvent.iMessage == PMT_PARTY_CREATE:
            # 파티 생성시 파티 인벤이 TMQ 사이드 다이얼로그를 가리는 것을 막기 위해
            pSideDialogControlGui = GetDialogManager().GetDialog(DIALOG_SIDEDIALOG_CONTROLLER)
            if pSideDialogControlGui:
                pSideDialogControlGui.SelectButtonType(SDIALOG_TMQ_STATUS)
            else:
                DBO_FAIL("Not exist side dialog control gui")
        elif pEvent.iMessage == PMT_PARTY_LEAVE:
            pass  # TODO(snake): port the rest of this
    elif pMsg.Id == g_EventGameServerChangeOut:
        # 길드 정보 삭제
        GetDialogManager().CloseDialog(DIALOG_GUILD_WAREHOUSEBAR)
        GetDialogManager().SwitchBag(False)
        CGuildWarehouseBar.DestroyInstance()

        # 파티 정보 삭제
        m_pPartyMenu.ResetPartyMenu()
    elif pMsg.Id == g_EventGuildWarehouseNotify:
        pEvent = SNtlGuildWarehouseNotify( pMsg.pData )

        if pEvent.byMessage == GUILD_WAREHOUSE_EVENT_START:
            CGuildWarehouseBar.CreateInstance()
            GetDialogManager().SwitchBag(True)
            GetDialogManager().OpenDialog(DIALOG_GUILD_WAREHOUSEBAR, INVALID_SERIAL_ID, False)
        elif pEvent.byMessage == GUILD_WAREHOUSE_EVENT_END:
            GetDialogManager().SwitchBag(False)
            CGuildWarehouseBar.DestroyInstance()
    elif pMsg.Id == g_EventNotifyGuild:
        pEvent = SNtlEventNotifyGuild( pMsg.pData )

        if pEvent.iMessage == SLGE_DISBAND:
            GetDialogManager().CloseDialog(DIALOG_GUILD_WAREHOUSEBAR)
            GetDialogManager().SwitchBag(False)
            CGuildWarehouseBar.DestroyInstance()
    elif pMsg.Id == g_EventPetition:
        pEvent = SDboEventPetition( pMsg.pData )

        match pEvent.uiEventType:
            case PETITON_OPEN_DILAOG:
                if m_pPetition == None:
                    AddDialog_no_return(m_pPetition, CPetitionGui, "Petition", DIALOG_PETITION )

                GetDialogManager().OpenDialog(DIALOG_PETITION)

                break
            case PETITON_CLOSE_DILAOG:
                GetDialogManager().UnRegistDialog(DIALOG_PETITION)
                RemoveDialog(m_pPetition)
                break
            case PETITON_CHATTING_START:
                AddDialog_no_return(m_pGMChatting, CGMChatGui, "GMChatGui", DIALOG_GM_CHATTING )
                GetDialogManager().OpenDialog(DIALOG_GM_CHATTING)
                break
            case PETITON_CHATTING_END:
                GetDialogManager().UnRegistDialog(DIALOG_GM_CHATTING)
                RemoveDialog(m_pGMChatting)

                if GetPetitionManager().IsNeedSatisfation():
                    # 유저 진정 만족도 조사
                    AddDialog_no_return(m_pPetitionSatisfaction, CPetitionSatisfaction, "PetitionSatisfaction", DIALOG_PETITION_SATISFACTION )
                    GetDialogManager().LocationDialogs(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())
                    GetDialogManager().OpenDialog(DIALOG_PETITION_SATISFACTION)

                break
            case PETITON_FINISH_RESEARCH_SATISFACTION:
                GetDialogManager().UnRegistDialog(DIALOG_PETITION_SATISFACTION)
                RemoveDialog(m_pPetitionSatisfaction)
                break
    elif pMsg.Id == g_EventSobVehicleEngine:
        pEvent = SNtlEventSobVehicleEngine( pMsg.pData )

        if pEvent.hSerialId != Logic_GetAvatarHandle():
            NTL_RETURNVOID()

        if pEvent.byMessage == VEHICLE_READY:
            pSobItem = CNtlSobItem( GetNtlSobManager().GetSobObject(pEvent.uiParam) )
            if not pSobItem:
                DBO_FAIL("g_EventSobVehicleEngine, Not exist sob item of handle : " << pEvent.uiParam)
                NTL_RETURNVOID()

            pSobItemAttr = CNtlSobItemAttr( pSobItem.GetSobAttr() )
            pITEM_TBLDAT = pSobItemAttr.GetItemTbl()

            if pITEM_TBLDAT.byItem_Type != ITEM_TYPE_CAPSULE:
                DBO_FAIL("g_EventSobVehicleEngine, Not vehicle capsule item of handle : " << pEvent.uiParam)
                NTL_RETURNVOID()

            AddDialog_no_return(m_pVehicle, CVehicleGui, "Vehicle", DIALOG_VEHICLE )
            if not m_pVehicle:
                NTL_RETURNVOID()

            if False == m_pVehicle.RegVehicleInfo(pSobItem):
                GetDialogManager().UnRegistDialog(DIALOG_VEHICLE)
                RemoveDialog(m_pVehicle)
                NTL_RETURNVOID()

            GetDialogManager().LocationDialogs(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())
            GetDialogManager().OpenDialog(DIALOG_VEHICLE)
        elif pEvent.byMessage == VEHICLE_ENGINE_END:
            GetDialogManager().UnRegistDialog(DIALOG_VEHICLE)
            RemoveDialog(m_pVehicle)
    elif pMsg.Id == g_EventDebug_for_Developer:
        pEvent = sDboDeveloperData( pMsg.pData )

        match pEvent.uiType:
            case DEVELOPER_PREVIEW_OPEN:
                if m_pDeveloperPreviewGui == None:
                    m_pDeveloperPreviewGui = NTL_NEW CDeveloperPreviewGui("DeveloperPreview")
                    if not m_pDeveloperPreviewGui.Create():
                        m_pDeveloperPreviewGui.Destroy()
                        NTL_DELETE(m_pDeveloperPreviewGui)
                    CNtlPLGuiManager.GetInstance().AddGui(m_pDeveloperPreviewGui)
                break
            case DEVELOPER_PREVIEW_CLOSE:
                RemoveDialog(m_pDeveloperPreviewGui)
                break
    elif pMsg.Id == g_EventDialog:
        pEvent = SDboEventDialog( pMsg.pData )

        if DIALOGEVENT_CREATE_DOJO_GUI == pEvent.iType:
            # 게임중 이 GUI가 필요하지 않을 수도 빈번하게 호출할 수도 있기에
            # 처음 호출시 생성하고 종료할 때까지 보존한다
            if m_pDojoInfoGui == None:
                AddDialog_no_return(m_pDojoInfoGui, CDojoInfoGui, "DojoInfo", DIALOG_DOJO_INFO)

            if m_pDogiGui == None:
                AddDialog_no_return(m_pDogiGui, CDogiGui, "DogiGui", DIALOG_DOGI)

            if m_pDojoUpgrade == None:
                AddDialog_no_return(m_pDojoUpgrade, CDojoUpradeGui, "DojoUpgrade", DIALOG_DOJO_UPGRADE)
    elif pMsg.Id == g_EventDojoStateNotify:
        pEvent = SNtlEventDojoMessage( pMsg.pData )

        if eDBO_DOJO_STATUS_READY <= pEvent.byDojoState and pEvent.byDojoState <= eDBO_DOJO_STATUS_END:
            if not m_pScrambleStatusGui:
                pAvatar = GetNtlSLGlobal().GetSobAvatar()
                if not pAvatar:
                    NTL_RETURNVOID()

                pDojo = pAvatar.GetDojo()
                pSCRAMBLE_INFO = pDojo.GetScramble()
                if not pSCRAMBLE_INFO:
                    NTL_RETURNVOID()

                if pSCRAMBLE_INFO.uiScrambleDojoTableIndex != pEvent.uiDojoTableIndex:
                    NTL_RETURNVOID()


                AddSideDialog_no_return(m_pScrambleStatusGui, CScrambleStatusGui, "CScrambleStatusGui", SDIALOG_SCRAMBLE_STATUS)
                GetSideDialogManager().OpenDialog(SDIALOG_SCRAMBLE_STATUS)

                m_uiScrambleStatusDojoIdx = pEvent.uiDojoTableIndex
        elif eDBO_DOJO_STATUS_NORMAL == pEvent.byDojoState and m_pScrambleStatusGui:
            # every player hears when a dojo goes back to normal, only close the war we take part in.
            # Compared with the dojo the panel was opened for: the avatar's scramble info is already gone
            # when the war ends, it is recreated by the teleport back to the normal channel.
            if m_uiScrambleStatusDojoIdx == pEvent.uiDojoTableIndex:
                GetSideDialogManager().UnRegistDialog(SDIALOG_SCRAMBLE_STATUS)
                RemoveDialog(m_pScrambleStatusGui)
                m_uiScrambleStatusDojoIdx = INVALID_TBLIDX

    # Mascot
    elif pMsg.Id == g_EventMascotUnSummon:
        GetDialogManager().CloseDialog(DIALOG_MASCOT_STATUS_BAR)

        # only the status bars move, a full relayout would recentre every open window
        GetDialogManager().LocationMascotStatusBar()
    elif pMsg.Id == g_EventMascotSummon:
        pData = SDboEventMascotOperate(pMsg.pData)

        GetDialogManager().RegistDialog(DIALOG_MASCOT_STATUS_BAR, CMascotStatusBarGui.GetInstance(), CMascotStatusBarGui.SwitchDialog)
        CMascotStatusBarGui.GetInstance().SetMascotID(pData.index)
        GetDialogManager().OpenDialog(DIALOG_MASCOT_STATUS_BAR)
        GetDialogManager().LocationMascotStatusBar()

    NTL_RETURNVOID()

def OnPaint(self) -> None:
    GetIconMoveManager().Render()

def LoadCommonScript(self) -> None:
    pResMgr = CNtlPLGuiManager.GetInstance().GetReourceManager()
    pSurMgr = CNtlPLGuiManager.GetInstance().GetSurfaceManager()

    pResMgr.AddPage("gui\\Game.rsr")
    pSurMgr.AddPage("gui\\GameCommon.srf")
    pSurMgr.AddPage("gui\\CommonNumber.srf")
    pSurMgr.AddPage("gui\\CommonNumber2.srf")
    pSurMgr.AddPage("gui\\CommonNumber3.srf")
    pSurMgr.AddPage("gui\\particle\\DBO_2DParticle.srf")

def UnloadCommonScript(self) -> None:
    pResMgr = CNtlPLGuiManager.GetInstance().GetReourceManager()
    pSurMgr = CNtlPLGuiManager.GetInstance().GetSurfaceManager()

    pResMgr.RemovePage("Game.rsr")
    pSurMgr.RemovePage("GameCommon.srf")
    pSurMgr.RemovePage("CommonNumber.srf")
    pSurMgr.RemovePage("CommonNumber2.srf")
    pSurMgr.RemovePage("CommonNumber3.srf")
    pSurMgr.RemovePage("DBO_2DParticle.srf" )
