#include "stdafx.h"
#include "ItemRepository.h"
#include "../QueryServer.h"
#include "../PlayerCache.h"
#include "Utils.h"


smart_ptr<QueryResult> CItemRepository::GetMaxId()
{
	return GetCharDB.Query("SELECT MAX(id) FROM items");
}

smart_ptr<QueryResult> CItemRepository::GetById(ITEMID itemId)
{
	return GetCharDB.Query("SELECT * FROM items WHERE id=%I64u", itemId);
}

void CItemRepository::ReadItemData(Field* pFields, CHARACTERID charId, sITEM_DATA& rItemData)
{
	rItemData.itemId = pFields[0].GetUInt64();
	rItemData.itemNo = pFields[1].GetUInt32();
	rItemData.charId = charId;
	rItemData.byPlace = pFields[3].GetBYTE();
	rItemData.byPosition = pFields[4].GetBYTE();
	rItemData.byStackcount = pFields[5].GetBYTE();
	rItemData.byRank = pFields[6].GetBYTE();
	rItemData.byCurrentDurability = pFields[7].GetBYTE();
	rItemData.byGrade = pFields[8].GetBYTE();
	rItemData.bNeedToIdentify = pFields[9].GetBool();
	rItemData.byBattleAttribute = pFields[10].GetBYTE();
	NTL_SAFE_WCSCPY(rItemData.awchMaker, s2ws(pFields[11].GetString()).c_str());
	rItemData.sOptionSet.aOptionTblidx[0] = pFields[12].GetUInt32();
	rItemData.sOptionSet.aOptionTblidx[1] = pFields[13].GetUInt32();

	for (int i = 0; i < _countof(rItemData.sOptionSet.aRandomOption); i++)
	{
		rItemData.sOptionSet.aRandomOption[i].wOptionIndex = pFields[14 + i * 2].GetWORD();
		rItemData.sOptionSet.aRandomOption[i].optionValue = pFields[15 + i * 2].GetINT();
	}

	rItemData.nUseStartTime = (DBOTIME)pFields[30].GetDWORD();
	rItemData.nUseEndTime = (DBOTIME)pFields[31].GetDWORD();
	rItemData.byRestrictState = pFields[32].GetBYTE();
	rItemData.byDurationType = pFields[33].GetBYTE();
}

void CItemRepository::Insert(ITEMID id, sITEM_DATA& rItemData, CHARACTERID charId)
{
	GetCharDB.Execute("INSERT INTO items (id,tblidx,char_id,place,pos,count,`rank`,durability,grade,need_to_identify,battle_attribute,maker,option_tblidx,option_tblidx_2,option_random_id,option_random_val,option_random_id_2,option_random_val_2,option_random_id_3,option_random_val_3,option_random_id_4,option_random_val_4,option_random_id_5,option_random_val_5,option_random_id_6,option_random_val_6,option_random_id_7,option_random_val_7,option_random_id_8,option_random_val_8,use_start_time,use_end_time,restrict_state,duration_type)"
		"VALUES(%I64u, %u,%u,%u,%u,%u,%u,%u,%u,%u,%u,'%s',%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u)",
		id, rItemData.itemNo, charId, rItemData.byPlace, rItemData.byPosition, rItemData.byStackcount, rItemData.byRank, rItemData.byCurrentDurability, rItemData.byGrade, rItemData.bNeedToIdentify, rItemData.byBattleAttribute, GetCharDB.EscapeWideString(rItemData.awchMaker).c_str(),
		rItemData.sOptionSet.aOptionTblidx[0], rItemData.sOptionSet.aOptionTblidx[1],
		rItemData.sOptionSet.aRandomOption[0].wOptionIndex, rItemData.sOptionSet.aRandomOption[0].optionValue,
		rItemData.sOptionSet.aRandomOption[1].wOptionIndex, rItemData.sOptionSet.aRandomOption[1].optionValue,
		rItemData.sOptionSet.aRandomOption[2].wOptionIndex, rItemData.sOptionSet.aRandomOption[2].optionValue,
		rItemData.sOptionSet.aRandomOption[3].wOptionIndex, rItemData.sOptionSet.aRandomOption[3].optionValue,
		rItemData.sOptionSet.aRandomOption[4].wOptionIndex, rItemData.sOptionSet.aRandomOption[4].optionValue,
		rItemData.sOptionSet.aRandomOption[5].wOptionIndex, rItemData.sOptionSet.aRandomOption[5].optionValue,
		rItemData.sOptionSet.aRandomOption[6].wOptionIndex, rItemData.sOptionSet.aRandomOption[6].optionValue,
		rItemData.sOptionSet.aRandomOption[7].wOptionIndex, rItemData.sOptionSet.aRandomOption[7].optionValue,
		rItemData.nUseStartTime, rItemData.nUseEndTime, rItemData.byRestrictState, rItemData.byDurationType);
}

