# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DialogManager_Rule.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DialogManager_Rule.cpp` (1058 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# gui
from gui_component import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)


# simulation
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlInventory import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from DboTLDefine import *  # noqa: F403 (it is fine)

# dbo
from AlarmManager import *  # noqa: F403 (it is fine)
from CursorManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from MinimapGui import *  # noqa: F403 (it is fine)
from WorldMap import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from CommunityGui import *  # noqa: F403 (it is fine)
from SideDialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)
from DiceManager import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)

# 占쌓쏙옙트
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPLSun import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)



def RegisteRegularDialog(self) -> "VOID":
    m_mapRegular[DIALOG_TRADECART] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_STATUS] = dRDA_NORMAL
    m_mapRegular[DIALOG_SKILL] = dRDA_NORMAL
    m_mapRegular[DIALOG_COMMUNITY] = dRDA_NORMAL
    m_mapRegular[DIALOG_OPTIONWND] = dRDA_NORMAL
    m_mapRegular[DIALOG_HELPWND] = dRDA_NORMAL
    m_mapRegular[DIALOG_QUESTPROGRESS] = dRDA_NORMAL
    m_mapRegular[DIALOG_NPCSHOP] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_QUESTLIST] = dRDA_NORMAL
    m_mapRegular[DIALOG_QUESTPROPOSAL] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_QUESTREWARD] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_ITEM_CHANGE_BATTLE_ATTRIBUTE] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_WAREHOUSEBAR] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_PRIVATESHOP] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_MAILSYSTEM] = dRDA_NORMAL
    m_mapRegular[DIALOG_MAILSYSTEM_READ] = dRDA_NORMAL
    m_mapRegular[DIALOG_RBCHALLENGE] = dRDA_NORMAL
    m_mapRegular[DIALOG_RBBOARD] = dRDA_NORMAL
    m_mapRegular[DIALOG_QUESTMESSAGE] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_FRIEND_LIST] = dRDA_NORMAL
    m_mapRegular[DIALOG_GUILD_WAREHOUSEBAR] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_HOIPOIMIX_RECIPE] = dRDA_NORMAL
    m_mapRegular[DIALOG_HOIPOIMIX_CRAFT] = dRDA_NORMAL
    m_mapRegular[DIALOG_BIND_SEALING] = dRDA_NORMAL
    m_mapRegular[DIALOG_AUCTION_HOUSE] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_DOJO_INFO] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_DOJO_ACCOUNT] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_DOGI] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_DOJO_UPGRADE] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_NETPYSHOP] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_GIFTSHOP] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_DBSCRAMBLE_CONFIRM] = dRDA_NORMAL | dRDA_EXCLUSIVE

    m_mapRegular[DIALOG_ITEM_EXCHANGE_SHOP] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_PLAYER_TITLE] = dRDA_NORMAL

    m_mapRegular[DIALOG_HLSHOP] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_HLSHOP_WAREHOUSE] = dRDA_NORMAL | dRDA_NOT_ESC
    m_mapRegular[DIALOG_HLSHOP_BUY] = dRDA_NORMAL | dRDA_NOT_ESC
    m_mapRegular[DIALOG_HLSHOP_BUY_CONFIRM] = dRDA_NORMAL | dRDA_NOT_ESC
    m_mapRegular[DIALOG_HLSHOP_GIFT] = dRDA_NORMAL | dRDA_NOT_ESC
    m_mapRegular[DIALOG_HLSHOP_GIFT_CONFIRM] = dRDA_NORMAL | dRDA_NOT_ESC
    m_mapRegular[DIALOG_HLSHOP_WAGU_INFO] = dRDA_NORMAL | dRDA_NOT_ESC

    m_mapRegular[DIALOG_CCBD_BOARD] = dRDA_NORMAL | dRDA_EXCLUSIVE | dRDA_NOT_ESC

    # Mascot
    m_mapRegular[DIALOG_MASCOT] = dRDA_NORMAL  # a regular window like the status window, retail does not dim the screen behind it
    m_mapRegular[DIALOG_MASCOT_FUSION] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_MASCOT_SKILL_REMAKE] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_MASCOT_REMOTE_SELL] = dRDA_NORMAL

    # Dragon World Challenge
    m_mapRegular[DIALOG_DWC_CHALLENGE] = dRDA_NORMAL
    m_mapRegular[DIALOG_DWC_SCENARIO_MAIN] = dRDA_NORMAL
    m_mapRegular[DIALOG_DWC_PROLOG] = dRDA_NORMAL

    # Event reward
    m_mapRegular[DIALOG_EVENTREWARD_MAIN] = dRDA_NORMAL | dRDA_EXCLUSIVE
    m_mapRegular[DIALOG_EVENTREWARD_SUB] = dRDA_NORMAL

