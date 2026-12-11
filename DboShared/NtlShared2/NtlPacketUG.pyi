# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlPacketUG.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlPacketUG.h` (1999 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPacketCommon import *  # noqa: F403 (it is fine)
from NtlVector import *  # noqa: F403 (it is fine)
from NtlSkill import *  # noqa: F403 (it is fine)
from NtlItem import *  # noqa: F403 (it is fine)
from NtlParty import *  # noqa: F403 (it is fine)
from NtlQuest import *  # noqa: F403 (it is fine)
from NtlMail import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)
from NtlGuild import *  # noqa: F403 (it is fine)
from NtlPartyDungeon import *  # noqa: F403 (it is fine)
from NtlDojo import *  # noqa: F403 (it is fine)
from NtlQuest import *  # noqa: F403 (it is fine)
from NtlMascot import *  # noqa: F403 (it is fine)
from NewUnknownStructs import *  # noqa: F403 (it is fine)


class eOPCODE_UG(IntEnum):
    UG_OPCODE_BEGIN = 4000

    UG_TUTORIAL_HINT_UPDATE_REQ = auto()
    UG_TUTORIAL_WAIT_CANCEL_REQ = auto()
    UG_TUTORIAL_PLAY_QUIT_REQ = auto()
    UG_CHAR_DASH_KEYBOARD = auto()
    UG_CHAR_DASH_MOUSE = auto()
    UG_CHAR_JUMP = auto()
    UG_CHAR_JUMP_END = auto()
    UG_CHAR_FALLING = auto()
    UG_CHAR_TOGG_SITDOWN = auto()
    UG_CHAR_TOGG_FIGHTING = auto()
    UG_CHAR_ATTACK_BEGIN = auto()
    UG_CHAR_ATTACK_END = auto()
    UG_CHAR_CHARGE = auto()
    UG_CHAR_BLOCK_MODE = auto()
    UG_CHAR_TELEPORT_REQ = auto()
    UG_CHAR_BIND_REQ = auto()
    UG_CHAR_REVIVAL_REQ = auto()
    UG_CHAR_SERVER_CHANGE_REQ = auto()
    UG_CHAR_CHANNEL_CHANGE_REQ = auto()
    UG_CHAR_TARGET_SELECT = auto()
    UG_CHAR_TARGET_INFO = auto()
    UG_CHAR_TARGET_FACING = auto()
    UG_CHAR_READY_FOR_COMMUNITY_SERVER_NFY = auto()
    UG_CHAR_READY_TO_SPAWN = auto()
    UG_CHAR_READY = auto()
    UG_CHAR_MOVE = auto()
    UG_CHAR_DEST_MOVE = auto()
    UG_CHAR_CHANGE_HEADING = auto()
    UG_CHAR_MOVE_COLLISION = auto()
    UG_CHAR_MOVE_COLLISION_END = auto()
    UG_CHAR_STANDING_SLIP = auto()
    UG_CHAR_STANDING_SLIP_END = auto()
    UG_CHAR_LOCATION_SYNC = auto()
    UG_CHAR_AIR_MOVE_SYNC = auto()
    UG_CHAR_CHANGE_DIRECTION_ON_FLOATING = auto()
    UG_CHAR_FOLLOW_MOVE = auto()
    UG_CHAR_FOLLOW_MOVE_SYNC = auto()
    UG_GAME_ENTER_REQ = auto()
    UG_GAME_LEAVE_REQ = auto()
    UG_AUTH_KEY_FOR_COMMUNITY_SERVER_REQ = auto()
    UG_ENTER_WORLD = auto()
    UG_LOADING_COMPLETE_NFY = auto()
    UG_SERVER_COMMAND = auto()
    UG_SKILL_TARGET_LIST = auto()
    UG_SKILL_LEARN_REQ = auto()
    UG_SKILL_LEARN_BY_ITEM_REQ = auto()
    UG_SKILL_UPGRADE_REQ = auto()
    UG_SKILL_RP_BONUS_SETTING_REQ = auto()
    UG_HTB_START_REQ = auto()
    UG_HTB_LEARN_REQ = auto()
    UG_HTB_FORWARD_REQ = auto()
    UG_HTB_RP_BALL_USE_REQ = auto()
    UG_BUFF_DROP_REQ = auto()
    UG_ITEM_MOVE_REQ = auto()
    UG_ITEM_MOVE_STACK_REQ = auto()
    UG_ITEM_DELETE_REQ = auto()
    UG_ITEM_EQUIP_REPAIR_REQ = auto()
    UG_ITEM_PICK_REQ = auto()
    UG_ITEM_REPAIR_REQ = auto()
    UG_ITEM_USE_REQ = auto()
    UG_ITEM_UPGRADE_REQ = auto()
    UG_ITEM_IDENTIFY_REQ = auto()
    UG_ZENNY_PICK_REQ = auto()
    UG_SHOP_START_REQ = auto()
    UG_SHOP_BUY_REQ = auto()
    UG_SHOP_SELL_REQ = auto()
    UG_SHOP_END_REQ = auto()
    UG_PARTY_CREATE_REQ = auto()
    UG_PARTY_DISBAND_REQ = auto()
    UG_PARTY_INVITE_REQ = auto()
    UG_PARTY_INVITE_CHARID_REQ = auto()
    UG_PARTY_INVITE_CHAR_NAME_REQ = auto()
    UG_PARTY_RESPONSE_INVITATION = auto()
    UG_PARTY_LEAVE_REQ = auto()
    UG_PARTY_KICK_OUT_REQ = auto()
    UG_PARTY_CHANGE_LEADER_REQ = auto()
    UG_PARTY_CHANGE_ZENNY_LOOTING_METHOD_REQ = auto()
    UG_PARTY_CHANGE_ITEM_LOOTING_METHOD_REQ = auto()
    UG_BANK_START_REQ = auto()
    UG_BANK_MOVE_REQ = auto()
    UG_BANK_MOVE_STACK_REQ = auto()
    UG_BANK_END_REQ = auto()
    UG_BANK_ZENNY_REQ = auto()
    UG_BANK_BUY_REQ = auto()
    UG_BANK_ITEM_DELETE_REQ = auto()
    UG_SCOUTER_INDICATOR_REQ = auto()
    UG_SCOUTER_EQUIP_CHECK_REQ = auto()
    UG_SOCIAL_ACTION = auto()
    UG_TS_CONFIRM_STEP_REQ = auto()
    UG_TS_CONFIRM_STEP_FOR_USE_ITEM_REQ = auto()
    UG_TS_UPDATE_STATE = auto()
    UG_TS_EXCUTE_TRIGGER_OBJECT = auto()
    UG_QUEST_ITEM_MOVE_REQ = auto()
    UG_QUEST_ITEM_DELETE_REQ = auto()
    UG_QUEST_GIVEUP_REQ = auto()
    UG_QUEST_SHARE = auto()
    UG_QUEST_OBJECT_VISIT_REQ = auto()
    UG_FREEBATTLE_CHALLENGE_REQ = auto()
    UG_FREEBATTLE_ACCEPT_RES = auto()
    UG_QUICK_SLOT_UPDATE_REQ = auto()
    UG_QUICK_SLOT_DEL_REQ = auto()
    UG_PET_DISMISS_PET_REQ = auto()
    UG_TRADE_START_REQ = auto()
    UG_TRADE_OK_RES = auto()
    UG_TRADE_ADD_REQ = auto()
    UG_TRADE_DEL_REQ = auto()
    UG_TRADE_MODIFY_REQ = auto()
    UG_TRADE_ZENNY_UPDATE_REQ = auto()
    UG_TRADE_END_REQ = auto()
    UG_TRADE_CANCEL_REQ = auto()
    UG_TRADE_DENY_REQ = auto()
    UG_GUILD_CREATE_REQ = auto()
    UG_GUILD_INVITE_REQ = auto()
    UG_DRAGONBALL_CHECK_REQ = auto()
    UG_DRAGONBALL_REWARD_REQ = auto()
    UG_TIMEQUEST_ENTER_REQ = auto()
    UG_RANKBATTLE_INFO_REQ = auto()
    UG_RANKBATTLE_JOIN_REQ = auto()
    UG_RANKBATTLE_LEAVE_REQ = auto()
    UG_PORTAL_ADD_REQ = auto()
    UG_PORTAL_REQ = auto()
    UG_PRIVATESHOP_CREATE_REQ = auto()
    UG_PRIVATESHOP_EXIT_REQ = auto()
    UG_PRIVATESHOP_OPEN_REQ = auto()
    UG_PRIVATESHOP_CLOSE_REQ = auto()
    UG_PRIVATESHOP_ITEM_UPDATE_REQ = auto()
    UG_PRIVATESHOP_ITEM_INSERT_REQ = auto()
    UG_PRIVATESHOP_ITEM_DELETE_REQ = auto()
    UG_PRIVATESHOP_ITEM_BUYING_REQ = auto()
    UG_PRIVATESHOP_ENTER_REQ = auto()
    UG_PRIVATESHOP_LEAVE_REQ = auto()
    UG_PRIVATESHOP_ITEM_SELECT_REQ = auto()
    UG_MAIL_START_REQ = auto()
    UG_MAIL_SEND_REQ = auto()
    UG_MAIL_READ_REQ = auto()
    UG_MAIL_DEL_REQ = auto()
    UG_MAIL_RETURN_REQ = auto()
    UG_MAIL_RELOAD_REQ = auto()
    UG_MAIL_LOAD_REQ = auto()
    UG_MAIL_ITEM_RECEIVE_REQ = auto()
    UG_MAIL_LOCK_REQ = auto()
    UG_MAIL_MULTI_DEL_REQ = auto()
    UG_WAR_FOG_UPDATE_REQ = auto()
    UG_GUILD_FUNCTION_ADD_REQ = auto()
    UG_GUILD_GIVE_ZENNY = auto()
    UG_GUILD_BANK_START_REQ = auto()
    UG_GUILD_BANK_MOVE_REQ = auto()
    UG_GUILD_BANK_MOVE_STACK_REQ = auto()
    UG_GUILD_BANK_END_REQ = auto()
    UG_GUILD_BANK_ZENNY_REQ = auto()
    UG_GUILD_CREATE_MARK_REQ = auto()
    UG_GUILD_CHANGE_MARK_REQ = auto()
    UG_CROSSFIRE_REQ = auto()
    UG_BANK_LOAD_REQ = auto()
    UG_GUILD_CHANGE_NAME_REQ = auto()
    UG_PARTY_SHARETARGET_REQ = auto()
    UG_RIDE_ON_BUS_REQ = auto()
    UG_RIDE_OFF_BUS_REQ = auto()
    UG_TRANSFORM_CANCEL_REQ = auto()
    UG_SHOP_ITEM_IDENTIFY_REQ = auto()
    UG_DICE_ROLL_REQ = auto()
    UG_BUDOKAI_JOIN_INFO_REQ = auto()
    UG_BUDOKAI_JOIN_STATE_REQ = auto()
    UG_BUDOKAI_MUDOSA_INFO_REQ = auto()
    UG_BUDOKAI_MUDOSA_TELEPORT_REQ = auto()
    UG_BUDOKAI_PARTY_MAKER_REQ = auto()
    UG_BUDOKAI_SOCIAL_ACTION = auto()
    UG_BUDOKAI_PRIZEWINNER_NAME_REQ = auto()
    UG_BUDOKAI_GM_BUDOKAI_SERVER_ENTER_REQ = auto()
    UG_BUDOKAI_GM_BUDOKAI_SERVER_LEAVE_REQ = auto()
    UG_BUDOKAI_GM_MATCH_PROGRESS_INFO_REQ = auto()
    UG_BUDOKAI_GM_MATCH_ARENA_ENTER_REQ = auto()
    UG_BUDOKAI_GM_MATCH_ARENA_LEAVE_REQ = auto()
    UG_BUDOKAI_JOIN_TEAM_INFO_REQ = auto()
    UG_BUDOKAI_JOIN_TEAM_REQ = auto()
    UG_BUDOKAI_LEAVE_TEAM_REQ = auto()
    UG_BUDOKAI_LEAVE_TEAM_MEMBER_REQ = auto()
    UG_BUDOKAI_JOIN_INDIVIDUAL_REQ = auto()
    UG_BUDOKAI_LEAVE_INDIVIDUAL_REQ = auto()
    UG_SHOP_EVENTITEM_START_REQ = auto()
    UG_SHOP_EVENTITEM_BUY_REQ = auto()
    UG_SHOP_EVENTITEM_END_REQ = auto()
    UG_SHOP_GAMBLE_BUY_REQ = auto()
    UG_PARTY_DIFF_CHANGE_REQ = auto()
    UG_PARTY_DUNGEON_INIT_REQ = auto()
    UG_VEHICLE_DIRECT_PLAY_CANCEL_NFY = auto()
    UG_VEHICLE_ENGINE_START_REQ = auto()
    UG_VEHICLE_ENGINE_STOP_REQ = auto()
    UG_VEHICLE_END_REQ = auto()
    UG_VEHICLE_STUNT_NFY = auto()
    UG_VEHICLE_FUEL_REMOVE_NFY = auto()
    UG_SKILL_INIT_REQ = auto()
    UG_SKILL_RESET_PLUS_REQ = auto()
    UG_TELEPORT_CONFIRM_REQ = auto()
    UG_HOIPOIMIX_ITEM_CREATE_REQ = auto()
    UG_ITEM_DISASSEMBLE_REQ = auto()
    UG_CASHITEM_START_REQ = auto()
    UG_CASHITEM_END_REQ = auto()
    UG_CASHITEM_MOVE_REQ = auto()
    UG_CASHITEM_USE_REQ = auto()
    UG_CASHITEM_HLSHOP_START_REQ = auto()
    UG_CASHITEM_HLSHOP_END_REQ = auto()
    UG_CASHITEM_HLSHOP_REFRESH_REQ = auto()
    UG_CASHITEM_BUY_REQ = auto()
    UG_CASHITEM_SEND_GIFT_REQ = auto()
    UG_DOJO_CREATE_REQ = auto()
    UG_DOJO_DELETE_REQ = auto()
    UG_DOJO_FUNCTION_ADD_REQ = auto()
    UG_DOGI_CREATE_REQ = auto()
    UG_DOGI_CHANGE_REQ = auto()
    UG_GUILD_DOGI_CREATE_REQ = auto()
    UG_GUILD_DOGI_CHANGE_REQ = auto()
    UG_DOJO_SCRAMBLE_REQ = auto()
    UG_DOJO_SCRAMBLE_RESPONSE_REQ = auto()
    UG_SHOP_NETPYITEM_START_REQ = auto()
    UG_SHOP_NETPYITEM_BUY_REQ = auto()
    UG_SHOP_NETPYITEM_END_REQ = auto()
    UG_ADD_NETPY_POINTS_TIME_REQ = auto()
    UG_WORLD_MAP_STATUS = auto()
    UG_DOJO_NPC_INFO_REQ = auto()
    UG_SKILL_CASTING_CANCELED_NFY = auto()
    UG_PET_ATTACK_TARGET_NFY = auto()
    UG_DURATION_ITEM_BUY_REQ = auto()
    UG_DURATION_RENEW_REQ = auto()
    UG_BUDOKAI_PRIZEWINNER_TEAM_NAME_REQ = auto()
    UG_GMT_UPDATE_REQ = auto()
    UG_CHAR_LOC_AFTER_KNOCKDOWN_NFY = auto()
    UG_CHAR_LOC_AFTER_SLIDING_NFY = auto()
    UG_CHAR_LOC_AFTER_PUSH_NFY = auto()
    UG_SCS_CHECK_START_RES = auto()
    UG_SCS_CHECK_RES = auto()
    UG_SCS_REPLY_REQ = auto()
    UG_SCS_REMAKE_REQ = auto()
    UG_QUICK_TELEPORT_LOAD_REQ = auto()
    UG_QUICK_TELEPORT_UPDATE_REQ = auto()
    UG_QUICK_TELEPORT_DEL_REQ = auto()
    UG_QUICK_TELEPORT_USE_REQ = auto()
    UG_CHAR_CRESCENT_POPO_REVIVAL_REQ = auto()
    UG_CHARACTER_RENAME_REQ = auto()
    UG_CHAR_EXIT_REQ = auto()
    UG_GAME_EXIT_REQ = auto()
    UG_CHAR_AWAY_REQ = auto()
    UG_CHAR_KEY_UPDATE_REQ = auto()
    UG_CHAR_DIRECT_PLAY_CANCEL = auto()
    UG_CHAR_DIRECT_PLAY_ACK = auto()
    UG_CHAR_KNOCKDOWN_RELEASE_NFY = auto()
    UG_CHAR_SKILL_REQ = auto()
    UG_DRAGONBALL_SCRAMBLE_JOIN_REQ = auto()
    UG_DRAGONBALL_SCRAMBLE_BALL_LOC_REQ = auto()
    UG_CHAR_SKILL_INIT_REQ = auto()
    UG_GUILD_DOGI_DYE_REQ = auto()
    UG_TENKAICHIDAISIJYOU_SELL_REQ = auto()
    UG_TENKAICHIDAISIJYOU_SELL_CANCEL_REQ = auto()
    UG_TENKAICHIDAISIJYOU_BUY_REQ = auto()
    UG_TENKAICHIDAISIJYOU_LIST_REQ = auto()
    UG_MASCOT_RING_ACTION_REQ = auto()
    UG_MASCOT_RING_REMOVE_ALL_REQ = auto()
    UG_MASCOT_SUMMON_REQ_EX = auto()
    UG_MASCOT_UNSUMMON_REQ_EX = auto()
    UG_MASCOT_DELETE_REQ_EX = auto()
    UG_MASCOT_RING_MATERIAL_DISASSEMBLE_REQ = auto()
    UG_MASCOT_RING_ACTION_END_REQ = auto()
    UG_REMOTE_SHOP_BUY_REQ = auto()
    UG_REMOTE_SHOP_SELL_REQ = auto()
    UG_REMOTE_ITEM_EQUIP_REPAIR_REQ = auto()
    UG_REMOTE_ITEM_REPAIR_REQ = auto()
    UG_REMOTE_SHOP_ITEM_IDENTIFY_REQ = auto()
    UG_WORLD_LAVA_ENTERED_NFY = auto()
    UG_WORLD_LAVA_LEFT_NFY = auto()
    UG_SKILL_ONE_RESET_REQ = auto()
    UG_ULTIMATE_DUNGEON_ENTER_REQ = auto()
    UG_PARTY_MATCHING_REGISTER_REQ = auto()
    UG_PARTY_MATCHING_JOIN_REQ = auto()
    UG_PARTY_MATCHING_ROLEPLAY_REQ = auto()
    UG_PARTY_MATCHING_UNREGISTER_REQ = auto()
    UG_PARTY_MATCHING_LIST_REQ = auto()
    UG_PARTY_MATCHING_INFO_REQ = auto()
    UG_PARTY_MATCHING_ENTER_DUNGEON_REQ = auto()
    UG_PARTY_MATCHING_ENTER_DUNGEON_AGREE_NFY = auto()
    UG_DWC_WORLDCOUNT_INFO_REQ = auto()
    UG_DWC_ENTER_REQ = auto()
    UG_DWC_ENTER_CONFIRM_REQ = auto()
    UG_DWC_SCENARIO_INFO_REQ = auto()
    UG_DWC_GET_REWARD_REQ = auto()
    UG_CHARTITLE_SELECT_REQ = auto()
    UG_TMQ_LIMIT_COUNT_PLUS_REQ = auto()
    UG_PARTY_SELECT_STATE_REQ = auto()
    UG_BATTLE_DUNGEON_ENTER_REQ = auto()
    UG_BATTLE_DUNGEON_LEAVE_REQ = auto()
    UG_EVENT_REWARD_LOAD_REQ = auto()
    UG_EVENT_REWARD_SELECT_REQ = auto()
    UG_ITEM_UPGRADE_BY_COUPON_REQ = auto()
    UG_VEHICLE_FUEL_INSERT_REQ = auto()
    UG_ITEM_EXCHANGE_REQ = auto()
    UG_ITEM_UPGRADED_EXCHANGE_REQ = auto()
    UG_ITEM_SEAL_REQ = auto()
    UG_ITEM_SEAL_EXTRACT_REQ = auto()
    UG_PARTY_CHANGE_ITEM_LOOTING_RANK_METHOD_REQ = auto()
    UG_ITEM_DICE_REQ = auto()
    UG_GIFT_SHOP_START_REQ = auto()
    UG_GIFT_SHOP_BUY_REQ = auto()
    UG_ITEM_SOCKET_INSERT_BEAD_REQ = auto()
    UG_ITEM_SOCKET_DESTROY_BEAD_REQ = auto()
    UG_ITEM_CHAGE_BATTLE_ATTRIBUTE_REQ = auto()
    UG_INVISIBLE_COSTUME_UPDATE_REQ = auto()
    UG_INVENTORY_SORT_REQ = auto()
    UG_ITEM_CHANGE_OPTION_REQ = auto()
    UG_DYNAMIC_FIELD_SYSTEM_BOSS_POSITION_REQ = auto()
    UG_CHAR_AIR_MOVE = auto()
    UG_CHAR_AIR_JUMP = auto()
    UG_CHAR_AIR_DASH = auto()
    UG_CHAR_AIR_ACCEL = auto()
    UG_CHAR_AIR_FALLING = auto()
    UG_CHAR_AIR_END = auto()
    UG_CHAR_AIR_FOLLOW_MOVE = auto()
    UG_PET_ATTACK_TOGGLE_NFY = auto()
    UG_PET_SKILL_TOGGLE_NFY = auto()
    UG_PET_RECALL_NFY = auto()
    UG_MASCOT_FUSION_REQ = auto()
    UG_MASCOT_SKILL_ADD_REQ = auto()
    UG_MASCOT_SKILL_UPDATE_REQ = auto()
    UG_MASCOT_SKILL_UPGRADE_REQ = auto()
    UG_MASCOT_SKILL_REQ = auto()
    UG_MASCOT_AUTO_LOOTING_REQ = auto()
    UG_MASCOT_REMOTE_SHOP_SELL_REQ = auto()
    UG_MASCOT_SEAL_SET_REQ = auto()
    UG_MASCOT_SEAL_CLEAR_REQ = auto()
    UG_CLIENT_INFO_NFY = auto()

    UG_OPCODE_DUMMY = auto()
    UG_OPCODE_END = UG_OPCODE_DUMMY - 1

    # Mascot