void CItemRepository::Insert(ITEMID id, sSHOP_BUY_INVEN& rData, CHARACTERID charID)
{
	GetCharDB.Execute("INSERT INTO items (id,tblidx,char_id,place,pos,count,`rank`,durability,grade,maker,option_tblidx,option_tblidx_2,option_random_id,option_random_val,option_random_id_2,option_random_val_2,option_random_id_3,option_random_val_3,option_random_id_4,option_random_val_4,option_random_id_5,option_random_val_5,option_random_id_6,option_random_val_6,option_random_id_7,option_random_val_7,option_random_id_8,option_random_val_8,use_start_time,use_end_time,restrict_state,duration_type)"
		"VALUES(%I64u, %u,%u,%u,%u,%u,%u,%u,%u,'%s',%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u)",
		id, rData.tblItem, charID, rData.byPlace, rData.byPos, rData.byStack, rData.byRank, rData.byCurrentDurability, rData.byGrade, GetCharDB.EscapeWideString(rData.awchMaker).c_str(),
		rData.sOptionSet.aOptionTblidx[0], rData.sOptionSet.aOptionTblidx[1],
		rData.sOptionSet.aRandomOption[0].wOptionIndex, rData.sOptionSet.aRandomOption[0].optionValue,
		rData.sOptionSet.aRandomOption[1].wOptionIndex, rData.sOptionSet.aRandomOption[1].optionValue,
		rData.sOptionSet.aRandomOption[2].wOptionIndex, rData.sOptionSet.aRandomOption[2].optionValue,
		rData.sOptionSet.aRandomOption[3].wOptionIndex, rData.sOptionSet.aRandomOption[3].optionValue,
		rData.sOptionSet.aRandomOption[4].wOptionIndex, rData.sOptionSet.aRandomOption[4].optionValue,
		rData.sOptionSet.aRandomOption[5].wOptionIndex, rData.sOptionSet.aRandomOption[5].optionValue,
		rData.sOptionSet.aRandomOption[6].wOptionIndex, rData.sOptionSet.aRandomOption[6].optionValue,
		rData.sOptionSet.aRandomOption[7].wOptionIndex, rData.sOptionSet.aRandomOption[7].optionValue,
		rData.nUseStartTime, rData.nUseEndTime, rData.byRestrictState, rData.byDurationType);
}

void CItemRepository::InsertBank(ITEMID id, CHARACTERID charID, TBLIDX itemTblidx, BYTE byPlace, BYTE byPos, BYTE byRank, BYTE byDurType, DBOTIME nUseStartTime, DBOTIME nUseEndTime)
{
	GetCharDB.Execute("INSERT INTO items (id,tblidx,char_id,place,pos,`rank`,use_start_time,use_end_time,duration_type) VALUES (%I64u, %u,%u,%u,%u,%u,%u,%u,%u)", id, itemTblidx, charID, byPlace, byPos, byRank, nUseStartTime, nUseEndTime, byDurType);
}

