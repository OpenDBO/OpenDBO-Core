# -*- coding: utf-8 -*-
"""
DboShared/DboTrigger/DboTSContFactoryType.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/DboTrigger/DboTSContFactoryType.h` (171 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _DBO_TSCONTFACTORYTYPE_H_  (preprocessor? i barely know her)
_DBO_TSCONTFACTORYTYPE_H_ = True


from DboTSContGCond import *  # noqa: F403 (it is fine)
from DboTSContStart import *  # noqa: F403 (it is fine)
from DboTSContGAct import *  # noqa: F403 (it is fine)
from DboTSContSyncAct import *  # noqa: F403 (it is fine)
from DboTSContReward import *  # noqa: F403 (it is fine)
from DboTSContEnd import *  # noqa: F403 (it is fine)
from DboTSContUsrSel import *  # noqa: F403 (it is fine)
from DboTSContNarration import *  # noqa: F403 (it is fine)
from DboTSContProposal import *  # noqa: F403 (it is fine)
from DboTSContSwitch import *  # noqa: F403 (it is fine)
from DboTSContUnifiedNarration import *  # noqa: F403 (it is fine)


#
# Container 관련 객체를 Runtime 시에 생성하기 위한 container type class 들


class CDboTSContFactoryType_CDboTSContGCond(CNtlTSEntityFactoryType_CNtlTSCont):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSContFactoryType_CDboTSContStart(CDboTSContFactoryType_CDboTSContGCond):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSContFactoryType_CDboTSContGAct(CNtlTSEntityFactoryType_CNtlTSCont):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSContFactoryType_CDboTSContReward(CNtlTSEntityFactoryType_CNtlTSCont):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSContFactoryType_CDboTSContEnd(CDboTSContFactoryType_CDboTSContGAct):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSContFactoryType_CDboTSContUsrSel(CNtlTSEntityFactoryType_CNtlTSCont):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSContFactoryType_CDboTSContNarration(CNtlTSEntityFactoryType_CNtlTSCont):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSContFactoryType_CDboTSContProposal(CNtlTSEntityFactoryType_CNtlTSCont):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...

class CDboTSContFactoryType_CDboTSContSwitch(CNtlTSEntityFactoryType_CNtlTSCont):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CDboTSContFactoryType_CDboTSContUnifiedNarration(CNtlTSEntityFactoryType_CNtlTSCont):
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
