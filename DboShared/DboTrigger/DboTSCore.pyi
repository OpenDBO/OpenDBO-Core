# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCore.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCore.h` (226 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCORE_H_  (preprocessor? i barely know her)
_DBO_TSCORE_H_ = True


#
# Ntl core system includes


from NtlQuest import *  # noqa: F403 (it is fine)


#
# Dbo system includes


from DboTSCoreDefine import *  # noqa: F403 (it is fine)


#
# Dbo trigger system entity includes


from DboTSEntityFactory import *  # noqa: F403 (it is fine)

# Event

from DboTSEventFactoryType import *  # noqa: F403 (it is fine)

from DboTSClickNPC import *  # noqa: F403 (it is fine)
from DboTSClickObject import *  # noqa: F403 (it is fine)
from DboTSColObject import *  # noqa: F403 (it is fine)
from DboTSItemUse import *  # noqa: F403 (it is fine)
from DboTSItemGet import *  # noqa: F403 (it is fine)
from DboTSItemEquip import *  # noqa: F403 (it is fine)
from DboTSScoutUse import *  # noqa: F403 (it is fine)
from DboTSRcvSvrEvt import *  # noqa: F403 (it is fine)
from DboTSSkillUse import *  # noqa: F403 (it is fine)
from DboTSColRgn import *  # noqa: F403 (it is fine)
from DboTSRB import *  # noqa: F403 (it is fine)
from DboTSClickMob import *  # noqa: F403 (it is fine)
from DboTSSearchQuest import *  # noqa: F403 (it is fine)
from DboTSBindStone import *  # noqa: F403 (it is fine)
from DboTSItemUpgrade import *  # noqa: F403 (it is fine)
from DboTSTeleport import *  # noqa: F403 (it is fine)
from DboTSBudokai import *  # noqa: F403 (it is fine)
from DboTSSlotMachine import *  # noqa: F403 (it is fine)
from DboTSHoipoiMix import *  # noqa: F403 (it is fine)
from DboTSPrivateShop import *  # noqa: F403 (it is fine)
from DboTSFreeBattle import *  # noqa: F403 (it is fine)
from DboTSItemIdentity import *  # noqa: F403 (it is fine)
from DboTSUseMail import *  # noqa: F403 (it is fine)
from DboTSParty import *  # noqa: F403 (it is fine)
from DboTSClickSideIcon import *  # noqa: F403 (it is fine)
from DboTSDialogOpen import *  # noqa: F403 (it is fine)
from DboTSQuest import *  # noqa: F403 (it is fine)
from DboTSLevelCheck import *  # noqa: F403 (it is fine)

# Condition

from DboTSCondFactoryType import *  # noqa: F403 (it is fine)

from DboTSCheckClrQst import *  # noqa: F403 (it is fine)
from DboTSCheckItem import *  # noqa: F403 (it is fine)
from DboTSCheckLvl import *  # noqa: F403 (it is fine)
from DboTSCheckPCCls import *  # noqa: F403 (it is fine)
from DboTSCheckPCRace import *  # noqa: F403 (it is fine)
from DboTSCheckQItem import *  # noqa: F403 (it is fine)
from DboTSCheckSSM import *  # noqa: F403 (it is fine)
from DboTSCheckSToCEvt import *  # noqa: F403 (it is fine)
from DboTSCheckWItem import *  # noqa: F403 (it is fine)
from DboTSCheckObjItem import *  # noqa: F403 (it is fine)
from DboTSCheckInNPC import *  # noqa: F403 (it is fine)
from DboTSCheckObjState import *  # noqa: F403 (it is fine)
from DboTSCheckInWorld import *  # noqa: F403 (it is fine)
from DboTSCheckOPObject import *  # noqa: F403 (it is fine)
from DboTSCheckNPCDead import *  # noqa: F403 (it is fine)
from DboTSCheckDistWithNPC import *  # noqa: F403 (it is fine)
from DboTSCheckAttachObj import *  # noqa: F403 (it is fine)
from DboTSCheckProgQuest import *  # noqa: F403 (it is fine)
from DboTSCheckReputation import *  # noqa: F403 (it is fine)
from DboTSCheckBudokaiState import *  # noqa: F403 (it is fine)
from DboTSCheckCustomEvent import *  # noqa: F403 (it is fine)
from DboTSCheckAvatarDead import *  # noqa: F403 (it is fine)
from DboTSCheckOutRgn import *  # noqa: F403 (it is fine)