void CItemRepository::InsertGuildItem(ITEMID id, sITEM_DATA& rItemData, GUILDID guildId)
{
	GetCharDB.Execute("INSERT INTO items (id,tblidx,place,pos,count,`rank`,durability,grade,need_to_identify,battle_attribute,maker,option_tblidx,option_tblidx_2,option_random_id,option_random_val,option_random_id_2,option_random_val_2,option_random_id_3,option_random_val_3,option_random_id_4,option_random_val_4,option_random_id_5,option_random_val_5,option_random_id_6,option_random_val_6,option_random_id_7,option_random_val_7,option_random_id_8,option_random_val_8,use_start_time,use_end_time,restrict_state,duration_type,guild_id)"
		"VALUES(%I64u, %u,%u,%u,%u,%u,%u,%u,%u,%u,'%s',%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u)",
		id, rItemData.itemNo, rItemData.byPlace, rItemData.byPosition, rItemData.byStackcount, rItemData.byRank, rItemData.byCurrentDurability, rItemData.byGrade, rItemData.bNeedToIdentify, rItemData.byBattleAttribute, GetCharDB.EscapeWideString(rItemData.awchMaker).c_str(),
		rItemData.sOptionSet.aOptionTblidx[0], rItemData.sOptionSet.aOptionTblidx[1],
		rItemData.sOptionSet.aRandomOption[0].wOptionIndex, rItemData.sOptionSet.aRandomOption[0].optionValue,
		rItemData.sOptionSet.aRandomOption[1].wOptionIndex, rItemData.sOptionSet.aRandomOption[1].optionValue,
		rItemData.sOptionSet.aRandomOption[2].wOptionIndex, rItemData.sOptionSet.aRandomOption[2].optionValue,
		rItemData.sOptionSet.aRandomOption[3].wOptionIndex, rItemData.sOptionSet.aRandomOption[3].optionValue,
		rItemData.sOptionSet.aRandomOption[4].wOptionIndex, rItemData.sOptionSet.aRandomOption[4].optionValue,
		rItemData.sOptionSet.aRandomOption[5].wOptionIndex, rItemData.sOptionSet.aRandomOption[5].optionValue,
		rItemData.sOptionSet.aRandomOption[6].wOptionIndex, rItemData.sOptionSet.aRandomOption[6].optionValue,
		rItemData.sOptionSet.aRandomOption[7].wOptionIndex, rItemData.sOptionSet.aRandomOption[7].optionValue,
		rItemData.nUseStartTime, rItemData.nUseEndTime, rItemData.byRestrictState, rItemData.byDurationType, guildId);
}

void CItemRepository::InsertSharedBankItem(ITEMID id, sITEM_DATA& rItemData, ACCOUNTID accountId)
{
	GetCharDB.Execute("INSERT INTO items (id,tblidx,place,pos,count,`rank`,durability,grade,need_to_identify,battle_attribute,maker,option_tblidx,option_tblidx_2,option_random_id,option_random_val,option_random_id_2,option_random_val_2,option_random_id_3,option_random_val_3,option_random_id_4,option_random_val_4,option_random_id_5,option_random_val_5,option_random_id_6,option_random_val_6,option_random_id_7,option_random_val_7,option_random_id_8,option_random_val_8,use_start_time,use_end_time,restrict_state,duration_type,account_id)"
		"VALUES(%I64u, %u,%u,%u,%u,%u,%u,%u,%u,%u,'%s',%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u)",
		id, rItemData.itemNo, rItemData.byPlace, rItemData.byPosition, rItemData.byStackcount, rItemData.byRank, rItemData.byCurrentDurability, rItemData.byGrade, rItemData.bNeedToIdentify, rItemData.byBattleAttribute, GetCharDB.EscapeWideString(rItemData.awchMaker).c_str(),
		rItemData.sOptionSet.aOptionTblidx[0], rItemData.sOptionSet.aOptionTblidx[1],
		rItemData.sOptionSet.aRandomOption[0].wOptionIndex, rItemData.sOptionSet.aRandomOption[0].optionValue,
		rItemData.sOptionSet.aRandomOption[1].wOptionIndex, rItemData.sOptionSet.aRandomOption[1].optionValue,
		rItemData.sOptionSet.aRandomOption[2].wOptionIndex, rItemData.sOptionSet.aRandomOption[2].optionValue,
		rItemData.sOptionSet.aRandomOption[3].wOptionIndex, rItemData.sOptionSet.aRandomOption[3].optionValue,
		rItemData.sOptionSet.aRandomOption[4].wOptionIndex, rItemData.sOptionSet.aRandomOption[4].optionValue,
		rItemData.sOptionSet.aRandomOption[5].wOptionIndex, rItemData.sOptionSet.aRandomOption[5].optionValue,
		rItemData.sOptionSet.aRandomOption[6].wOptionIndex, rItemData.sOptionSet.aRandomOption[6].optionValue,
		rItemData.sOptionSet.aRandomOption[7].wOptionIndex, rItemData.sOptionSet.aRandomOption[7].optionValue,
		rItemData.nUseStartTime, rItemData.nUseEndTime, rItemData.byRestrictState, rItemData.byDurationType, accountId);
}

