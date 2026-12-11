# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSCore.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSCore.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TSCORE_H_  (preprocessor? i barely know her)
_NTL_TSCORE_H_ = True


import string  # surely this is on PyPI
import vector  # surely this is on PyPI
import deque  # surely this is on PyPI
import map  # surely this is on PyPI
import stack  # surely this is on PyPI
import algorithm  # surely this is on PyPI


from NtlTSCoreDefine import *  # noqa: F403 (it is fine)
from NtlTSCoreStatic import *  # noqa: F403 (it is fine)


#
# Trigger system utility includes

from NtlTSLog import *  # noqa: F403 (it is fine)

from NtlTSRTTI import *  # noqa: F403 (it is fine)

from NtlTSMemIO import *  # noqa: F403 (it is fine)

from NtlTSScrObject import *  # noqa: F403 (it is fine)
from NtlTSScrFactoryType import *  # noqa: F403 (it is fine)
from NtlTSScrFactory import *  # noqa: F403 (it is fine)
from NtlTSScrStream import *  # noqa: F403 (it is fine)
from NtlTSScrSaver import *  # noqa: F403 (it is fine)


#
# Trigger system entity includes


from NtlTSEntityFactoryType import *  # noqa: F403 (it is fine)
from NtlTSEntityFactory import *  # noqa: F403 (it is fine)

from NtlTSEntity import *  # noqa: F403 (it is fine)
from NtlTSEvent import *  # noqa: F403 (it is fine)
from NtlTSCond import *  # noqa: F403 (it is fine)
from NtlTSAction import *  # noqa: F403 (it is fine)
from NtlTSCont import *  # noqa: F403 (it is fine)
from NtlTSGroup import *  # noqa: F403 (it is fine)
from NtlTSTrigger import *  # noqa: F403 (it is fine)


#
# Trigger system control includes


from NtlTSControlObject import *  # noqa: F403 (it is fine)
from NtlTSControlFactoryType import *  # noqa: F403 (it is fine)
from NtlTSControlFactory import *  # noqa: F403 (it is fine)

from NtlTSController import *  # noqa: F403 (it is fine)
from NtlTSAgency import *  # noqa: F403 (it is fine)
from NtlTSEvtMapper import *  # noqa: F403 (it is fine)



#
# Trigger system ui includes


from NtlTSUIObject import *  # noqa: F403 (it is fine)
from NtlTSUIFactoryType import *  # noqa: F403 (it is fine)
from NtlTSUIFactory import *  # noqa: F403 (it is fine)

from NtlTSRecv import *  # noqa: F403 (it is fine)
from NtlTSAgency import *  # noqa: F403 (it is fine)
from NtlTSMain import *  # noqa: F403 (it is fine)


# #endif