#------------------------------------------------------------------
#
#------------------------------------------------------------------
def NtlGetPacketName_UG(wOpCode) -> "char": ...
#------------------------------------------------------------------

# #pragma pack(1)

#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    accountId: "ACCOUNTID" = None
charId: "CHARACTERID" = None
abyAuthKey = [None] * NTL_MAX_SIZE_AUTH_KEY  # was BYTE[NTL_MAX_SIZE_AUTH_KEY]
bTutorialMode: "bool" = None  # 튜토리얼 요청 값
def END_PROTOCOL():
    # Optional tail on the same opcode: a client announces the shared weather capability.
    # Servers that do not know it read only the unchanged sUG_GAME_ENTER_REQ prefix.
    @dataclass  # was a struct
    class sUG_GAME_ENTER_WEATHER_REQ:
        self.base: "sUG_GAME_ENTER_REQ" = None
        self.dwWeatherMagic: "DWORD" = None  # NtlSharedWeather::CapabilityMagic
        self.wWeatherVersion: "WORD" = None  # NtlSharedWeather::Version
#------------------------------------------------------------------
def BEGIN_PROTOCOL(arg0):
    def END_PROTOCOL():
        #------------------------------------------------------------------
        def BEGIN_PROTOCOL(arg0):
            def END_PROTOCOL():
                #------------------------------------------------------------------
                def BEGIN_PROTOCOL(arg0):
                    def END_PROTOCOL():
                        #------------------------------------------------------------------
                        def BEGIN_PROTOCOL(arg0):
                            def END_PROTOCOL():
                                #------------------------------------------------------------------
                                def BEGIN_PROTOCOL(arg0):
                                    wMessageLengthInUnicode: "WORD" = None