def RegisteEntireFocusingDialog(self) -> "VOID":
    m_mapEntireFocuing[DIALOG_TMQBOARD] = dEFDA_BACKBOARD
    m_mapEntireFocuing[DIALOG_TMQ_REWARD] = dEFDA_BACKBOARD
    m_mapEntireFocuing[DIALOG_RANKBOARD] = dEFDA_BACKBOARD
    m_mapEntireFocuing[DIALOG_TBGAMBLERESULT] = dEFDA_BACKBOARD
    m_mapEntireFocuing[DIALOG_DURATION_EXTEND_CONFIRM] = dEFDA_BACKBOARD

    m_mapEntireFocuing[DIALOG_HLSHOP] = dEFDA_BACKBOARD
    m_mapEntireFocuing[DIALOG_DWC_REWARD] = dEFDA_BACKBOARD

def PlayOpenSound(self, iDialog) -> "VOID":
    if IsRegularDialog(iDialog) or IsEFDialog(iDialog):
        Logic_PlayGUISound(GSD_SYSTEM_WINDOW_OPEN)
    else:
        match iDialog:
            case DIALOG_CHAT_LOG:
                case DIALOG_MULTIDIALOG:
                    case DIALOG_ITEMUPGRADE:
                        case DIALOG_SMITHY:
                            case DIALOG_CAPSULE_1:
                                case DIALOG_CAPSULE_2:
                                    case DIALOG_CAPSULE_3:
                                        case DIALOG_CAPSULE_4:
                                            case DIALOG_CAPSULE_5:
                                                case DIALOG_CAPSULE_NETPY:
                                                    case DIALOG_WAREHOUSE_1:
                                                        case DIALOG_WAREHOUSE_2:
                                                            case DIALOG_WAREHOUSE_3:
                                                                case DIALOG_WAREHOUSE_COMMON:
                                                                    case DIALOG_WORLDMAP:
                                                                        case DIALOG_MINIMAP:
                                                                            case DIALOG_GUILD_WAREHOUSE_1:
                                                                                case DIALOG_GUILD_WAREHOUSE_2:
                                                                                    case DIALOG_GUILD_WAREHOUSE_3:
                                                                                        Logic_PlayGUISound(GSD_SYSTEM_WINDOW_OPEN)
                                                                                        break

def PlayCloseSound(self, iDialog) -> "VOID":
    if IsRegularDialog(iDialog) or IsEFDialog(iDialog):
        Logic_PlayGUISound(GSD_SYSTEM_WINDOW_CLOSE)
    else:
        match iDialog:
            case DIALOG_CHAT_LOG:
                case DIALOG_MULTIDIALOG:
                    case DIALOG_ITEMUPGRADE:
                        case DIALOG_SMITHY:
                            case DIALOG_CAPSULE_1:
                                case DIALOG_CAPSULE_2:
                                    case DIALOG_CAPSULE_3:
                                        case DIALOG_CAPSULE_4:
                                            case DIALOG_CAPSULE_5:
                                                case DIALOG_CAPSULE_NETPY:
                                                    case DIALOG_WAREHOUSE_1:
                                                        case DIALOG_WAREHOUSE_2:
                                                            case DIALOG_WAREHOUSE_3:
                                                                case DIALOG_WAREHOUSE_COMMON:
                                                                    case DIALOG_WORLDMAP:
                                                                        case DIALOG_MINIMAP:
                                                                            case DIALOG_GUILD_WAREHOUSE_1:
                                                                                case DIALOG_GUILD_WAREHOUSE_2:
                                                                                    case DIALOG_GUILD_WAREHOUSE_3:
                                                                                        Logic_PlayGUISound(GSD_SYSTEM_WINDOW_CLOSE)
            break

def SwitchDialog(self, iDialog) -> "RwBool":
    pDialogInfo = GetDialogInfo(iDialog)
    if pDialogInfo:
        if pDialogInfo.pDialog.IsShow():
            return CloseDialog(iDialog)
        else:
            return OpenDialog(iDialog)

    return False