void CItemRepository::DeleteItemsByOwner(CHARACTERID charId)
{
	GetCharDB.Execute("DELETE FROM items WHERE char_id=%u", charId);
}

void CItemRepository::DeleteItemsCdByChar(CHARACTERID charId)
{
	GetCharDB.Execute("DELETE FROM items_cd WHERE char_id=%u", charId);
}

void CItemRepository::ClearItemCoolTimes(CHARACTERID charId)
{
	GetCharDB.Execute("DELETE FROM items_cd WHERE char_id = %u", charId);
}

void CItemRepository::InsertItemCd(CHARACTERID charId, BYTE byGroupIndex, DWORD dwInitial, DWORD dwRemaining)
{
	GetCharDB.Execute("INSERT INTO items_cd VALUES(%u, %u, %u, %u)", charId, byGroupIndex, dwInitial, dwRemaining);
}

void CItemRepository::UpdateBattleAttribute(ITEMID itemId, BYTE byBattleAttribute)
{
	GetCharDB.Execute("UPDATE items SET battle_attribute=%u WHERE id=%I64u", byBattleAttribute, itemId);
}

void CItemRepository::UpdateUseEndTime32(ITEMID itemId, DWORD useEndTime)
{
	GetCharDB.Execute("UPDATE items SET use_end_time=%u WHERE id=%I64u", useEndTime, itemId);
}

void CItemRepository::UpdateUseEndTime64(ITEMID itemId, DBOTIME useEndTime)
{
	GetCharDB.Execute("UPDATE items SET use_end_time=%I64u WHERE id=%I64u", useEndTime, itemId);
}

void CItemRepository::UpdateBeadOptions(WORD option7Idx, INT option7Val, WORD option8Idx, INT option8Val, DBOTIME useStartTime, DBOTIME useEndTime, BYTE byRestrictState, BYTE byDurationType, ITEMID itemId)
{
	GetCharDB.Execute("UPDATE items SET option_random_id_7=%u, option_random_val_7=%i, option_random_id_8=%u, option_random_val_8=%i, use_start_time=%I64u, use_end_time=%I64u, restrict_state=%u, duration_type=%u WHERE id=%I64u",
		option7Idx, option7Val, option8Idx, option8Val,
		useStartTime, useEndTime, byRestrictState, byDurationType, itemId);
}

void CItemRepository::ClearBeadOptions(WORD invalidIdx1, WORD invalidIdx2, BYTE byRestrictState, BYTE byDurationType, ITEMID itemId)
{
	GetCharDB.Execute("UPDATE items SET option_random_id_7=%u, option_random_val_7=0, option_random_id_8=%u, option_random_val_8=0, use_start_time=0, use_end_time=0, restrict_state=%u, duration_type=%u WHERE id=%I64u",
		invalidIdx1, invalidIdx2, byRestrictState, byDurationType, itemId);
}

void CItemRepository::UpdateUseTimeRange(ITEMID itemId, DBOTIME startTime, DBOTIME endTime)
{
	GetCharDB.Execute("UPDATE items SET use_start_time=%I64u,use_end_time=%I64u WHERE id=%I64u", startTime, endTime, itemId);
}