awchCommand = [None] * NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_CHAT_MESSAGE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
byMoveDirection: "BYTE" = None
dwTimeStamp: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
vCurLoc: "_compressedLocation" = None
vDestLoc: "_compressedLocation" = None
dwTimeStamp: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vCurrentHeading: "_compressedDirection" = None
def END_PROTOCOL():

    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
fMoveRate: "FLOAT" = None  # tw: part of the step the blocked avatar still made (0 ~ 1)
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
def END_PROTOCOL():

    #------------------------------------------------------------------
    #BEGIN_PROTOCOL(UG_CHAR_MOVE_SYNC)
    #	BYTE				byAvatarType;		// eDBO_AVATAR_TYPE
    #	sVECTOR3			vCurLoc;
    #	sVECTOR3			vCurDir;
    #END_PROTOCOL()
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # change direction while falling/jump state with keyboard
        vCurDir: "_compressedDirection" = None
byMoveDirection: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwTimeStamp: "DWORD" = None  # to be removed
byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
hTarget: "HOBJECT" = None
fDistance: "float" = None
byMovementReason: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
byMoveDirection: "BYTE" = None
dwTimeStamp: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vDestLoc: "_compressedLocation" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
byMoveDirection: "BYTE" = None
dwTimeStamp: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwTimeStamp: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bIsFalling: "bool" = None
vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
byMoveDirection: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bSitDown: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
bFightMode: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
hTarget: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTarget: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTarget: "HOBJECT" = None
bStart: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
byType: "BYTE" = None  # 형석 : 임시
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
byType: "BYTE" = None  # 형석 : 임시
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bCharge: "bool" = None  # ON/OFF
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bIsOn: "bool" = None  # On/Off
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                bindObjectTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byRevivalRequestType: "BYTE" = None  # eDBO_REVIVAL_REQUEST_TYPE
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                destServerChannelId: "SERVERCHANNELID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        bIsAway: "bool" = None  # AwayOn 1: Awayoff: 0
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byCount: "BYTE" = None  # 변경갯수
asData = [None] * NTL_SHORTCUT_MAX_COUNT  # was sSHORTCUT_UPDATE_DATA[NTL_SHORTCUT_MAX_COUNT]
def END_PROTOCOL():
    #-----------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        def END_PROTOCOL():
                            #------------------------------------------------------------------
                            def BEGIN_PROTOCOL(arg0):
                                byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