# Action

from DboTSActFactoryType import *  # noqa: F403 (it is fine)

from DboTSActDir import *  # noqa: F403 (it is fine)
from DboTSActETimerS import *  # noqa: F403 (it is fine)
from DboTSActETimerE import *  # noqa: F403 (it is fine)
from DboTSActInSSM import *  # noqa: F403 (it is fine)
from DboTSActItem import *  # noqa: F403 (it is fine)
from DboTSActNPCConv import *  # noqa: F403 (it is fine)
from DboTSActOPCam import *  # noqa: F403 (it is fine)
from DboTSActQItem import *  # noqa: F403 (it is fine)
from DboTSActRegQInfo import *  # noqa: F403 (it is fine)
from DboTSAcTSToCEvt import *  # noqa: F403 (it is fine)
from DboTSActTWaitTS import *  # noqa: F403 (it is fine)
from DboTSActTSState import *  # noqa: F403 (it is fine)
from DboTSActPortal import *  # noqa: F403 (it is fine)
from DboTSActObjState import *  # noqa: F403 (it is fine)
from DboTSActConcCheck import *  # noqa: F403 (it is fine)
from DboTSActObjConv import *  # noqa: F403 (it is fine)
from DboTSActHint import *  # noqa: F403 (it is fine)
from DboTSActSendSvrEvt import *  # noqa: F403 (it is fine)
from DboTSActTMQStage import *  # noqa: F403 (it is fine)
from DboTSActOpenWindow import *  # noqa: F403 (it is fine)
from DboTSActTMQTimeBonus import *  # noqa: F403 (it is fine)
from DboTSActTelecast import *  # noqa: F403 (it is fine)
from DboTSActDirIndicator import *  # noqa: F403 (it is fine)
from DboTSActOPObject import *  # noqa: F403 (it is fine)
from DboTSActDrop import *  # noqa: F403 (it is fine)
from DboTSActRmvCoupon import *  # noqa: F403 (it is fine)
from DboTSActEscort import *  # noqa: F403 (it is fine)
from DboTSActTMQInfoShow import *  # noqa: F403 (it is fine)
from DboTSActWorldPlayScript import *  # noqa: F403 (it is fine)
from DboTSActSWProbSF import *  # noqa: F403 (it is fine)
from DboTSActPCConv import *  # noqa: F403 (it is fine)
from DboTSActCustomEvt import *  # noqa: F403 (it is fine)
from DboTSActTelMudosa import *  # noqa: F403 (it is fine)
from DboTSActTelMinorMatch import *  # noqa: F403 (it is fine)
from DboTSActPIDgn import *  # noqa: F403 (it is fine)
from DboTSActTLQ import *  # noqa: F403 (it is fine)
from DboTSActDoSkill import *  # noqa: F403 (it is fine)
from DboTSActTObjFriendly import *  # noqa: F403 (it is fine)
from DboTSActBroadMsg import *  # noqa: F403 (it is fine)
from DboTSActOutMsg import *  # noqa: F403 (it is fine)
from DboTSActWPSFD import *  # noqa: F403 (it is fine)
from DboTSActMail import *  # noqa: F403 (it is fine)
from DboTSActAvatarDead import *  # noqa: F403 (it is fine)
from DboTSActMiniNarration import *  # noqa: F403 (it is fine)
from DboTSActRegCTiming import *  # noqa: F403 (it is fine)
from DboTSActExcCGroup import *  # noqa: F403 (it is fine)
from DboTSActSkipCont import *  # noqa: F403 (it is fine)
from DboTSActObjWPS import *  # noqa: F403 (it is fine)
from DboTSActDojo import *  # noqa: F403 (it is fine)
from DboTSActSkyDgn import *  # noqa: F403 (it is fine)

