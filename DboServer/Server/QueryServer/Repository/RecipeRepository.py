# -*- coding: utf-8 -*-
"""
DboServer/Server/QueryServer/Repository/RecipeRepository.py

Python module, lovingly hand-ported from `DboServer/Server/QueryServer/Repository/RecipeRepository.cpp` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from RecipeRepository import *  # noqa: F403 (it is fine)
from ...QueryServer import *  # noqa: F403 (it is fine)


def DeleteRecipes(self, charId) -> None:
    GetCharDB.Execute("DELETE FROM hoipoi_recipe WHERE char_id=%u", charId)

def InsertRecipe(self, charId, recipeTblidx, byRecipeType) -> None:
    GetCharDB.Execute("INSERT INTO hoipoi_recipe (char_id,recipe_tblidx,recipe_type) VALUES (%u,%u,%u)", charId, recipeTblidx, byRecipeType)
