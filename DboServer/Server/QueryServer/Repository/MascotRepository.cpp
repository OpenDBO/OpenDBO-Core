#include "stdafx.h"
#include "MascotRepository.h"
#include "../QueryServer.h"


void CMascotRepository::DeleteMascots(CHARACTERID charId)
{
	GetCharDB.Execute("DELETE FROM mascots WHERE char_id=%u", charId);
}

void CMascotRepository::InsertMascot(CHARACTERID charId, BYTE bySlotId, DWORD tblidx, DWORD curVP, DWORD maxVP)
{
	GetCharDB.Execute("INSERT INTO mascots (char_id, slot_id, mascot_tblidx, cur_vp, max_vp) VALUES (%u,%u,%u,%u,%u)", charId, bySlotId, tblidx, curVP, maxVP);
}

void CMascotRepository::InsertMascotData(CHARACTERID charId, const sMASCOT_DATA_EX& rData)
{
	static_assert(DBO_MASCOT_MAX_SKILL_COUNT == 4, "the mascots table has four skill columns");

	GetCharDB.Execute("INSERT INTO mascots (char_id, slot_id, mascot_tblidx, cur_vp, max_vp, cur_exp, skill_tblidx_0, skill_tblidx_1, skill_tblidx_2, skill_tblidx_3) VALUES (%u,%u,%u,%u,%u,%u,%u,%u,%u,%u)",
		charId, rData.byIndex, rData.tblidx, rData.dwCurVP, rData.dwMaxVP, rData.dwCurExp, rData.skillTblidx[0], rData.skillTblidx[1], rData.skillTblidx[2], rData.skillTblidx[3]);
}

void CMascotRepository::DeleteMascotBySlot(CHARACTERID charId, BYTE bySlotId)
{
	GetCharDB.Execute("DELETE FROM mascots WHERE char_id=%u AND slot_id=%u", charId, bySlotId);
}

void CMascotRepository::UpdateMascotSkill(BYTE bySlotId, DWORD skillTblidx, CHARACTERID charId, BYTE byMascotIndex)
{
	GetCharDB.Execute("UPDATE mascots SET skill_tblidx_%u=%u WHERE char_id=%u AND slot_id=%u", bySlotId, skillTblidx, charId, byMascotIndex);
}

void CMascotRepository::UpdateMascotFusion(DWORD nextMascotTblidx, DWORD dwMaxVP, CHARACTERID charId, BYTE byMascotIndex)
{
	GetCharDB.Execute("UPDATE mascots SET mascot_tblidx=%u, max_vp=%u, cur_exp=0 WHERE char_id=%u AND slot_id=%u", nextMascotTblidx, dwMaxVP, charId, byMascotIndex);
}

void CMascotRepository::UpdateMascotVpExp(DWORD curVP, DWORD curExp, CHARACTERID charId, BYTE bySlotId)
{
	GetCharDB.Execute("UPDATE mascots SET cur_vp=%u, cur_exp=%u WHERE char_id=%u AND slot_id=%u", curVP, curExp, charId, bySlotId);
}
