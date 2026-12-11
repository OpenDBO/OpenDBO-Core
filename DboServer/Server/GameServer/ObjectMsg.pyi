# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ObjectMsg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ObjectMsg.h` (507 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_OBJECTMSG_H__  (preprocessor? i barely know her)
__INC_DBOG_OBJECTMSG_H__ = True

from NtlLinkList import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)


class eOBJMSG_ID(IntEnum):
    OBJMSG_YOU_HIT = auto()
    OBJMSG_YOU_HIT_BY_SKILL = auto()
    OBJMSG_YOU_HIT_HTB = auto()
    OBJMSG_YOU_HELP_ME = auto()
    OBJMSG_YOU_KEEP_AGGRO = auto()
    OBJMSG_TRIGGER_EVENT = auto()
    OBJMSG_TQS_EVENT = auto()
    OBJMSG_YOU_FACED = auto()
    OBJMSG_YOU_ALLIANCE_HELP_ME = auto()
    OBJMSG_WPS_EVENT = auto()
    OBJMSG_SEND_WPS_EVENT_TO_SPS = auto()
    OBJMSG_SEND_ITEM_EVENT_TO_SPS = auto()
    OBJMSG_SEND_WPS_EVENT_TO_AIS = auto()
    OBJMSG_SEND_TQS_EVENT_TO_AIS = auto()
    OBJMSG_CHAR_TURNING_END = auto()
    OBJMSG_START_ESCORT = auto()


    OBJMSG_SEND_TS_EVENT_TO_WPS = auto()
    OBJMSG_SEND_SPS_EVENT_TO_WPS = auto()
    OBJMSG_SEND_AI_EVENT_TO_WPS = auto()
    OBJMSG_SEND_ITEM_EVENT_TO_WPS = auto()
    OBJMSG_SEND_TQS_EVENT_TO_WPS = auto()
    OBJMSG_SEND_WPS_EVENT_TO_WPS = auto()
    OBJMSG_SEND_SPS_EVENT = auto()

    OBJMSG_COUNT = auto()

#--------------------------------------------------------------------------------------//
#	OBJECT MESSAGT
#--------------------------------------------------------------------------------------//
class CObjectMsg:
    # friend class CObjectMsgQueue  (python has no friends)

    # public:  (we are all consenting adults here)

    def __init__(self, msgID): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def GetTime(self) -> "DWORD":
        return m_dwTime

    def GetID(self) -> "int":
        return m_msgID

    def GetRefCount(self) -> "int":
        return m_refCount

    def AddRef(self, nCount) -> None:
        m_refCount += nCount

    # public:  (we are all consenting adults here)

    def Release(self, pObjMsg) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_msgID: "int" = None

    self.m_dwTime: "DWORD" = None

    self.m_refCount: "int" = None


#--------------------------------------------------------------------------------------//
#	OBJECT MESSAGE LINGER
#--------------------------------------------------------------------------------------//
class CObjectMsgLinker(CNtlLinkObject):
    # friend class CObjectMsgQueue  (python has no friends)

    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pObjectMsg(NULL)

        def __del__(self):
            pass

        # private:  (we are all consenting adults here)

    self.m_pObjectMsg: "CObjectMsg" = None



#--------------------------------------------------------------------------------------//
#	OBJECT MESSAGT QUEUE
#--------------------------------------------------------------------------------------//
class CObjectMsgQueue:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Clear(self) -> None: ...

    def Push(self, pObjectMsg, dwDelayTime) -> None: ...

    def Pop(self, dwProcessTime) -> "CObjectMsg": ...

    def UpdateTick(self, dwTickDiff) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_queue: "CNtlLinkList" = None



#--------------------------------------------------------------------------------------//
#	OBJECT MESSAGE CLASSES
#--------------------------------------------------------------------------------------//
class CObjMsg_YouHit(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_YOU_HIT)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.hSource: "HOBJECT" = None
    self.byAttackResult: "BYTE" = None
    self.attackResultValue: "int" = None
    self.byAttackSequence: "BYTE" = None
    self.vShift: "CNtlVector" = None


