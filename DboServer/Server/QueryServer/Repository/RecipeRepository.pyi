# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/RecipeRepository.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/QueryServer/Repository/RecipeRepository.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSingleton import *  # noqa: F403 (it is fine)
from DatabaseEnv import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)

class CRecipeRepository(CNtlSingleton<CRecipeRepository>):

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def DeleteRecipes(self, charId) -> None: ...
    def InsertRecipe(self, charId, recipeTblidx, byRecipeType) -> None: ...


GetRecipeRepository = lambda : CRecipeRepository.GetInstance()
g_pRecipeRepository = GetRecipeRepository()
