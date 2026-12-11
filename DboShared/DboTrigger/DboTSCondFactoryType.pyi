# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSCondFactoryType.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSCondFactoryType.h` (413 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCONDFACTORYTYPE_H_  (preprocessor? i barely know her)
_DBO_TSCONDFACTORYTYPE_H_ = True


from DboTSCheckLvl import *  # noqa: F403 (it is fine)
from DboTSCheckPCCls import *  # noqa: F403 (it is fine)
from DboTSCheckPCRace import *  # noqa: F403 (it is fine)
from DboTSCheckQItem import *  # noqa: F403 (it is fine)
from DboTSCheckClrQst import *  # noqa: F403 (it is fine)
from DboTSCheckItem import *  # noqa: F403 (it is fine)
from DboTSCheckSToCEvt import *  # noqa: F403 (it is fine)
from DboTSCheckSSM import *  # noqa: F403 (it is fine)
from DboTSCheckWItem import *  # noqa: F403 (it is fine)
from DboTSCheckObjItem import *  # noqa: F403 (it is fine)
from DboTSCheckInNPC import *  # noqa: F403 (it is fine)
from DboTSCheckObjState import *  # noqa: F403 (it is fine)
from DboTSCheckInWorld import *  # noqa: F403 (it is fine)
from DboTSCheckOPObject import *  # noqa: F403 (it is fine)
from DboTSCheckHasCoupon import *  # noqa: F403 (it is fine)
from DboTSCheckNPCDead import *  # noqa: F403 (it is fine)
from DboTSCheckDistWithNPC import *  # noqa: F403 (it is fine)
from DboTSCheckSToCDelivery import *  # noqa: F403 (it is fine)
from DboTSCheckAttachObj import *  # noqa: F403 (it is fine)
from DboTSCheckProgQuest import *  # noqa: F403 (it is fine)
from DboTSCheckReputation import *  # noqa: F403 (it is fine)
from DboTSCheckBudokaiState import *  # noqa: F403 (it is fine)
from DboTSCheckCustomEvent import *  # noqa: F403 (it is fine)
from DboTSCheckAvatarDead import *  # noqa: F403 (it is fine)
from DboTSCheckOutRgn import *  # noqa: F403 (it is fine)


#
# Condition 관련 객체를 Runtime 시에 생성하기 위한 condition entity type class 들


class CDboTSEntityFactoryType_CDboTSCheckLvl(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckPCCls(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckPCRace(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckQItem(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckClrQst(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckItem(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckSToCEvt(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckSSM(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckWItem(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckObjItem(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckInNPC(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckObjState(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckInWorld(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckOPObject(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckHasCoupon(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckNPCDead(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckDistWithNPC(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckSToCDelivery(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckAttachObj(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckProgQuest(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckReputation(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckBudokaiState(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckCustomEvent(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckAvatarDead(CNtlTSEntityFactoryType_CNtlTSCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSEntityFactoryType_CDboTSCheckOutRGN(CNtlTSEntityFactoryType_CNtlTSCond):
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