bySlotIndex: "BYTE" = None
byRpBonusType: "BYTE" = None  # eDBO_RP_BONUS_TYPE
hTarget: "HOBJECT" = None
vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
vFinalLoc: "_compressedLocation" = None
vFinalSubjectLoc: "_compressedLocation" = None
# If skill effect should be applied on a target character, too, the target character must be included in both byApplyTargetCount and ahApplyTarget.
byApplyTargetCount: "BYTE" = None
ahApplyTarget = [None] * NTL_MAX_NUMBER_OF_SKILL_TARGET  # was HOBJECT[NTL_MAX_NUMBER_OF_SKILL_TARGET]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
# If skill effect should be applied on a target character, too, the target character must be included in both byApplyTargetCount and ahApplyTarget.
byApplyTargetCount: "BYTE" = None
ahApplyTarget = [None] * NTL_MAX_NUMBER_OF_SKILL_TARGET  # was HOBJECT[NTL_MAX_NUMBER_OF_SKILL_TARGET]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        skillTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #--NEW-NEW---------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byRequiredItemPlace: "BYTE" = None
byRequiredItemPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        skillIndex: "BYTE" = None  #old -> bySlotIndex;
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        skillIndex: "BYTE" = None  #old -> bySlotIndex;
byRpBonusType: "BYTE" = None  # eDBO_RP_BONUS_TYPE
bIsRpBonusAuto: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTarget: "HOBJECT" = None
bySkillSlot: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTrainer: "HOBJECT" = None  # 트레이너 핸들
skillId: "TBLIDX" = None  # HTB set 테이블 번호
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vCurLoc: "sVECTOR3" = None  # 진행 위치
vCurDir: "sVECTOR2" = None  # 진행 방향
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byRpBallCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        buffIndex: "BYTE" = None
bySourceType: "BYTE" = None  # eDBO_OBJECT_SOURCE
tblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
byDestPlace: "BYTE" = None
byDestPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
byDestPlace: "BYTE" = None
byDestPos: "BYTE" = None
byStackCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None  # NpcHandle
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
handle: "HOBJECT" = None  # ItemHandle
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None  # NpcHandle
byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTarget: "HOBJECT" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
hRefObject: "HOBJECT" = None  #new
vCurLoc: "_compressedLocation" = None  #new
vCurDir: "_compressedDirection" = None  #new
byKeyPlace: "BYTE" = None  #new
byKeyPos: "BYTE" = None  #new
byApplyTargetCount: "BYTE" = None  #new
ahApplyTarget = [None] * NTL_MAX_NUMBER_OF_SKILL_TARGET  # was HOBJECT[NTL_MAX_NUMBER_OF_SKILL_TARGET]  #new
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None  # NpcHandle
byItemPlace: "BYTE" = None  # Container location of the item to be upgraded
byItemPos: "BYTE" = None  # Position of the item to be upgraded
byStonePlace: "BYTE" = None  # Hoi Poi Stone Container Location
byStonePos: "BYTE" = None  # Hoi Poi stone location
byCorePlace: "BYTE" = None
byCorePos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byPlace: "BYTE" = None  # 아이템 확인시의 확인 할 아이템의 컨테이너 위치
byPos: "BYTE" = None  # 아이템의 포지션.
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
handle: "HOBJECT" = None  # ItemHandle
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
byType: "BYTE" = None  #new
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
byBuyCount: "BYTE" = None
sBuyData = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sSHOP_BUY_CART[NTL_MAX_BUY_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
bySellCount: "BYTE" = None
sSellData = [None] * NTL_MAX_SELL_SHOPPING_CART  # was sSHOP_SELL_CART[NTL_MAX_SELL_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                wszPartyName = [None] * NTL_MAX_SIZE_PARTY_NAME + 1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                hTarget: "HOBJECT" = None
# If the player belong to a party, the part of 'wszPartyName' doesn't need to be sent when inviting another player.
# 이미 파티에 가입한 상태에서 다른 플레이어를 초대할 때에는 wszPartyName 부분을 전송하지 않아도 된다.
# by YOSHIKI(2009-02-13)
wszPartyName = [None] * NTL_MAX_SIZE_PARTY_NAME + 1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        targetCharId: "CHARACTERID" = None
# If the player belong to a party, the part of 'wszPartyName' doesn't need to be sent when inviting another player.
# 이미 파티에 가입한 상태에서 다른 플레이어를 초대할 때에는 wszPartyName 부분을 전송하지 않아도 된다.
# by YOSHIKI(2009-02-13)
wszPartyName = [None] * NTL_MAX_SIZE_PARTY_NAME + 1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wszTargetName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
# If the player belong to a party, the part of 'wszPartyName' doesn't need to be sent when inviting another player.
# 이미 파티에 가입한 상태에서 다른 플레이어를 초대할 때에는 wszPartyName 부분을 전송하지 않아도 된다.
# by YOSHIKI(2009-02-13)
wszPartyName = [None] * NTL_MAX_SIZE_PARTY_NAME + 1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byResponse: "BYTE" = None  # eNTL_INVITATION_RESPONSE
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                hTargetMember: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTargetMember: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byLootingMethod: "BYTE" = None  # eNTL_PARTY_ZENNY_LOOTING
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byLootingMethod: "BYTE" = None  # eNTL_PARTY_ITEM_LOOTING
def END_PROTOCOL():
    #------------------------------------------------------------------
    #BEGIN_PROTOCOL(UG_PARTY_INVEN_ITEM_RANK_SET_REQ)
    #	BYTE				byItemRank; // eITEM_RANK
    #END_PROTOCOL()
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None  # NpcHandle
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
byDestPlace: "BYTE" = None
byDestPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
byDestPlace: "BYTE" = None
byDestPos: "BYTE" = None
byStackCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                handle: "HOBJECT" = None  # NpcHandle
dwZenny: "DWORD" = None  # 빼거나 넣을 액수
bIsSave: "bool" = None  # 1 은 넣을 경우 0 은 빼는경우
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hNpchandle: "HOBJECT" = None
byMerchantTab: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTarget: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTarget: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        socialActionId: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byTsType: "BYTE" = None  # 트리거 타입
tId: "NTL_TS_T_ID" = None
tcCurId: "NTL_TS_TC_ID" = None
tcNextId: "NTL_TS_TC_ID" = None
adwParam = [None] * QUEST_REWARD_SEL_MAX_CNT  # was DWORD[QUEST_REWARD_SEL_MAX_CNT]
byEventType: "BYTE" = None
dwEventData: "DWORD" = None
def END_PROTOCOL():
    #-NEW-NEW----------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byTsType: "BYTE" = None
tId: "NTL_TS_T_ID" = None
tcCurId: "NTL_TS_TC_ID" = None
tcNextId: "NTL_TS_TC_ID" = None
adwParam = [None] * QUEST_REWARD_SEL_MAX_CNT  # was DWORD[QUEST_REWARD_SEL_MAX_CNT]
byEventType: "BYTE" = None
dwEventData: "DWORD" = None
hExcuteItem: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byTsType: "BYTE" = None  # 트리거 타입
tId: "NTL_TS_T_ID" = None
byType: "BYTE" = None
wTSState: "WORD" = None
dwParam: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSource: "HOBJECT" = None
hTarget: "HOBJECT" = None
byEvtGenType: "BYTE" = None
uiParam: "int" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bySrcPos: "BYTE" = None
byDestPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byDeletePos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        tId: "NTL_TS_T_ID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        tId: "NTL_TS_T_ID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        qId: "QUESTID" = None
worldId: "WORLDID" = None
byObjType: "BYTE" = None  # eOBJTYPE
objectTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTarget: "HOBJECT" = None  # 대전신청 상대캐릭터의 핸들
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byAccept: "BYTE" = None  # 1: 수락 0: 거절 2: 수락할상태가 아님 대전 수락 여부
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        tblidx: "TBLIDX" = None
bySlotID: "BYTE" = None
byType: "BYTE" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bySlotID: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # Exchange with the user's request
        hTarget: "HOBJECT" = None  # Target Handle
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # Response from the user
        handle: "HOBJECT" = None  # Handle the requestor
byOK: "BYTE" = None  # Consent or without 1: yes 0: Rejected 3: Busy status
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # Register items in exchange window
        hTarget: "HOBJECT" = None  # Target Handle
hItem: "HOBJECT" = None  # Item Handle
byCount: "BYTE" = None  # Are some of the items that overlap? Default 1 개
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # Items dropped in exchange window
        hTarget: "HOBJECT" = None  # Target Handle
hItem: "HOBJECT" = None  # Item Handle
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 교환창에 아이템 등록
        hTarget: "HOBJECT" = None  # 타겟 핸들
hItem: "HOBJECT" = None  # 아이템 핸들
byCount: "BYTE" = None  # 겹쳐있는 아이템중 몇개인가? Default 1개
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 교환창에 제니 등록 및 변경
        hTarget: "HOBJECT" = None  # TargetHandle
dwZenny: "DWORD" = None  # 옮길 만큼의 제니 (자기가 갖고 있는 제니 한도 내)
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 교환 완료 버튼 클릭
        hTarget: "HOBJECT" = None  # 타겟 핸들
dwPacketCount: "DWORD" = None  # 상대방의 변경 카운트 ( 상대방이 물건을 올려놓거나 삭제 혹은 변경 등 패킷받은 개수 )
bIsSet: "bool" = None  # false : 확인풀기 true: 확인잠금
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 교환 취소 혹은 캐릭종료 거리 이탈시 사용
        hTarget: "HOBJECT" = None  # 타겟 핸들
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # 교환 취소 혹은 캐릭종료 거리 이탈시 사용
        bIsDeny: "bool" = None  # true: 거절 하도록 false: 해제 원상태
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hGuildManagerNpc: "HOBJECT" = None
wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTarget: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwTutorialHint: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):

        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):

                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        hTimeQuestNpc: "HOBJECT" = None