def OpenDialog(self, iDialog, hSerial=INVALID_SERIAL_ID */, bPlaySound=True */) -> "RwBool":
    # GM 메뉴에서 일부 다이얼로그를 사용할 수 없도록 하였을 때
    if m_bCanVisible_OnOberserver:
        if iDialog == DIALOG_HP or iDialog == DIALOG_MINIMAP or iDialog == DIALOG_PET_STATUSBAR or iDialog == DIALOG_PET_SKILL_SLOT:
            return False

    # GM Menu占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙
    if IsOpenDialog(DIALOG_GM_QUICKSLOT):
        if iDialog == DIALOG_QUICKSLOT or iDialog == DIALOG_EXP or iDialog == DIALOG_BAGSLOT:
            return False

    # ����Ʈ �����̼��� �帣�� ����
    if iDialog != DIALOG_BUDOKAI_TOURNAMENT and iDialog != DIALOG_BUDOKAI_TOURNAMENT_MATCHINFO and iDialog != DIALOG_FLASH_NOTIFY and IsMode( DIALOGMODE_NARRATION ):
        iter: "LIST_REQUESTED_OPENDIALOG_IN_NARRATION_ITER" = None
        for iter in range(m_listRequestedOpenDialogInNarration.begin(), m_listRequestedOpenDialogInNarration.end()):
            pData = &(*iter)

            if pData.eRequestedDialogType == iDialog:
                DBO_WARNING_MESSAGE("if (pData->eRequestedDialogType == iDialog): " << iDialog)
                return False

        sData: "sRequestedOpenDialog" = None
        sData.eRequestedDialogType = iDialog
        sData.hSerial = hSerial
        sData.bSound = bPlaySound
        m_listRequestedOpenDialogInNarration.push_back( sData )
        return False

    pDialogInfo = GetDialogInfo(iDialog)
    if not pDialogInfo:
        DBO_WARNING_MESSAGE("NO DIALOG INFO: " << iDialog)
        return False

    # Return if already open
    if pDialogInfo.pDialog.IsShow():
        return False

    # If a dialog registered in m_setExclusiveDialog is opened when a request is made to open a multi-dialog
    # close the registered dialog first and open the multi-dialog
    if iDialog == DIALOG_MULTIDIALOG:
        eOpenedNPCDialog = GetOpendNPCDIalog()
        if eOpenedNPCDialog != DIALOG_UNKNOWN:
            m_bExpectingCloseNPCDialog = True

            # Some windows are closed from the server until a close response is received.
            # So, after DialogManager Update window is closed, it opens multi-dialogue
            CloseDialog(eOpenedNPCDialog)
            return False

    if IsRegularDialog(iDialog):
        if CanOpenRegularDialog() == False:
            GetAlarmManager().AlarmMessage("DST_CAN_NOT_OPEN_MORE_REGULAR_DIALOG")
            return False

    # We call each class's SwitchDialog ().
    if pDialogInfo.pCallSwitch.Call(True) < 0:
        return False

    # Placement of Regular Dialog
    ProcessOpenRegular(iDialog)

    #Create a list of dialogs affected by the ESC key
    RaiseDialogbyUser(iDialog)

    # Organize the order of drawing dialogs
    ProcessLayer(iDialog)

    # Target information opened in NPC window
    if hSerial != INVALID_SERIAL_ID:
        if IsNPCDialog(iDialog):
            m_OpenedTarget.pOpenedTarget = GetNtlSobManager().GetSobObject(hSerial)
            m_OpenedTarget.v3Pos = m_OpenedTarget.pOpenedTarget.GetPosition()

    if bPlaySound:
        PlayOpenSound(iDialog)

    return True

def CloseDialog(self, iDialog, bPlaySound=True */) -> "RwBool":
    pDialogInfo = GetDialogInfo(iDialog)

    if not pDialogInfo:
        return False

    # 占싱뱄옙 占쏙옙占쏙옙 占쌍다몌옙 占쏙옙占쏙옙
    if not pDialogInfo.pDialog.IsShow():
        return False

    if pDialogInfo.pCallSwitch.Call(False) < 0:
        return False

    # 더 이상 Entire Focusing Dialog이 없다면 Dialog 뒷편으로 배경을 없앤다
    if IsEFDialog(iDialog):
        if IsOpenEFDialog() == False:
            CloseDialog(DIALOG_BACKBOARD)

    # 닫히는 다이얼로그가 NPC 다이얼로그 일 때
    if IsNPCDialog(iDialog):
        m_OpenedTarget.pOpenedTarget = None

    ProcessCloseRegular(iDialog)

    HideDialogbyUser(iDialog)

    if bPlaySound:
        PlayCloseSound(iDialog)

    return True