void CItemRepository::InsertSharedBankItemMinimal(ITEMID id, TBLIDX itemNo, BYTE byPlace, BYTE byPos, BYTE byRank, DBOTIME useStartTime, DBOTIME useEndTime, BYTE byDurationType, ACCOUNTID accountId)
{
	GetCharDB.Execute("INSERT INTO items (id,tblidx,place,pos,`rank`,use_start_time,use_end_time,duration_type,account_id)"
		"VALUES(%I64u, %u, %u, %u, %u, %I64u, %I64u, %u, %u)",
		id, itemNo, byPlace, byPos, byRank, useStartTime, useEndTime, byDurationType, accountId);
}

void CItemRepository::UpdateOptionSet(TBLIDX opt1, TBLIDX opt2, WORD randId1, INT randVal1, WORD randId2, INT randVal2, WORD randId3, INT randVal3, WORD randId4, INT randVal4, ITEMID itemId)
{
	GetCharDB.Execute("UPDATE items SET option_tblidx=%u,option_tblidx_2=%u,option_random_id=%u,option_random_val=%u,option_random_id_2=%u,option_random_val_2=%u,option_random_id_3=%u,option_random_val_3=%u,option_random_id_4=%u,option_random_val_4=%u WHERE id=%I64u",
		opt1, opt2, randId1, randVal1, randId2, randVal2, randId3, randVal3, randId4, randVal4, itemId);
}

void CItemRepository::UpdateGrade(ITEMID itemId, BYTE byGrade)
{
	GetCharDB.Execute("UPDATE items SET grade=%u WHERE id=%I64u", byGrade, itemId);
}

void CItemRepository::UpdateRestrictState(ITEMID itemId, BYTE byRestrictState)
{
	GetCharDB.Execute("UPDATE items SET restrict_state=%u WHERE id=%I64u", byRestrictState, itemId);
}

void CItemRepository::UpdateGradeAndDuration(BYTE byGrade, DWORD nUseStartTime, DWORD nUseEndTime, BYTE byRestrictState, BYTE byDurationType, ITEMID itemId)
{
	GetCharDB.Execute("UPDATE items SET grade=%u, use_start_time=%u, use_end_time=%u, restrict_state=%u, duration_type=%u WHERE id=%I64u", byGrade, nUseStartTime, nUseEndTime, byRestrictState, byDurationType, itemId);
}

void CItemRepository::ResetGradeAndDuration(BYTE byRestrictState, ITEMID itemId)
{
	GetCharDB.Execute("UPDATE items SET grade=0, use_start_time=0, use_end_time=0, restrict_state=%u, duration_type=0 WHERE id=%I64u", byRestrictState, itemId);
}

void CItemRepository::DeleteById(ITEMID itemId)
{
	GetCharDB.Execute("DELETE FROM items WHERE id=%I64u", itemId);
}

void CItemRepository::UpdateCount(ITEMID itemId, BYTE byCount)
{
	GetCharDB.Execute("UPDATE items SET count=%u WHERE id=%I64u", byCount, itemId);
}

void CItemRepository::ClearOwner(ITEMID itemId)
{
	GetCharDB.Execute("UPDATE items SET char_id=0 WHERE id=%I64u", itemId);
}

void CItemRepository::UpdatePlace(ITEMID itemId, BYTE byPlace, BYTE byPos)
{
	GetCharDB.Execute("UPDATE items SET place=%u, pos=%u WHERE id=%I64u", byPlace, byPos, itemId);
}

void CItemRepository::UpdatePlaceWithRestrict(ITEMID itemId, BYTE byPlace, BYTE byPos, BYTE byRestrictState)
{
	GetCharDB.Execute("UPDATE items SET place=%u, pos=%u, restrict_state=%u WHERE id=%I64u", byPlace, byPos, byRestrictState, itemId);
}

void CItemRepository::MoveToPersonalBank(ITEMID itemId, CHARACTERID ownerId, BYTE byPlace, BYTE byPos)
{
	GetCharDB.Execute("UPDATE items SET char_id=%u, place=%u, pos=%u, account_id=0 WHERE id=%I64u", ownerId, byPlace, byPos, itemId);
}

void CItemRepository::MoveToSharedBank(ITEMID itemId, BYTE byPlace, BYTE byPos, ACCOUNTID accountId)
{
	GetCharDB.Execute("UPDATE items SET char_id=0, place=%u, pos=%u, account_id=%u WHERE id=%I64u", byPlace, byPos, accountId, itemId);
}