byDifficult: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byBattleMode: "BYTE" = None  # eRANKBATTLE_MODE
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hBoardObject: "HOBJECT" = None
rankBattleTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        rankBattleTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None  # TS Object 제단
sData = [None] * NTL_ITEM_MAX_DRAGONBALL  # was sITEM_POSITION_DATA[NTL_ITEM_MAX_DRAGONBALL]  # 인벤상의 드래곤볼아이템
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None  # TS Object 제단
rewardTblidx: "TBLIDX" = None  # 선택 보상 테이블 인덱스
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        wcPrivateShopName = [None] * NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_PRIVATESHOP_NAME_IN_UNICODE + 1]
bIsOwnerEmpty: "bool" = None  #true이면 주인이 자리를 비운것
byNoticeSize: "BYTE" = None
wcNotice = [None] * NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1  # was WCHAR[NTL_MAX_PRIVATESHOP_NOTICE_IN_UNICODE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                byPrivateShopInventorySlotPos: "BYTE" = None
byInventoryPlace: "BYTE" = None
byInventoryPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byPrivateShopInventorySlotPos: "BYTE" = None
dwZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byPrivateShopInventorySlotPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hOwner: "HOBJECT" = None
byPrivateShopInventorySlotPos = [None] * NTL_MAX_BUY_SHOPPING_CART  # was BYTE[NTL_MAX_BUY_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hOwner: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hOwner: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hOwner: "HOBJECT" = None
byPrivateShopInventorySlotPos: "BYTE" = None
byItemState: "BYTE" = None  #eITEMSTATE 값을 갖는다
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
byMailType: "BYTE" = None  # eMAIL_TYPE
sItemData: "sITEM_POSITION_DATA" = None  # 아이템포지션
dwZenny: "DWORD" = None  # Req or Give Zenny
byDay: "BYTE" = None  # 유효만료날짜 최대 10일
wszTargetName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]  # 받을 캐릭 이름
byTextSize: "BYTE" = None  # 가변길이 패킷용 텍스트 사이즈
wszText = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]  # 메일내용
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
mailID: "MAILID" = None  # 메일 아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
mailID: "MAILID" = None  # 메일 아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
mailID: "MAILID" = None  # 메일 아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
byCount: "BYTE" = None
aMailID = [None] * NTL_MAX_MAIL_SLOT_COUNT  # was MAILID[NTL_MAX_MAIL_SLOT_COUNT]  # 메일 아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
mailID: "MAILID" = None  # 메일 아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
mailID: "MAILID" = None  # 메일 아이디
bIsLock: "bool" = None  # Lock 1: Unlock: 0
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None  # 메일송수신탑 오브젝트 (스카우트파츠 착용시 INVALID_OBJECT )
byCount: "BYTE" = None
aMailID = [None] * NTL_MAX_COUNT_OF_MULTI_DEL  # was MAILID[NTL_MAX_COUNT_OF_MULTI_DEL]  # 메일 아이디
def END_PROTOCOL():
    #------------------------------------------------------------------
    #BEGIN_PROTOCOL( UG_PORTAL_START_REQ )
    #	HOBJECT				handle;			// 해당 NPC 검사후 포탈 정보 로딩
    #END_PROTOCOL()
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
byPoint: "BYTE" = None  # 0~7까지 선택된 인덱스
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None  # Object Handle
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hGuildManagerNpc: "HOBJECT" = None
byFunction: "BYTE" = None  # 추가할 기능 번호 eDBO_GUILD_FUNCTION
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hGuildManagerNpc: "HOBJECT" = None
dwZenny: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None  # 창고 NpcHandle
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None  # 창고 NpcHandle
bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
byDestPlace: "BYTE" = None
byDestPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None  # 창고 NpcHandle
bySrcPlace: "BYTE" = None
bySrcPos: "BYTE" = None
byDestPlace: "BYTE" = None
byDestPos: "BYTE" = None
byStackCount: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                handle: "HOBJECT" = None  # NpcHandle
dwZenny: "DWORD" = None  # 빼거나 넣을 액수
bIsSave: "bool" = None  # 1 은 넣을 경우 0 은 빼는경우
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hAnotherUser: "HOBJECT" = None  #유져가 선택한 User 핸들
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        sMark: "sDBO_GUILD_MARK" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        sMark: "sDBO_GUILD_MARK" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None  # NpcHandle
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME + 1]
byPlace: "BYTE" = None  #New
byPos: "BYTE" = None  #New
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bySlot: "BYTE" = None
hTarget: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTarget: "HOBJECT" = None  # NpcHandle
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        hNpchandle: "HOBJECT" = None  # NpcHandle
byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        def END_PROTOCOL():
                            #------------------------------------------------------------------
                            def BEGIN_PROTOCOL(arg0):
                                def END_PROTOCOL():
                                    #------------------------------------------------------------------
                                    def BEGIN_PROTOCOL(arg0):
                                        wszTeamName = [None] * NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1  # was WCHAR[NTL_MAX_LENGTH_BUDOKAI_TEAM_NAME_IN_UNICODE + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        def END_PROTOCOL():
                            #------------------------------------------------------------------
                            def BEGIN_PROTOCOL(arg0):
                                def END_PROTOCOL():
                                    #------------------------------------------------------------------
                                    def BEGIN_PROTOCOL(arg0):
                                        def END_PROTOCOL():
                                            #------------------------------------------------------------------
                                            def BEGIN_PROTOCOL(arg0):
                                                byMudosaIndex: "BYTE" = None  # 무도사 인덱스
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                socialAction: "ANIMATIONID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        def END_PROTOCOL():
                            #------------------------------------------------------------------
                            def BEGIN_PROTOCOL(arg0):
                                def END_PROTOCOL():
                                    #------------------------------------------------------------------
                                    def BEGIN_PROTOCOL(arg0):
                                        byMatchType: "BYTE" = None  # eBUDOKAI_MATCH_TYPE
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byMatchType: "BYTE" = None  # eBUDOKAI_MATCH_TYPE
byMatchWorldType: "BYTE" = None  # eMATCHWORLD_TYPE
byMatchDepth: "BYTE" = None  # eBUDOKAI_MATCH_DEPTH
byMatchIndex: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                handle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
byBuyCount: "BYTE" = None
sBuyData = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sSHOP_BUY_CART[NTL_MAX_BUY_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                handle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        eDiff: "ePARTY_DUNGEON_STATE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                hNpc: "HOBJECT" = None  #changed handle to hNpc
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bTeleport: "bool" = None  # true : 확인, false : 취소
byTeleportIndex: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        objHandle: "HOBJECT" = None
recipeTblidx: "TBLIDX" = None
byMaterialCount: "BYTE" = None
aMaterialSlot = [None] * DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM  # was sINVEN_SLOT[DBO_MAX_COUNT_RECIPE_MATERIAL_ITEM]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        def END_PROTOCOL():
                            #------------------------------------------------------------------
                            def BEGIN_PROTOCOL(arg0):
                                byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                idFuelItemTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                hObject: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None
dojoTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hGuildManagerNpc: "HOBJECT" = None
byFunction: "BYTE" = None  # 추가할 기능 번호 eDBO_GUILD_FUNCTION
byPlace: "BYTE" = None  # 호이포이락이 필요시 인벤위치 불필요시 INVALID_BYTE
byPos: "BYTE" = None  # 호이포이락이 필요시 인벤위치 불필요시 INVALID_BYTE
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None
sData: "sDBO_DOGI_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None
sData: "sDBO_DOGI_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None
sData: "sDBO_DOGI_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hObject: "HOBJECT" = None
sData: "sDBO_DOGI_DATA" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # Application for Contest Contest (Challenger)
        hNpcHandle: "HOBJECT" = None  # Dojo manager
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # Responding to the application for a dojo war (stamp owner)
        bIsAccept: "bool" = None  # Response to the application 1: Accept 0: Refuse
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                byBuyCount: "BYTE" = None
sBuyData = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sSHOP_BUY_CART[NTL_MAX_BUY_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        bIsWorldMapOpen: "bool" = None
worldMapZoneId: "TBLIDX" = None  #new
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hNpcHandle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wResultCode: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byAvatarType: "BYTE" = None
Unknown: "WORD" = None
Unknown2: "WORD" = None
Unknown3: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        merchantTblidx: "TBLIDX" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hItemHandle: "HOBJECT" = None
itemTblidx: "TBLIDX" = None  #new
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        qwProductId: "QWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        qwProductId: "QWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        def END_PROTOCOL():
                            #------------------------------------------------------------------
                            def BEGIN_PROTOCOL(arg0):
                                dwIdxHlsTable: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
dwIdxHlsTable: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        sNext: "sGAME_MANIA_TIME" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    #//////////////////	ALL NEW 	////////////////////
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # not used
        bRet: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # not used
        byCount: "BYTE" = None
bRet: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # not used
        achData = [None] * NTL_SCS_IMAGE_REPLY_LENGTH  # was char[NTL_SCS_IMAGE_REPLY_LENGTH]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # not used
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hHandle: "HOBJECT" = None
bySlot: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hHandle: "HOBJECT" = None
bySlot: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hHandle: "HOBJECT" = None
bySlot: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byPlace: "BYTE" = None
byPos: "BYTE" = None
awchCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bEnable: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        dwPrice: "DWORD" = None
byPlace: "BYTE" = None
byPosition: "BYTE" = None
byCount: "BYTE" = None
byTime: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        nItem: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        nItem: "ITEMID" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        charId: "CHARACTERID" = None
awchItemName = [None] * DBO_MAX_LENGTH_ITEM_NAME_TEXT + 1  # was WCHAR[DBO_MAX_LENGTH_ITEM_NAME_TEXT + 1]
byClassType: "BYTE" = None
byTabType: "BYTE" = None
byItemType: "BYTE" = None
byMinLevel: "BYTE" = None
byMaxLevel: "BYTE" = None
byRank: "BYTE" = None
uiPage: "int" = None
bySortType: "BYTE" = None
byPage: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byPlace: "BYTE" = None
byPos: "BYTE" = None
hTarget: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                byIndex: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byIndex: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byIndex: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byRingPartsType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
byNonNpcMerchantType: "BYTE" = None
byBuyCount: "BYTE" = None
sBuyData = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sSHOP_BUY_CART[NTL_MAX_BUY_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
byNonNpcMerchantType: "BYTE" = None
bySellCount: "BYTE" = None
sSellData = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sSHOP_BUY_CART[NTL_MAX_BUY_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byNonNpcMerchantType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byNonNpcMerchantType: "BYTE" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byNonNpcMerchantType: "BYTE" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byAvatarType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byAvatarType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        skillIndex: "BYTE" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hRequestNpc: "HOBJECT" = None
byDifficulty: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hRequestNpc: "HOBJECT" = None
hRequestTriggerObject: "HOBJECT" = None
rankBattleWorldTblidx: "TBLIDX" = None
byDifficulty: "BYTE" = None
hItem: "HOBJECT" = None
byDungeonType: "BYTE" = None
byRegionType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        partyId: "PARTYID" = None
byDungeonType: "BYTE" = None
byRegionType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        partyId: "PARTYID" = None
byType: "BYTE" = None
byRoleplay: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                byPageNumber: "BYTE" = None
bySelectDungeonType: "BYTE" = None
bySelectRegion: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        partyId: "PARTYID" = None
byDungeonType: "BYTE" = None
byRegionType: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                byAgree: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hNpc: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hNpc: "HOBJECT" = None
dwcTblidx: "DWORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bEnter: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                def END_PROTOCOL():
                    #------------------------------------------------------------------
                    def BEGIN_PROTOCOL(arg0):
                        tblIndex: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bySelectState: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hNpc: "HOBJECT" = None
hItem: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                hNpcHandle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hNpcHandle: "HOBJECT" = None
eventTblidx: "TBLIDX" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hNpcHandle: "HOBJECT" = None
byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
byCouponPlace: "BYTE" = None
byCouponPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        handle: "HOBJECT" = None
sBuyData: "sSHOP_BUY_CART" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hNpcHandle: "HOBJECT" = None
byOldItemPlace: "BYTE" = None
byOldItemPos: "BYTE" = None
byNewItemPlace: "BYTE" = None
byNewItemPos: "BYTE" = None
byPowderPlace: "BYTE" = None
byPowderPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
bySealPlace: "BYTE" = None
bySealPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byRank: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hItemHandle: "HOBJECT" = None
byDice: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                nShopVersion: "int" = None
byBuyCount: "BYTE" = None
sBuyData = [None] * NTL_MAX_BUY_SHOPPING_CART  # was sSHOP_BUY_CART[NTL_MAX_BUY_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
byBeadPlace: "BYTE" = None
byBeadPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        npcHandle: "HOBJECT" = None
byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
byAdditionalAttribute: "BYTE" = None
byAdditialItemPlace: "BYTE" = None
byAdditialItemPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bInvisibleCostume: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byInventoryType: "BYTE" = None
hNpcHandle: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
byKitPlace: "BYTE" = None
byKitPos: "BYTE" = None
wOptionIndex: "WORD" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
byMoveDirection: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
byMoveDirection: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
byMoveDirection: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
byMoveDirection: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
byMoveDirection: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hTarget: "HOBJECT" = None
fDistance: "float" = None
byMovementReason: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):  # todo
        def END_PROTOCOL():
            #------------------------------------------------------------------
            def BEGIN_PROTOCOL(arg0):
                byAvatarType: "BYTE" = None  # eDBO_AVATAR_TYPE
skillTblidx: "TBLIDX" = None
bActivate: "bool" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
byMascotLevelUpSlot: "BYTE" = None
byMascotOfferingSlot: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bySkillSlot: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bySkillSlot: "BYTE" = None
byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bySkillSlot: "BYTE" = None
byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bySkillSlot: "BYTE" = None
worldTblidx: "TBLIDX" = None
targetTblidx: "TBLIDX" = None  #Example when using teleport to npc skill it has the npc tblidx here.
uiUnknown: "UINT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byItemCount: "BYTE" = None
ahHandle = [None] * DBO_MASCOT_MAX_LOOT  # was HOBJECT[DBO_MASCOT_MAX_LOOT]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        bySellCount: "BYTE" = None
sSellData = [None] * NTL_MAX_SELL_SHOPPING_CART  # was sSHOP_SELL_CART[NTL_MAX_SELL_SHOPPING_CART]
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byMascotPos: "BYTE" = None
bySealPlace: "BYTE" = None
bySealPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byItemPlace: "BYTE" = None
byItemPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        byAvatarType: "BYTE" = None
vCurLoc: "_compressedLocation" = None
vCurDir: "_compressedDirection" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hSubject: "HOBJECT" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        hNpcHandle: "HOBJECT" = None
byPlace: "BYTE" = None
byPos: "BYTE" = None
def END_PROTOCOL():
    #------------------------------------------------------------------
    def BEGIN_PROTOCOL(arg0):
        fAppTime: "float" = None
bSpeedHack: "bool" = None
dwCameraMoveCount: "DWORD" = None
def END_PROTOCOL():
    pass  # TODO(snake): port the rest of this

    # #pragma pack()