def ProcessESC(self) -> "VOID":
    if m_bESCSkip:
        # Skips the ESC key for one Tick only.
        # CDboApplication::PreTranslateMessage(..)
        # {
        # ret = pGuiMgr->Win32EventProc(window, message, wParam, lParam);in
        # It processes the ESC key to activate the InputActionMap when the InputBox loses focus
        #
        # The ESC logic turns around again after the procedure below.
        #
        # At this time, if you press the ESC key while chatting in the game, the focus is removed,
        # In this case, ESC key is skipped once to close.
        # }
        m_bESCSkip = False
        return

    if GetNtlSLGlobal().IsSkillSelectMode():
        CNtlSLEventGenerator.ActionSkillSelectMode(False, INVALID_SERIAL_ID)
    elif GetMsgBoxManager().IsShowMsgBox():
        return
    else:
        # Process from the next window of the main window
        iDialog = GetTopDialog()
        if iDialog != DIALOG_UNKNOWN:
            if IsNPCDialog(iDialog):
                CDboEventGenerator.DialogEvent(DIALOGEVENT_NPC_BYEBYE, DIALOG_UNKNOWN, iDialog)
            else:
                if DIALOG_CAPSULE_1 <= iDialog and iDialog <= DIALOG_CAPSULE_NETPY:
                    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_ESC_CAPSULE_KIT_CLOSE ):
                        return

                    SwitchBag(False)
                elif DIALOG_SKILL == iDialog:
                    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_ESC_SKILL_CLOSE ):
                        return

                    CloseDialog(iDialog)
                elif DIALOG_STATUS == iDialog:
                    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_ESC_STATUS_CLOSE ):
                        return

                    CloseDialog(iDialog)
                elif DIALOG_QUESTLIST == iDialog:
                    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_ESC_QUEST_CLOSE ):
                        return

                    CloseDialog(iDialog)
                elif DIALOG_COMMUNITY == iDialog:
                    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_ESC_COMMUNITY_CLOSE ):
                        return

                    CloseDialog(iDialog)
                elif DIALOG_RANKBOARD == iDialog:
                    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_ESC_RANKBOARD_CLOSE ):
                        return

                    CloseDialog(iDialog)
                elif DIALOG_MASCOT == iDialog:
                    if not Logic_CanKeybaordInput_in_Tutorial(ETL_KEYBOARD_INPUT_TYPE_ESC_MASCOT_CLOSE):
                        return
                    CloseDialog(iDialog)
                elif DIALOG_OPTIONWND == iDialog:
                    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_ESC_OPTION_CLOSE ):
                        return

                    CloseDialog(iDialog)
                elif DIALOG_FRIEND_LIST == iDialog:
                    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_ESC_FRIEND_CLOSE ):
                        return

                    CloseDialog(iDialog)
                elif DIALOG_WORLDMAP == iDialog:
                    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_ESC_WORLDMAP_CLOSE ):
                        return

                    CloseDialog(iDialog)
                elif DIALOG_HELPWND == iDialog:
                    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_ESC_HELP_CLOSE ):
                        return

                    CloseDialog(iDialog)
                elif DIALOG_MAINMENU == iDialog:
                    if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_ESC_MAINMENU_CLOSE ):
                        return

                    CloseDialog(iDialog)
                elif DIALOG_DBC_ALTAR == iDialog:
                    # 주문 버튼을 클릭하고 응답을 기다리는 중이면 취소하지 않는다.
                    if API_GetSLPacketLockManager().IsLock(GU_DRAGONBALL_CHECK_RES):
                        return

                    CloseDialog(iDialog)
                else:
                    CloseDialog(iDialog)
        elif GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_TUTORIAL):
            # Ʃ�丮���� �����Ͻðڽ��ϱ�?
            GetAlarmManager().AlarmMessage( "DST_TUTORIAL_ASK_END" )
        elif Logic_GetAvatarTargetHandle() != INVALID_SERIAL_ID:
            # Ÿ���� ����Ѵ�
            if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_ESC_TARGETING ):
                return

            Logic_SobTarget(INVALID_SERIAL_ID, INVALID_BYTE)
        elif GetDboGlobal().GetCommunityTarget() != INVALID_SERIAL_ID:
            if not Logic_CanKeybaordInput_in_Tutorial(ETL_KEYBOARD_INPUT_TYPE_ESC_TARGETING):
                return

            CNtlSLEventGenerator.CommuTargetRelease(GetDboGlobal().GetCommunityTarget())
        elif IsOpenDialog(DIALOG_VEHICLE):
            GetAlarmManager().AlarmMessage( "DST_VEHICLE_ASK_GET_OFF" )
        elif GetNtlWorldConcept().IsActivePlayConcept(WORLD_PLAY_CCBD):
            pCCBD = GetNtlSLGlobal().GetSobAvatar().GetCCBD()

            GetAlarmManager().FormattedAlarmMessage("DST_CCBD_LEAVE_CCBD", False, None, pCCBD.GetStage())
        else:
            if IsOpenDialog( DIALOG_ESCMENU ):
                CloseDialog( DIALOG_ESCMENU )
            else:
                OpenDialog( DIALOG_ESCMENU )