# Container

from DboTSContGAct import *  # noqa: F403 (it is fine)
from DboTSContGCond import *  # noqa: F403 (it is fine)
from DboTSContUsrSel import *  # noqa: F403 (it is fine)
from DboTSContReward import *  # noqa: F403 (it is fine)
from DboTSContStart import *  # noqa: F403 (it is fine)
from DboTSContEnd import *  # noqa: F403 (it is fine)
from DboTSContNarration import *  # noqa: F403 (it is fine)
from DboTSContProposal import *  # noqa: F403 (it is fine)
from DboTSContSwitch import *  # noqa: F403 (it is fine)
from DboTSContUnifiedNarration import *  # noqa: F403 (it is fine)


#
# Dbo trigger system control includes


from DboTSCtrlFactory import *  # noqa: F403 (it is fine)
from DboTSCtrlFactoryType import *  # noqa: F403 (it is fine)

# Event mapper
from DboTSEMObject import *  # noqa: F403 (it is fine)
from DboTSEMNPC import *  # noqa: F403 (it is fine)
from DboTSEMItem import *  # noqa: F403 (it is fine)
from DboTSEMSvrEvt import *  # noqa: F403 (it is fine)
from DboTSEMSkill import *  # noqa: F403 (it is fine)
from DboTSEMColRgn import *  # noqa: F403 (it is fine)
from DboTSEMRB import *  # noqa: F403 (it is fine)
from DboTSEMMob import *  # noqa: F403 (it is fine)
from DboTSEMBindStone import *  # noqa: F403 (it is fine)
from DboTSEMSearchQuest import *  # noqa: F403 (it is fine)
from DboTSEMItemUpgrade import *  # noqa: F403 (it is fine)
from DboTSEMTeleport import *  # noqa: F403 (it is fine)
from DboTSEMBudokai import *  # noqa: F403 (it is fine)
from DboTSEMSlotMachine import *  # noqa: F403 (it is fine)
from DboTSEMHoipoiMix import *  # noqa: F403 (it is fine)
from DboTSEMPrivateShop import *  # noqa: F403 (it is fine)
from DboTSEMFreeBattle import *  # noqa: F403 (it is fine)
from DboTSEMItemIdentity import *  # noqa: F403 (it is fine)
from DboTSEMUseMail import *  # noqa: F403 (it is fine)
from DboTSEMParty import *  # noqa: F403 (it is fine)
from DboTSEMFLink import *  # noqa: F403 (it is fine)
from DboTSEMSideIcon import *  # noqa: F403 (it is fine)
from DboTSEMLevelCheck import *  # noqa: F403 (it is fine)
from DboTSEMQuest import *  # noqa: F403 (it is fine)
from DboTSEMDialogOpen import *  # noqa: F403 (it is fine)


# Controller
from DboTSQCtrl import *  # noqa: F403 (it is fine)


#
# Dbo trigger system ui includes


from DboTSUIFactory import *  # noqa: F403 (it is fine)
from DboTSUIFactoryType import *  # noqa: F403 (it is fine)

# Agency
from DboTSTAgency import *  # noqa: F403 (it is fine)
from DboTSQAgency import *  # noqa: F403 (it is fine)

# Receiver
from DboTSTRecv import *  # noqa: F403 (it is fine)
from DboTSQRecv import *  # noqa: F403 (it is fine)

# Main
from DboTSMain import *  # noqa: F403 (it is fine)


#
# Etc


from DboTSCompleteQInfo import *  # noqa: F403 (it is fine)


# #endif
