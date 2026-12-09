/*****************************************************************************
* File			: DboPacketHandler_GUChipFusion.cpp
* Abstract		: chip fusion packets of the scouter merchants
*****************************************************************************/

#include "precomp_dboclient.h"
#include "DboPacketHandler.h"

// shared
#include "ChipFusionPolicy.h"

// dbo
#include "AlarmManager.h"
#include "ChipFusionGui.h"


void PacketHandler_GUChipFusionInfoNfy(void* pPacket)
{
	// the server has Chip Fusion on: the scouter merchants show the menu entry
	sGU_CHIP_FUSION_INFO_NFY* pInfo = (sGU_CHIP_FUSION_INFO_NFY*)pPacket;

	chip_fusion_policy::Config cfg;
	cfg.bEnabled = true;
	cfg.firstChip = pInfo->firstChip;
	cfg.familyCount = pInfo->byFamilyCount;
	cfg.levelCount = pInfo->byLevelCount;
	cfg.nSuccessPercent = pInfo->bySuccessPercent;
	cfg.nFailConsumes = pInfo->byFailConsumes;
	cfg.bRequireSameFamily = pInfo->bRequireSameFamily;
	for (unsigned i = 0; i <= chip_fusion_policy::MAX_LEVELS; ++i)
		cfg.adwCost[i] = pInfo->adwCost[i];
	chip_fusion_policy::Cfg() = chip_fusion_policy::Sanitize(cfg);
}

void PacketHandler_GUChipFusionRes(void* pPacket)
{
	// consumed chips, the new chip and the zeni arrive through the normal item and zeni packets
	sGU_CHIP_FUSION_RES* pRes = (sGU_CHIP_FUSION_RES*)pPacket;
	CChipFusionGui* pGui = CChipFusionGui::GetInstance();
	if (pGui && pGui->IsShow())
	{
		pGui->OnResult(pRes);
		return;
	}

	WCHAR message[192];
	swprintf_s(message, 192, L"%s", chip_fusion_policy::ReasonText(pRes->byReason));
	GetAlarmManager()->AlarmMessage(message);
}