class CObjMsg_YouHitBySkill(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_YOU_HIT_BY_SKILL)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.hSource: "HOBJECT" = None
    self.skillId: "TBLIDX" = None
    self.byAttackResult: "BYTE" = None
    self.aEffectResult = [None] * NTL_MAX_EFFECT_IN_SKILL  # was sDBO_SYSTEM_EFFECT_RESULT[NTL_MAX_EFFECT_IN_SKILL]
    self.vShift: "CNtlVector" = None


class CObjMsg_YouHitByHTB(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_YOU_HIT_HTB)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.hSource: "HOBJECT" = None
    self.wResultValue: "WORD" = None


class CObjMsg_YouHelpMe(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_YOU_HELP_ME)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.hSource: "HOBJECT" = None
    self.hTarget: "HOBJECT" = None
    self.dwAggroPoint: "DWORD" = None
    self.partyID: "PARTYID" = None


class CObjMsg_YouKeepAggro(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_YOU_KEEP_AGGRO)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.hSource: "HOBJECT" = None
    self.hProvoker: "HOBJECT" = None
    self.dwAggroPoint: "DWORD" = None


class CObjMsg_TriggerEvent(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_TRIGGER_EVENT)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.hSource: "HOBJECT" = None
    self.byTriggerType: "BYTE" = None
    self.teid: "NTL_TS_EVENT_ID" = None


class CObjMsg_TqsEvent(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_TQS_EVENT)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.eventID: "DWORD" = None


class CObjMsg_YouFaced(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_YOU_FACED)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.hSource: "HOBJECT" = None


class CObjMsg_AllianceYouHelpMe(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_YOU_ALLIANCE_HELP_ME)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.hRequester: "HOBJECT" = None


class CObjMsg_WpsEvent(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_WPS_EVENT)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.eventID: "DWORD" = None


class CObjMsg_SendWpsEventToSps(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_SEND_WPS_EVENT_TO_SPS)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.eventID: "DWORD" = None


class CObjMsg_SendItemEventToSps(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_SEND_ITEM_EVENT_TO_SPS)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.itemTblidx: "TBLIDX" = None


class CObjMsg_SendWpsEventToAis(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_SEND_WPS_EVENT_TO_AIS)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.eventId: "DWORD" = None


class CObjMsg_SendTqsEventToAis(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_SEND_TQS_EVENT_TO_AIS)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.eventId: "DWORD" = None


class CObjMsg_CharTurningEnd(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_CHAR_TURNING_END)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.directTblidx: "TBLIDX" = None


class CObjMsg_StartEscort(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_START_ESCORT)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.m_byEscortType: "BYTE" = None  #eESCORT_TYPE


class CObjMsg_SendTsEventToWps(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_SEND_TS_EVENT_TO_WPS)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.teId: "int" = None
    self.byTriggerType: "BYTE" = None



class CObjMsg_SendSpsEventToWps(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_SEND_SPS_EVENT_TO_WPS)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.eObjType: "BYTE" = None

    self.objectTblidx: "TBLIDX" = None

    self.eventId: "DWORD" = None



class CObjMsg_SendAisEventToWps(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_SEND_AI_EVENT_TO_WPS)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.eObjType: "BYTE" = None

    self.objectTblidx: "TBLIDX" = None

    self.eventId: "DWORD" = None


class CObjMsg_SendItemEventToWps(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_SEND_ITEM_EVENT_TO_WPS)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.itemTblidx: "TBLIDX" = None


class CObjMsg_SendTqsEventToWps(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_SEND_TQS_EVENT_TO_WPS)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.eventId: "DWORD" = None


class CObjMsg_SendWpsEventToWps(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_SEND_WPS_EVENT_TO_WPS)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)

    self.eventId: "DWORD" = None

    self.wpsTblidx: "TBLIDX" = None



class CObjMsg_SendSpsEvent(CObjectMsg):
    # public:  (we are all consenting adults here)

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CObjectMsg(OBJMSG_SEND_SPS_EVENT)

        def __del__(self):
            pass

        # public:  (we are all consenting adults here)


    self.targetTblidx: "TBLIDX" = None

    self.eventId: "DWORD" = None




# #endif
