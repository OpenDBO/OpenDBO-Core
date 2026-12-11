# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSEventFactoryType.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSEventFactoryType.h` (440 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSEVENTFACTORYTYPE_H_  (preprocessor? i barely know her)
_DBO_TSEVENTFACTORYTYPE_H_ = True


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

#
# Event 관련 객체를 Runtime 시에 생성하기 위한 event entity type class 들


class CDboTSEntityFactoryType_CDboTSClickNPC(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSClickObject(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSColObject(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSItemUse(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSItemGet(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSItemEquip(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSScoutUse(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSRcvSvrEvt(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSSkillUse(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSColRgn(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSRB(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSClickMob(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSSearchQuest(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSBindStone(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSItemUpgrade(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSTeleport(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSBudokai(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSSlotMachine(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSHoipoiMix(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSPrivateShop(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSFreeBattle(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSItemIdentity(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSUseMail(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSParty(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSClickSideIcon(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSDialogOpen(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSQuest(CNtlTSEntityFactoryType_CNtlTSEvent):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSEntityFactoryType_CDboTSLevelCheck(CNtlTSEntityFactoryType_CNtlTSEvent):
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