def ProcessOpenRegular(self, eDialog) -> "VOID":
    if IsRegularDialog(eDialog) == False:
        return


    if m_bDialogMovable:
        m_listOpenedRegularDilaog.push_back(eDialog)
        return


    iPosX = dREGULARDIALOG_FIRST_X
    pGui = None
    bExistPosition = True
    it_OpenedRegular = m_listOpenedRegularDilaog.begin()

    if HowManyOpenMaxRegular() <= m_listOpenedRegularDilaog.size():
        # Regular Dialog가 열릴 수 있는 장소가 남아있지 않다
        bExistPosition = False
        while True:  # was: for(; it_OpenedRegular != m_listOpenedRegularDilaog.end() ; ++it_OpenedRegular)  TODO(snake): figure out what this loop does
            dialogType = *it_OpenedRegular

            # 占쏙옙타占쏙옙 占쌈쇽옙占쏙옙 占싣댐옙 Regular dialog 占싹놂옙占쏙옙 占쌥는댐옙
            if IsHaveAttribute(dialogType, dRDA_EXCLUSIVE) == False:
                if CloseDialog(dialogType):
                    bExistPosition = True

                break

    if bExistPosition == False:
        # avooo's : 여기에 들어오는 것은 기획 혹은 프로그램에서 레귤러 다이얼로그에 대한 정의나
        # �߸��� ���� ������ ���� ��Ÿ���� ���ַ� ���̾�αװ� ���ÿ� ���� ���ο� ���ַ�
        # ���̾�αװ� ���� ������ Ȯ������ ������ ����̴�
        DBO_FAIL("Can not open more regaulr dialog")
        return

    if m_listOpenedRegularDilaog.size() > 0:
        it_OpenedRegular = m_listOpenedRegularDilaog.end()
        it_OpenedRegular -= 1

        pGui = GetDialog(*it_OpenedRegular)
        iPosX = pGui.GetLinkedArea().right + dREGULARDIALOG_GAP


    # ���ο� ���̾�α׸� ������ �ڸ��� ��ġ�Ѵ�
    pGui = GetDialog(eDialog)

    if IsHaveAttribute(eDialog, dRDA_HALFSIZE):
        pGui.SetPosition(iPosX, GetPosY_of_HalfRegular())
    else:
        pGui.SetPosition(iPosX, m_iRegularStrartY)

    m_listOpenedRegularDilaog.push_back(eDialog)

def ProcessLayer(self, eDialog) -> "VOID":
    # ���̾�α׸� �׸��� ������ �����Ѵ�
    pGui = GetDialog(eDialog)

    # EFDialog
    if IsEFDialog(eDialog):
        OpenDialog(DIALOG_BACKBOARD)

    if pGui.IsShow():
        pGui.RaiseLinked()

def ProcessCloseRegular(self, eDialog) -> "VOID":
    if IsRegularDialog(eDialog) == False:
        return


    bCloseRegular = False
    iPosX = dREGULARDIALOG_FIRST_X
    it_OpenedRegularDialog = m_listOpenedRegularDilaog.begin()
    while it_OpenedRegularDialog != m_listOpenedRegularDilaog.end():
        dialogType = *it_OpenedRegularDialog

        if eDialog == dialogType:
            it_OpenedRegularDialog = m_listOpenedRegularDilaog.erase(it_OpenedRegularDialog)

            if m_bDialogMovable:
                return

            bCloseRegular = True
            continue


        pGui = GetDialog(dialogType)
        if not pGui:
            DBO_FAIL("not register dialog of index : " << dialogType)
            it_OpenedRegularDialog += 1
            continue

        if bCloseRegular:
            if IsHaveAttribute(dialogType, dRDA_HALFSIZE):
                pGui.SetPosition(iPosX, GetPosY_of_HalfRegular())
            else:
                pGui.SetPosition(iPosX, m_iRegularStrartY)

        iPosX = pGui.GetLinkedArea().right + dREGULARDIALOG_GAP
        it_OpenedRegularDialog += 1

