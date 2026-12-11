# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSActFactoryType.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSActFactoryType.h` (802 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSACTFACTORYTYPE_H_  (preprocessor? i barely know her)
_DBO_TSACTFACTORYTYPE_H_ = True


from DboTSActQItem import *  # noqa: F403 (it is fine)
from DboTSActItem import *  # noqa: F403 (it is fine)
from DboTSActETimerS import *  # noqa: F403 (it is fine)
from DboTSActETimerE import *  # noqa: F403 (it is fine)
from DboTSAcTSToCEvt import *  # noqa: F403 (it is fine)
from DboTSActNPCConv import *  # noqa: F403 (it is fine)
from DboTSActRegQInfo import *  # noqa: F403 (it is fine)
from DboTSActDir import *  # noqa: F403 (it is fine)
from DboTSActOPCam import *  # noqa: F403 (it is fine)
from DboTSActTWaitTS import *  # noqa: F403 (it is fine)
from DboTSActInSSM import *  # noqa: F403 (it is fine)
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


#
# Action 관련 객체를 Runtime 시에 생성하기 위한 action entity type class 들


class CDboTSEntityFactoryType_CDboTSActQItem(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActItem(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActETimerS(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActETimerE(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActSToCEvt(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSActNPCConv(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSActRegQInfo(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSActDir(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSActOPCam(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSActTWaitTS(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSActInSSM(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSActTSState(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSActPortal(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActObjState(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActConcCheck(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActObjConv(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActHint(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActSendSvrEvt(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActTMQStage(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSActOpenWindow(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActTMQTimeBonus(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActTelecast(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActDirIndicator(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActOPObject(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActDrop(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActRmvCoupon(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActEscort(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActTMQInfoShow(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActWorldPlayScript(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActSWProbSF(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActPCConv(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActCustomEvt(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActTelMudosa(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActTelMinorMatch(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActPIDgn(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActTLQ(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActDoSkill(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActTObjFriendly(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActBroadMsg(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSActMiniNarration(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActRegCTiming(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActExcCGroup(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActSkipCont(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActObjWPS(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActDojo(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSActOutMsg(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSActWPSFD(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSActMail(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSActAvatarDead(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSActSkyDgn(CNtlTSEntityFactoryType_CNtlTSAction):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...






# #endif
