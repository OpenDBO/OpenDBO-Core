# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSEntityFactoryType.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSEntityFactoryType.h` (137 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSENTITYFACTORYTYPE_H_  (preprocessor? i barely know her)
_NTL_TSENTITYFACTORYTYPE_H_ = True


from NtlTSScrFactoryType import *  # noqa: F403 (it is fine)
from NtlTSEntity import *  # noqa: F403 (it is fine)
from NtlTSEvent import *  # noqa: F403 (it is fine)
from NtlTSCond import *  # noqa: F403 (it is fine)
from NtlTSAction import *  # noqa: F403 (it is fine)
from NtlTSCont import *  # noqa: F403 (it is fine)
from NtlTSGroup import *  # noqa: F403 (it is fine)
from NtlTSTrigger import *  # noqa: F403 (it is fine)


CNtlTSScrObject = object  # forward declaration (python: "what is a forward declaration")


#
# Entity 를 Runtime 시에 생성하기 위한 entity type class 들


class CNtlTSEntityFactoryType(CNtlTSScrFactoryType):
    # Methods
    # public:  (we are all consenting adults here)
    @abstractmethod
    def CreateObj(self) -> "CNtlTSScrObject": ...
    @abstractmethod
    def DeleteObj(self, pObj) -> None: ...


class CNtlTSEntityFactoryType_CNtlTSEntity(CNtlTSEntityFactoryType):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CNtlTSEntityFactoryType_CNtlTSEvent(CNtlTSEntityFactoryType_CNtlTSEntity):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CNtlTSEntityFactoryType_CNtlTSCond(CNtlTSEntityFactoryType_CNtlTSEntity):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CNtlTSEntityFactoryType_CNtlTSAction(CNtlTSEntityFactoryType_CNtlTSEntity):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CNtlTSEntityFactoryType_CNtlTSCont(CNtlTSEntityFactoryType_CNtlTSEntity):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CNtlTSEntityFactoryType_CNtlTSGroup(CNtlTSEntityFactoryType_CNtlTSEntity):
    def NTL_TS_DECLARE_REGIST_SCRIPT_RUNTIME_CREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Constructions and Destructions
        # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def CreateObj(self) -> "CNtlTSScrObject": ...
    def DeleteObj(self, pObj) -> None: ...


class CNtlTSEntityFactoryType_CNtlTSTrigger(CNtlTSEntityFactoryType_CNtlTSEntity):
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