void CItemRepository::UpdateOwnerPlace(ITEMID itemId, CHARACTERID ownerId, BYTE byPlace, BYTE byPos)
{
	GetCharDB.Execute("UPDATE items SET char_id=%u, place=%u, pos=%u WHERE id=%I64u", ownerId, byPlace, byPos, itemId);
}

void CItemRepository::UpdateOwnerPlacePos(ITEMID itemId, CHARACTERID ownerId, BYTE byPlace, BYTE byPos)
{
	GetCharDB.Execute("UPDATE items SET char_id=%u,place=%u,pos=%u WHERE id=%I64u", ownerId, byPlace, byPos, itemId);
}

void CItemRepository::MoveToGuildBank(ITEMID itemId, BYTE byPlace, BYTE byPos, GUILDID guildId)
{
	GetCharDB.Execute("UPDATE items SET char_id=0, place=%u, pos=%u, guild_id=%u WHERE id=%I64u", byPlace, byPos, guildId, itemId);
}

void CItemRepository::MoveFromGuildBankToOwner(ITEMID itemId, CHARACTERID ownerId, BYTE byPlace, BYTE byPos)
{
	GetCharDB.Execute("UPDATE items SET char_id=%u, place=%u, pos=%u, guild_id=0 WHERE id=%I64u", ownerId, byPlace, byPos, itemId);
}

void CItemRepository::UpdateRankGrade(ITEMID itemId, BYTE byRank, BYTE byGrade)
{
	GetCharDB.Execute("UPDATE items SET `rank`=%u, grade=%u WHERE id=%I64u", byRank, byGrade, itemId);
}

void CItemRepository::UpdateDurability(ITEMID itemId, BYTE byDurability)
{
	GetCharDB.Execute("UPDATE items SET durability=%u WHERE id=%I64u", byDurability, itemId);
}

void CItemRepository::UpdateDurabilityByOwnerPlacePos(BYTE byDurability, CHARACTERID charId, BYTE byPlace, BYTE byPos)
{
	GetCharDB.Execute("UPDATE items SET durability=%u WHERE char_id=%u AND place=%u AND pos=%u", byDurability, charId, byPlace, byPos);
}

void CItemRepository::ClearNeedToIdentify(ITEMID itemId)
{
	GetCharDB.Execute("UPDATE items SET need_to_identify=false WHERE id=%I64u", itemId);
}

void CItemRepository::InsertSplitFromSource(ITEMID newItemId, BYTE byPlace, BYTE byPos, BYTE byCount, ITEMID sourceItemId)
{
	GetCharDB.Execute("INSERT INTO items (id,tblidx,char_id,place,pos,count,`rank`,maker,restrict_state) SELECT %I64u,tblidx,char_id,%u,%u,%u,`rank`,maker,restrict_state FROM items WHERE id=%I64u",
		newItemId, byPlace, byPos, byCount, sourceItemId);
}

void CItemRepository::LoadBankDataAsync(CPlayerCache* pCache, CAccountCache* pAccount, bool bAccountBankAlreadyLoaded, HOBJECT handle, HOBJECT npcHandle, CHARACTERID charId, ACCOUNTID accountId)
{
	SQLCallbackBase* pCallBack = new SQLClassCallbackP4<CPlayerCache, CAccountCache*, bool, HOBJECT, HOBJECT>(pCache, &CPlayerCache::OnLoadBank, pAccount, bAccountBankAlreadyLoaded, handle, npcHandle);
	AsyncQuery * q = new AsyncQuery(pCallBack);
	q->AddQuery("SELECT * FROM items WHERE char_id=%u AND (place >= 7 AND place <=10) ORDER BY place ASC LIMIT 68", charId); // 7 = CONTAINER_TYPE_BANKSLOT
	if (!bAccountBankAlreadyLoaded)
		q->AddQuery("SELECT * FROM items WHERE account_id=%u ORDER BY place ASC LIMIT 68", accountId);
	GetCharDB.QueueAsyncQuery(q);
}