def ProcessMovableDialogs(self, bMovable) -> "VOID":
    m_bDialogMovable = bMovable

    pGui = GetDialog(DIALOG_CHANNGEL_CHANGE)
    if pGui:
        pGui.SetMovable(m_bDialogMovable)

    it = m_mapDialog.begin()
    while True:  # was: for(; it != m_mapDialog.end() ; ++it)  TODO(snake): figure out what this loop does
        rDialogInfo = it.second
        rDialogInfo.pDialog.SetMovable(m_bDialogMovable)

#
# \brief 액션에 따른 다이얼로그 처리
#
# InputAction占쏙옙占쏙옙 占쏙옙占쏙옙 占쌓쇽옙占쏙옙占쏙옙 DialogManager占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙 占쌍댐옙 처占쏙옙占쏙옙 占싼댐옙.
# 占쏙옙占쏙옙 HandleHotKey 占쏙옙 占쏙옙크占실어서 처占쏙옙占싹댐옙 키 占쏙옙占쏙옙 占쌍댐옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙 占쌉쇽옙占쏙옙 占쏙옙크占싹곤옙 占쌓쇽옙占쏙옙 占쌨곤옙 占쏙옙
#
# \param iAction (unsigned int)占쌓쇽옙. - 占쏙옙占쏙옙 InputAction.h
# \return int
from NtlWorldConceptTutorial import *  # noqa: F403 (it is fine)
def HandleDialogAction(self, iAction) -> "int":
    NTL_FUNCTION("CDialogManager::HandleDialogAction")

    # Block key in narration mode
    if IsMode( DIALOGMODE_NARRATION ):
        # But Esc does it. peessi
        if iAction == ACTION_GLOBAL_CANCLE:
            CNtlSLEventGenerator.ESCinNarrationMode()

        NTL_RETURN( 1 )

    # �׼ǿ� ���� ���̾�α� ó�� ����
    # 캐占쏙옙占쏙옙占쏙옙占쏙옙
    # 占쏙옙킬占쏙옙占쏙옙
    # 占쏙옙占쏙옙트 占쏙옙占쏙옙
    # 占싱니몌옙
    # �����
    # 占쏙옙占쏙옙캡占쏙옙킷
    # 占쏙옙카占쏙옙占쏙옙
    # 占쏙옙티占쏙옙占쏙옙
    # �������
    # 친占쏙옙占쏙옙占쏙옙
    # 占심쇽옙
    # 占쏙옙占쏙옙
    # 占쏙옙占싸메댐옙
    # �̴ϸ����
    # 占싱니몌옙확占쏙옙
    # 채占쏙옙占쏙옙占쏙옙PAGE
    # 채占시댐옙占쏙옙PAGE
    # ���

    match iAction:
        case ACTION_WINDOW_PROFILE:  # 캐占쏙옙占쏙옙 占쏙옙占쏙옙 창
            bOpen = IsOpenDialog(DIALOG_STATUS)

            if bOpen:
                if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_STATUS_CLOSE ):
                    NTL_RETURN(1)
            else:
                if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_STATUS_OPEN ):
                    NTL_RETURN(1)

            if IsOpenDialog(DIALOG_WORLDMAP):
                NTL_RETURN(1)

            SwitchDialog( DIALOG_STATUS )
            break
        case ACTION_WINDOW_SKILL:  # 占쏙옙킬 占쏙옙占쏙옙 창
            bOpen = IsOpenDialog(DIALOG_SKILL)

            if bOpen:
                if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_SKILL_CLOSE ):
                    NTL_RETURN(1)
            else:
                if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_SKILL_OPEN ):
                    NTL_RETURN(1)

            if IsOpenDialog(DIALOG_WORLDMAP):
                NTL_RETURN(1)

            SwitchDialog(DIALOG_SKILL)

            break
        case ACTION_WINDOW_QUEST:  # 占쏙옙占쏙옙트 占쏙옙占쏙옙 창
            if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_QUEST ):
                NTL_RETURN(1)

            if IsOpenDialog(DIALOG_WORLDMAP):
                NTL_RETURN(1)

            SwitchDialog(DIALOG_QUESTLIST)
            break
        case ACTION_WINDOW_MINIMAP:  # 占싱니몌옙
            if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_MINIMAP ):
                NTL_RETURN(1)

            if IsOpenDialog(DIALOG_WORLDMAP):
                NTL_RETURN(1)

            if IsMode( DIALOGMODE_NARRATION ):
                NTL_RETURN(1)

            pMiniMap = CMinimapGui(GetDialog(DIALOG_MINIMAP))
            NTL_ASSERT(pMiniMap, "CDialogManager::HandleDialogAction, Not exist minimap gui class")
            pMiniMap.NextMapStyle()

            break
        case ACTION_WINDOW_WORLDMAP:  # 월드맵
            if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_WORLDMAP ):
                NTL_RETURN(1)

            SwitchDialog(DIALOG_WORLDMAP)
            break
        case ACTION_WINDOW_MAINCAP:  # 캡占쏙옙(占쏙옙占쏙옙)
            bBagOpen = IsBagOpen()

            if bBagOpen:
                if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_CAPSULE_KIT_CLOSE ):
                    NTL_RETURN(1)
            else:
                if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_CAPSULE_KIT_OPEN ):
                    NTL_RETURN(1)

            if IsOpenDialog(DIALOG_WORLDMAP):
                NTL_RETURN(1)

            # 占쏙옙占쏙옙占쏙옙 占싼곤옙占쏙옙 占쏙옙占쏙옙 占쌍다몌옙 占쏙옙占쏙옙 占쌥는댐옙.
            bBagOpen = not bBagOpen

            SwitchBag(bBagOpen)

            break
        case ACTION_WINDOW_GUILD:  # 길드 커뮤니티
            if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_GUILD ):
                NTL_RETURN(1)

            if IsOpenDialog(DIALOG_WORLDMAP):
                NTL_RETURN(1)

            pGui = GetDialog(DIALOG_COMMUNITY)

            if IsOpenDialog(DIALOG_COMMUNITY):
                if pGui.GetPageType() == CCommunityGui.PAGETYPE_GUILD:
                    CloseDialog(DIALOG_COMMUNITY)
                else:
                    pGui.SetPageType(CCommunityGui.PAGETYPE_GUILD)
            else:
                if pGui.GetPageType() != CCommunityGui.PAGETYPE_GUILD:
                    pGui.SetPageType(CCommunityGui.PAGETYPE_GUILD)

                OpenDialog(DIALOG_COMMUNITY)


            break
        case ACTION_WINDOW_FRIEND:
            if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_FRIEND ):
                NTL_RETURN(1)

            if IsOpenDialog(DIALOG_WORLDMAP):
                NTL_RETURN(1)

            SwitchDialog(DIALOG_FRIEND_LIST)
        break
        case ACTION_WINDOW_OPTION:  # 占심쇽옙 占쏙옙占쏙옙占쏙옙
            if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_OPTION ):
                NTL_RETURN(1)

            if IsOpenDialog(DIALOG_WORLDMAP):
                NTL_RETURN(1)

            SwitchDialog( DIALOG_OPTIONWND )
            break
        case ACTION_WINDOW_RANKBOARD:  # 占쏙옙크占쏙옙占쏙옙
            if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_RANKBOARD ):
                NTL_RETURN(1)

            if IsOpenDialog(DIALOG_WORLDMAP):
                NTL_RETURN(1)

            SwitchDialog( DIALOG_RANKBOARD )
            break
        case ACTION_WINDOW_MASCOT:
            if not Logic_CanKeybaordInput_in_Tutorial(ETL_KEYBOARD_INPUT_TYPE_MASCOT):
                NTL_RETURN(1)
            SwitchDialog(DIALOG_MASCOT)
            break
        case ACTION_WINDOW_DWC:
            if IsOpenDialog(DIALOG_WORLDMAP):
                NTL_RETURN(1)

            # the challenge asks the server for the card progress when it opens
            SwitchDialog(DIALOG_DWC_CHALLENGE)
            break
        case ACTION_WINDOW_HELP:  # 占쏙옙占쏙옙
            if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_HELP ):
                NTL_RETURN(1)

            SwitchDialog(DIALOG_HELPWND)
            # 占쏙옙획占쏙옙 Help Data Test占쏙옙 占쏙옙占쌔쇽옙 占쏙옙트占쏙옙 占쏙옙占쏙옙占쏙옙트 占싼댐옙. 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙 占쏙옙.
            break
        case ACTION_WINDOW_MAIN:  # 占쏙옙占쏙옙 占쌨댐옙
            if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_MAINMENU ):
                NTL_RETURN(1)

            if IsOpenDialog(DIALOG_WORLDMAP):
                NTL_RETURN(1)

            Logic_PlayGUISound(GSD_SYSTEM_BUTTON_CLICK)

            if not IsOpenDialog( DIALOG_MAINMENU ):
                GetDialog( DIALOG_MAINMENU ).RaiseTop()

            SwitchDialog( DIALOG_MAINMENU )
            break
        case ACTION_MINIMAP_ZOOMOUT:  # 미니맵 축소
            CDboEventGenerator.MapEvent(MMT_MINIMAP_ZOON_OUT)
            break
        case ACTION_MINIMAP_ZOOMIN:  # 占싱니몌옙 확占쏙옙
            CDboEventGenerator.MapEvent(MMT_MINIMAP_ZOON_IN)
            break
        case ACTION_GLOBAL_CANCLE:  # ESC 키 처占쏙옙
            ProcessESC()
            break
        case ACTION_QUICK_2NDCAP:
            bBagOpen = IsBagOpen()

            if bBagOpen:
                if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_CAPSULE_KIT_CLOSE ):
                    NTL_RETURN(1)
            else:
                if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_CAPSULE_KIT_OPEN ):
                    NTL_RETURN(1)

            if IsOpenDialog(DIALOG_WORLDMAP):
                NTL_RETURN(1)

            # 占쏙옙占쏙옙占쏙옙 占싼곤옙占쏙옙 占쏙옙占쏙옙 占쌍다몌옙 占쏙옙占쏙옙 占쌥는댐옙.
            bBagOpen = not bBagOpen

            SwitchBagByIndex(1)

            break
        case ACTION_QUICK_3RDCAP:
            bBagOpen = IsBagOpen()

            if bBagOpen:
                if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_CAPSULE_KIT_CLOSE ):
                    NTL_RETURN(1)
            else:
                if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_CAPSULE_KIT_OPEN ):
                    NTL_RETURN(1)

            if IsOpenDialog(DIALOG_WORLDMAP):
                NTL_RETURN(1)

            # 占쏙옙占쏙옙占쏙옙 占싼곤옙占쏙옙 占쏙옙占쏙옙 占쌍다몌옙 占쏙옙占쏙옙 占쌥는댐옙.
            bBagOpen = not bBagOpen

            SwitchBagByIndex(2)

            break
        case ACTION_QUICK_4THCAP:
            bBagOpen = IsBagOpen()

            if bBagOpen:
                if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_CAPSULE_KIT_CLOSE ):
                    NTL_RETURN(1)
            else:
                if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_CAPSULE_KIT_OPEN ):
                    NTL_RETURN(1)

            if IsOpenDialog(DIALOG_WORLDMAP):
                NTL_RETURN(1)

            # 占쏙옙占쏙옙占쏙옙 占싼곤옙占쏙옙 占쏙옙占쏙옙 占쌍다몌옙 占쏙옙占쏙옙 占쌥는댐옙.
            bBagOpen = not bBagOpen

            SwitchBagByIndex(3)

            break
        case ACTION_QUICK_5THCAP:
            bBagOpen = IsBagOpen()

            if bBagOpen:
                if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_CAPSULE_KIT_CLOSE ):
                    NTL_RETURN(1)
            else:
                if not Logic_CanKeybaordInput_in_Tutorial( ETL_KEYBOARD_INPUT_TYPE_CAPSULE_KIT_OPEN ):
                    NTL_RETURN(1)

            if IsOpenDialog(DIALOG_WORLDMAP):
                NTL_RETURN(1)

            # 占쏙옙占쏙옙占쏙옙 占싼곤옙占쏙옙 占쏙옙占쏙옙 占쌍다몌옙 占쏙옙占쏙옙 占쌥는댐옙.
            bBagOpen = not bBagOpen

            SwitchBagByIndex(4)

            break
        case _:
            NTL_RETURN(1)


    NTL_RETURN(1)
