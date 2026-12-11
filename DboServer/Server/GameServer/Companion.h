#pragma once
// Server glue of the companion items. Rules and ini: CompanionPolicy.h.
#include "CompanionPolicy.h"
#include "NtlSharedType.h"

class CPlayer;
class CItem;
class CCharacter;
struct sITEM_TBLDAT;
struct sUSE_ITEM_TBLDAT;

namespace companion
{
	// Cross-checks the configured pets with the loaded tables (after the tables are loaded). A pet whose rows are not all
	// valid is disabled alone. Returns false when the tables are unavailable (everything stays disabled).
	bool ValidateAgainstActiveTables();

	// Item use. True when the item belongs to an enabled, valid companion: then it was fully handled (never consumed; the item cooldown only
	// starts after a successful summon) and rwResult holds the result.
	bool TryUse(CPlayer* pPlayer, CItem* pItem, sITEM_TBLDAT* pItemTbldat, sUSE_ITEM_TBLDAT* pUseTbldat, WORD& rwResult);

	// Player tick: lifetime, world rules, assist, buff pulse. Cheap when the player has no companion.
	void OnPlayerTick(CPlayer* pPlayer);

	// Player leaves the game: removes the buffs of its companion and forgets the state.
	void OnPlayerLeave(CPlayer* pPlayer);

	// True only for a summon pet of an enabled, valid companion.
	bool IsCompanionAttacker(CCharacter* pAttacker);

	// Basic attack of a companion, capped (identity for every other attacker).
	float CapPetHit(CCharacter* pAttacker, CCharacter* pVictim, float fDamage);

	// Scale (0..1) for the damage of one companion skill hit (1 for every other caster).
	float PetSkillScale(CCharacter* pAttacker, CCharacter* pVictim, float fTotalDamage);
}
