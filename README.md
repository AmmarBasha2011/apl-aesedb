Last updated: 2026-12-06

# مكتبة aesedb للغة APL

مكتبة aesedb للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aesedb`.

## التثبيت

```
عمار مكتبة تحميل aesedb
```

أو من داخل مشروعك:

```apl
استورد aesedb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aesedb`، فلازم تكون متسطبة:

```
pip install aesedb
```

## الكلمات اللي بتضيفها

**178 عنصراً عربياً** (الدوال: 155، الثوابت: 23).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ايسيدب_ستروكتوريس_باج_ESENT_PAGE` | `aesedb.structures.page.ESENT_PAGE` | دالة |
| `ايسيدب_ستروكتوريس_باج_ESENT_PAGE_اقرأ` | `aesedb.structures.page.ESENT_PAGE.read` | دالة |
| `ايسيدب_ستروكتوريس_باج_ESENT_PAGE_برينت_أعلام` | `aesedb.structures.page.ESENT_PAGE.printFlags` | دالة |
| `ايسيدب_ستروكتوريس_باج_ESENT_PAGE_جلب_تاج` | `aesedb.structures.page.ESENT_PAGE.get_tag` | دالة |
| `ايسيدب_ستروكتوريس_باج_ESENT_PAGE_فرّغ` | `aesedb.structures.page.ESENT_PAGE.dump` | دالة |
| `ايسيدب_ستروكتوريس_باج_باجيفلاجس` | `aesedb.structures.page.PAGEFLAGS` | دالة |
| `ايسيدب_ستروكتوريس_باج_ويلكنونباجينو` | `aesedb.structures.page.WELLKNOWNPAGENO` | دالة |
| `ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_2003_SP0` | `aesedb.structures.pageheader.ESENT_PAGE_HEADER_2003_SP0` | دالة |
| `ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_2003_SP0_فروم_بايتات` | `aesedb.structures.pageheader.ESENT_PAGE_HEADER_2003_SP0.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_2003_SP0_فروم_بوفير` | `aesedb.structures.pageheader.ESENT_PAGE_HEADER_2003_SP0.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_620_0_ب` | `aesedb.structures.pageheader.ESENT_PAGE_HEADER_620_0b` | دالة |
| `ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_620_0_ب_فروم_بايتات` | `aesedb.structures.pageheader.ESENT_PAGE_HEADER_620_0b.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_620_0_ب_فروم_بوفير` | `aesedb.structures.pageheader.ESENT_PAGE_HEADER_620_0b.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_WIN7` | `aesedb.structures.pageheader.ESENT_PAGE_HEADER_WIN7` | دالة |
| `ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_WIN7_EXT` | `aesedb.structures.pageheader.ESENT_PAGE_HEADER_WIN7_EXT` | دالة |
| `ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_WIN7_EXT_فروم_بايتات` | `aesedb.structures.pageheader.ESENT_PAGE_HEADER_WIN7_EXT.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_WIN7_EXT_فروم_بوفير` | `aesedb.structures.pageheader.ESENT_PAGE_HEADER_WIN7_EXT.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_WIN7_فروم_بايتات` | `aesedb.structures.pageheader.ESENT_PAGE_HEADER_WIN7.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_WIN7_فروم_بوفير` | `aesedb.structures.pageheader.ESENT_PAGE_HEADER_WIN7.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_باجيهيدير_ريدهيدير` | `aesedb.structures.pageheader.readheader` | دالة |
| `ايسيدب_ستروكتوريس_برانتشهيدير_ESENT_برانتش_هيدير` | `aesedb.structures.branchheader.ESENT_BRANCH_HEADER` | دالة |
| `ايسيدب_ستروكتوريس_برانتشهيدير_ESENT_برانتش_هيدير_فروم_بايتات` | `aesedb.structures.branchheader.ESENT_BRANCH_HEADER.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_برانتشهيدير_ESENT_برانتش_هيدير_فروم_بوفير` | `aesedb.structures.branchheader.ESENT_BRANCH_HEADER.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_برانتشينتري_ESENT_TAGS` | `aesedb.structures.branchentry.ESENT_TAGS` | دالة |
| `ايسيدب_ستروكتوريس_برانتشينتري_ESENT_برانتش_ENTRY` | `aesedb.structures.branchentry.ESENT_BRANCH_ENTRY` | دالة |
| `ايسيدب_ستروكتوريس_برانتشينتري_ESENT_برانتش_ENTRY_فروم_بايتات` | `aesedb.structures.branchentry.ESENT_BRANCH_ENTRY.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_برانتشينتري_ESENT_برانتش_ENTRY_فروم_بوفير` | `aesedb.structures.branchentry.ESENT_BRANCH_ENTRY.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_برانتشينتري_ESENT_برانتش_ENTRY_كومون` | `aesedb.structures.branchentry.ESENT_BRANCH_ENTRY_COMMON` | دالة |
| `ايسيدب_ستروكتوريس_برانتشينتري_ESENT_برانتش_ENTRY_كومون_فروم_بايتات` | `aesedb.structures.branchentry.ESENT_BRANCH_ENTRY_COMMON.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_برانتشينتري_ESENT_برانتش_ENTRY_كومون_فروم_بوفير` | `aesedb.structures.branchentry.ESENT_BRANCH_ENTRY_COMMON.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_برانتشينتري_ريدبرانتشينتري` | `aesedb.structures.branchentry.readbranchentry` | دالة |
| `ايسيدب_ستروكتوريس_جيتسيجناتور_ESENT_JET_سيجناتور` | `aesedb.structures.jetsignature.ESENT_JET_SIGNATURE` | دالة |
| `ايسيدب_ستروكتوريس_جيتسيجناتور_ESENT_JET_سيجناتور_فروم_بايتات` | `aesedb.structures.jetsignature.ESENT_JET_SIGNATURE.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_جيتسيجناتور_ESENT_JET_سيجناتور_فروم_بوفير` | `aesedb.structures.jetsignature.ESENT_JET_SIGNATURE.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_داتاديفينيتيونهيدير_ESENT_DATA_ديفينيتيون_هيدير` | `aesedb.structures.datadefinitionheader.ESENT_DATA_DEFINITION_HEADER` | دالة |
| `ايسيدب_ستروكتوريس_داتاديفينيتيونهيدير_ESENT_DATA_ديفينيتيون_هيدير_فروم_بايتات` | `aesedb.structures.datadefinitionheader.ESENT_DATA_DEFINITION_HEADER.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_داتاديفينيتيونهيدير_ESENT_DATA_ديفينيتيون_هيدير_فروم_بوفير` | `aesedb.structures.datadefinitionheader.ESENT_DATA_DEFINITION_HEADER.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_روثيدير_ESENT_ROOT_هيدير` | `aesedb.structures.rootheader.ESENT_ROOT_HEADER` | دالة |
| `ايسيدب_ستروكتوريس_روثيدير_ESENT_ROOT_هيدير_فروم_بايتات` | `aesedb.structures.rootheader.ESENT_ROOT_HEADER.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_روثيدير_ESENT_ROOT_هيدير_فروم_بوفير` | `aesedb.structures.rootheader.ESENT_ROOT_HEADER.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_سباسيترينتري_ESENT_SPACE_TREE_ENTRY` | `aesedb.structures.spacetreeentry.ESENT_SPACE_TREE_ENTRY` | دالة |
| `ايسيدب_ستروكتوريس_سباسيترينتري_ESENT_SPACE_TREE_ENTRY_فروم_بايتات` | `aesedb.structures.spacetreeentry.ESENT_SPACE_TREE_ENTRY.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_سباسيترينتري_ESENT_SPACE_TREE_ENTRY_فروم_بوفير` | `aesedb.structures.spacetreeentry.ESENT_SPACE_TREE_ENTRY.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_سباسيتريهيدير_ESENT_SPACE_TREE_هيدير` | `aesedb.structures.spacetreeheader.ESENT_SPACE_TREE_HEADER` | دالة |
| `ايسيدب_ستروكتوريس_سباسيتريهيدير_ESENT_SPACE_TREE_هيدير_فروم_بايتات` | `aesedb.structures.spacetreeheader.ESENT_SPACE_TREE_HEADER.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_سباسيتريهيدير_ESENT_SPACE_TREE_هيدير_فروم_بوفير` | `aesedb.structures.spacetreeheader.ESENT_SPACE_TREE_HEADER.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_COL` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_COL` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_COL_فروم_بايتات` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_COL.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_COL_فروم_بوفير` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_COL.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_INDEX` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_INDEX` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_INDEX_فروم_بايتات` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_INDEX.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_INDEX_فروم_بوفير` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_INDEX.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_LV` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_LV` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_LV_فروم_بايتات` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_LV.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_LV_فروم_بوفير` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_LV.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_OTHER` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_OTHER` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_OTHER_فروم_بايتات` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_OTHER.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_OTHER_فروم_بوفير` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_OTHER.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_TABLE` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_TABLE` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_TABLE_فروم_بايتات` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_TABLE.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_TABLE_فروم_بوفير` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_TABLE.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_فروم_بايتات` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_فروم_بوفير` | `aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_كاتالوج_TYPE` | `aesedb.structures.catalogdatadefentry.CATALOG_TYPE` | دالة |
| `ايسيدب_ستروكتوريس_ليفهيدير_ESENT_LEAF_هيدير` | `aesedb.structures.leafheader.ESENT_LEAF_HEADER` | دالة |
| `ايسيدب_ستروكتوريس_ليفهيدير_ESENT_LEAF_هيدير_فروم_بايتات` | `aesedb.structures.leafheader.ESENT_LEAF_HEADER.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_ليفهيدير_ESENT_LEAF_هيدير_فروم_بوفير` | `aesedb.structures.leafheader.ESENT_LEAF_HEADER.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_ليفينتري_ESENT_LEAF_ENTRY` | `aesedb.structures.leafentry.ESENT_LEAF_ENTRY` | دالة |
| `ايسيدب_ستروكتوريس_ليفينتري_ESENT_LEAF_ENTRY_فروم_بايتات` | `aesedb.structures.leafentry.ESENT_LEAF_ENTRY.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_ليفينتري_ESENT_LEAF_ENTRY_فروم_بوفير` | `aesedb.structures.leafentry.ESENT_LEAF_ENTRY.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_ليفينتري_ESENT_LEAF_ENTRY_كومون` | `aesedb.structures.leafentry.ESENT_LEAF_ENTRY_COMMON` | دالة |
| `ايسيدب_ستروكتوريس_ليفينتري_ESENT_LEAF_ENTRY_كومون_فروم_بايتات` | `aesedb.structures.leafentry.ESENT_LEAF_ENTRY_COMMON.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_ليفينتري_ESENT_LEAF_ENTRY_كومون_فروم_بوفير` | `aesedb.structures.leafentry.ESENT_LEAF_ENTRY_COMMON.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_ليفينتري_ريدليفينتري` | `aesedb.structures.leafentry.readleafentry` | دالة |
| `ايسيدب_ستروكتوريس_هيدير_ESENT_DB_هيدير` | `aesedb.structures.header.ESENT_DB_HEADER` | دالة |
| `ايسيدب_ستروكتوريس_هيدير_ESENT_DB_هيدير_فروم_بايتات` | `aesedb.structures.header.ESENT_DB_HEADER.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_هيدير_ESENT_DB_هيدير_فروم_بوفير` | `aesedb.structures.header.ESENT_DB_HEADER.from_buffer` | دالة |
| `ايسيدب_ستروكتوريس_ينديكسينتري_ESENT_INDEX_ENTRY` | `aesedb.structures.indexentry.ESENT_INDEX_ENTRY` | دالة |
| `ايسيدب_ستروكتوريس_ينديكسينتري_ESENT_INDEX_ENTRY_فروم_بايتات` | `aesedb.structures.indexentry.ESENT_INDEX_ENTRY.from_bytes` | دالة |
| `ايسيدب_ستروكتوريس_ينديكسينتري_ESENT_INDEX_ENTRY_فروم_بوفير` | `aesedb.structures.indexentry.ESENT_INDEX_ENTRY.from_buffer` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_بيك_PEK_KEY` | `aesedb.security.structures.pek.PEK_KEY` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_بيك_PEK_KEY_فروم_بايتات` | `aesedb.security.structures.pek.PEK_KEY.from_bytes` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_بيك_PEK_KEY_فروم_بوفير` | `aesedb.security.structures.pek.PEK_KEY.from_buffer` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_بيك_بيكليست_ENC` | `aesedb.security.structures.pek.PEKLIST_ENC` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_بيك_بيكليست_ENC_فروم_بايتات` | `aesedb.security.structures.pek.PEKLIST_ENC.from_bytes` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_بيك_بيكليست_ENC_فروم_بوفير` | `aesedb.security.structures.pek.PEKLIST_ENC.from_buffer` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_بيك_بيكليست_PLAIN` | `aesedb.security.structures.pek.PEKLIST_PLAIN` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_بيك_بيكليست_PLAIN_فروم_بايتات` | `aesedb.security.structures.pek.PEKLIST_PLAIN.from_bytes` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_بيك_بيكليست_PLAIN_فروم_بوفير` | `aesedb.security.structures.pek.PEKLIST_PLAIN.from_buffer` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_سيد_SAMR_RPC_SID` | `aesedb.security.structures.sid.SAMR_RPC_SID` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_سيد_SAMR_RPC_SID_فروم_بايتات` | `aesedb.security.structures.sid.SAMR_RPC_SID.from_bytes` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_سيد_SAMR_RPC_SID_فروم_بوفير` | `aesedb.security.structures.sid.SAMR_RPC_SID.from_buffer` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_سيد_SAMR_RPC_SID_يدينتيفير_اوثوريتي` | `aesedb.security.structures.sid.SAMR_RPC_SID_IDENTIFIER_AUTHORITY` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_سيد_SAMR_RPC_SID_يدينتيفير_اوثوريتي_فروم_بايتات` | `aesedb.security.structures.sid.SAMR_RPC_SID_IDENTIFIER_AUTHORITY.from_bytes` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_سيد_SAMR_RPC_SID_يدينتيفير_اوثوريتي_فروم_بوفير` | `aesedb.security.structures.sid.SAMR_RPC_SID_IDENTIFIER_AUTHORITY.from_buffer` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_BLOB` | `aesedb.security.structures.crypted.CRYPTED_BLOB` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_BLOB_فروم_بايتات` | `aesedb.security.structures.crypted.CRYPTED_BLOB.from_bytes` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_BLOB_فروم_بوفير` | `aesedb.security.structures.crypted.CRYPTED_BLOB.from_buffer` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_HASH` | `aesedb.security.structures.crypted.CRYPTED_HASH` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_HASH_فروم_بايتات` | `aesedb.security.structures.crypted.CRYPTED_HASH.from_bytes` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_HASH_فروم_بوفير` | `aesedb.security.structures.crypted.CRYPTED_HASH.from_buffer` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_هاشو16` | `aesedb.security.structures.crypted.CRYPTED_HASHW16` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_هاشو16_فروم_بايتات` | `aesedb.security.structures.crypted.CRYPTED_HASHW16.from_bytes` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_هاشو16_فروم_بوفير` | `aesedb.security.structures.crypted.CRYPTED_HASHW16.from_buffer` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_هيستوري` | `aesedb.security.structures.crypted.CRYPTED_HISTORY` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_هيستوري_فروم_بايتات` | `aesedb.security.structures.crypted.CRYPTED_HISTORY.from_bytes` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_هيستوري_فروم_بوفير` | `aesedb.security.structures.crypted.CRYPTED_HISTORY.from_buffer` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كيربسيكريت_KERB_KEY_DATA_NEW` | `aesedb.security.structures.kerbsecret.KERB_KEY_DATA_NEW` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كيربسيكريت_KERB_KEY_DATA_NEW_فروم_بايتات` | `aesedb.security.structures.kerbsecret.KERB_KEY_DATA_NEW.from_bytes` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كيربسيكريت_KERB_KEY_DATA_NEW_فروم_بوفير` | `aesedb.security.structures.kerbsecret.KERB_KEY_DATA_NEW.from_buffer` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كيربسيكريت_KERB_ستوريد_كريدينتيال_NEW` | `aesedb.security.structures.kerbsecret.KERB_STORED_CREDENTIAL_NEW` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كيربسيكريت_KERB_ستوريد_كريدينتيال_NEW_فروم_بايتات` | `aesedb.security.structures.kerbsecret.KERB_STORED_CREDENTIAL_NEW.from_bytes` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_كيربسيكريت_KERB_ستوريد_كريدينتيال_NEW_فروم_بوفير` | `aesedb.security.structures.kerbsecret.KERB_STORED_CREDENTIAL_NEW.from_buffer` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_وسيربروبس_USER_بروبيرتي` | `aesedb.security.structures.userprops.USER_PROPERTY` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_وسيربروبس_USER_بروبيرتي_فروم_بايتات` | `aesedb.security.structures.userprops.USER_PROPERTY.from_bytes` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_وسيربروبس_USER_بروبيرتي_فروم_بوفير` | `aesedb.security.structures.userprops.USER_PROPERTY.from_buffer` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_وسيربروبس_USER_بروبيرتيس` | `aesedb.security.structures.userprops.USER_PROPERTIES` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_وسيربروبس_USER_بروبيرتيس_فروم_بايتات` | `aesedb.security.structures.userprops.USER_PROPERTIES.from_bytes` | دالة |
| `ايسيدب_سيكوريتي_ستروكتوريس_وسيربروبس_USER_بروبيرتيس_فروم_بوفير` | `aesedb.security.structures.userprops.USER_PROPERTIES.from_buffer` | دالة |
| `ايسيدب_سيكوريتي_كومون_وسيرسيكريت_وسير_سيكريتس` | `aesedb.security.common.usersecret.UserSecrets` | دالة |
| `ايسيدب_سيكوريتي_كومون_وسيرسيكريت_وسير_سيكريتس_إلى_قاموس` | `aesedb.security.common.usersecret.UserSecrets.to_dict` | دالة |
| `ايسيدب_سيكوريتي_كونستانتس_سيكريت_TYPE` | `aesedb.security.constants.SECRET_TYPE` | دالة |
| `ايسيدب_سيكوريتي_نتدس_NTDS` | `aesedb.security.ntds.NTDS` | دالة |
| `ايسيدب_سيكوريتي_نتدس_NTDS_افتح_دب_تابل` | `aesedb.security.ntds.NTDS.open_db_table` | دالة |
| `ايسيدب_سيكوريتي_نتدس_NTDS_جلب_بيك` | `aesedb.security.ntds.NTDS.get_pek` | دالة |
| `ايسيدب_سيكوريتي_نتدس_NTDS_ريسولف_ريكورد_ناميس` | `aesedb.security.ntds.NTDS.resolve_record_names` | دالة |
| `ايسيدب_سيكوريتي_نتدس_NTDS_فرّغ_سيكريتس` | `aesedb.security.ntds.NTDS.dump_secrets` | دالة |
| `ايسيدب_وتيلس_افيل_A_ملف` | `aesedb.utils.afile.AFile` | دالة |
| `ايسيدب_وتيلس_افيل_A_ملف_أغلق` | `aesedb.utils.afile.AFile.close` | دالة |
| `ايسيدب_وتيلس_افيل_A_ملف_ابحث` | `aesedb.utils.afile.AFile.seek` | دالة |
| `ايسيدب_وتيلس_افيل_A_ملف_اقرأ` | `aesedb.utils.afile.AFile.read` | دالة |
| `ايسيدب_وتيلس_افيل_A_ملف_تيل` | `aesedb.utils.afile.AFile.tell` | دالة |
| `ايسيدب_وتيلس_سيستيمهيف_سيستيم` | `aesedb.utils.systemhive.SYSTEM` | دالة |
| `ايسيدب_وتيلس_سيستيمهيف_سيستيم_إلى_قاموس` | `aesedb.utils.systemhive.SYSTEM.to_dict` | دالة |
| `ايسيدب_وتيلس_سيستيمهيف_سيستيم_جلب_بوتكي` | `aesedb.utils.systemhive.SYSTEM.get_bootkey` | دالة |
| `ايسيدب_وتيلس_سيستيمهيف_سيستيم_جلب_سيرفيك_وسير` | `aesedb.utils.systemhive.SYSTEM.get_service_user` | دالة |
| `ايسيدب_وتيلس_سيستيمهيف_سيستيم_جلب_سيكريتس` | `aesedb.utils.systemhive.SYSTEM.get_secrets` | دالة |
| `ايسيدب_وتيلس_سيستيمهيف_سيستيم_جلب_كورينتكونترول` | `aesedb.utils.systemhive.SYSTEM.get_currentcontrol` | دالة |
| `ايسيدب_وتيلس_هيكسدومب_هيكسدومب` | `aesedb.utils.hexdump.hexdump` | دالة |
| `ايسيدب_يسينتدب_ESENT_DB` | `aesedb.eesentdb.ESENT_DB` | دالة |
| `ايسيدب_يسينتدب_ESENT_DB_افتح_تابل` | `aesedb.eesentdb.ESENT_DB.open_table` | دالة |
| `ايسيدب_يسينتدب_ESENT_DB_بارس` | `aesedb.eesentdb.ESENT_DB.parse` | دالة |
| `ايسيدب_يسينتدب_ESENT_DB_بارس_باج` | `aesedb.eesentdb.ESENT_DB.parse_page` | دالة |
| `ايسيدب_يسينتدب_ESENT_DB_بارس_كاتالوج` | `aesedb.eesentdb.ESENT_DB.parse_catalog` | دالة |
| `ايسيدب_يسينتدب_ESENT_DB_جلب_التالي_رو` | `aesedb.eesentdb.ESENT_DB.get_next_row` | دالة |
| `ايسيدب_يسينتدب_ESENT_DB_جلب_باج` | `aesedb.eesentdb.ESENT_DB.get_page` | دالة |
| `ايسيدب_يسينتدب_ESENT_DB_جلب_روكنت` | `aesedb.eesentdb.ESENT_DB.get_rowcnt` | دالة |
| `ايسيدب_يسينتدب_تاجيد_DATA_TYPE` | `aesedb.eesentdb.TAGGED_DATA_TYPE` | دالة |
| `ايسيدب_يكسامبليس_نتدسبارس_NTDS_بارسير_كونسول` | `aesedb.examples.ntdsparse.NTDSParserConsole` | دالة |
| `ايسيدب_يكسامبليس_نتدسبارس_NTDS_بارسير_كونسول_جلب_إجمالي_روس` | `aesedb.examples.ntdsparse.NTDSParserConsole.get_total_rows` | دالة |
| `ايسيدب_يكسامبليس_نتدسبارس_NTDS_بارسير_كونسول_جلب_سيكريتس` | `aesedb.examples.ntdsparse.NTDSParserConsole.get_secrets` | دالة |
| `ايسيدب_يكسامبليس_نتدسبارس_امين` | `aesedb.examples.ntdsparse.amain` | دالة |
| `ايسيدب_يكسامبليس_نتدسبارس_فلوش_بوفير` | `aesedb.examples.ntdsparse.flush_buffer` | دالة |
| `ايسيدب_يكسامبليس_نتدسبارس_مين` | `aesedb.examples.ntdsparse.main` | دالة |
| `ايسيدب_ستروكتوريس_باج_باجيفلاجس_EMPTY` | `aesedb.structures.page.PAGEFLAGS.EMPTY` | ثابت |
| `ايسيدب_ستروكتوريس_باج_باجيفلاجس_INDEX` | `aesedb.structures.page.PAGEFLAGS.INDEX` | ثابت |
| `ايسيدب_ستروكتوريس_باج_باجيفلاجس_LEAF` | `aesedb.structures.page.PAGEFLAGS.LEAF` | ثابت |
| `ايسيدب_ستروكتوريس_باج_باجيفلاجس_LONG_VALUE` | `aesedb.structures.page.PAGEFLAGS.LONG_VALUE` | ثابت |
| `ايسيدب_ستروكتوريس_باج_باجيفلاجس_NEW_تشيكسوم` | `aesedb.structures.page.PAGEFLAGS.NEW_CHECKSUM` | ثابت |
| `ايسيدب_ستروكتوريس_باج_باجيفلاجس_NEW_فورمات` | `aesedb.structures.page.PAGEFLAGS.NEW_FORMAT` | ثابت |
| `ايسيدب_ستروكتوريس_باج_باجيفلاجس_ROOT` | `aesedb.structures.page.PAGEFLAGS.ROOT` | ثابت |
| `ايسيدب_ستروكتوريس_باج_باجيفلاجس_SPACE_TREE` | `aesedb.structures.page.PAGEFLAGS.SPACE_TREE` | ثابت |
| `ايسيدب_ستروكتوريس_باج_باجيفلاجس_بارينت` | `aesedb.structures.page.PAGEFLAGS.PARENT` | ثابت |
| `ايسيدب_ستروكتوريس_برانتشينتري_ESENT_TAGS_ديفونكت` | `aesedb.structures.branchentry.ESENT_TAGS.DEFUNCT` | ثابت |
| `ايسيدب_ستروكتوريس_برانتشينتري_ESENT_TAGS_كومون` | `aesedb.structures.branchentry.ESENT_TAGS.COMMON` | ثابت |
| `ايسيدب_ستروكتوريس_برانتشينتري_ESENT_TAGS_ونكنون` | `aesedb.structures.branchentry.ESENT_TAGS.UNKNOWN` | ثابت |
| `ايسيدب_سيكوريتي_كونستانتس_SAM_TRUST_اكاونت` | `aesedb.security.constants.SAM_TRUST_ACCOUNT` | ثابت |
| `ايسيدب_سيكوريتي_كونستانتس_SAM_ماتشين_اكاونت` | `aesedb.security.constants.SAM_MACHINE_ACCOUNT` | ثابت |
| `ايسيدب_سيكوريتي_كونستانتس_SAM_نورمال_USER_اكاونت` | `aesedb.security.constants.SAM_NORMAL_USER_ACCOUNT` | ثابت |
| `ايسيدب_يسينتدب_تاجيد_DATA_TYPE_MULTI_VALUE` | `aesedb.eesentdb.TAGGED_DATA_TYPE.MULTI_VALUE` | ثابت |
| `ايسيدب_يسينتدب_تاجيد_DATA_TYPE_WHO_KNOWS` | `aesedb.eesentdb.TAGGED_DATA_TYPE.WHO_KNOWS` | ثابت |
| `ايسيدب_يسينتدب_تاجيد_DATA_TYPE_ستوريد` | `aesedb.eesentdb.TAGGED_DATA_TYPE.STORED` | ثابت |
| `ايسيدب_يسينتدب_تاجيد_DATA_TYPE_فاريابل_SIZE` | `aesedb.eesentdb.TAGGED_DATA_TYPE.VARIABLE_SIZE` | ثابت |
| `ايسيدب_يسينتدب_تاجيد_DATA_TYPE_كومبريسيد` | `aesedb.eesentdb.TAGGED_DATA_TYPE.COMPRESSED` | ثابت |
| `ايسيدب_يسينتدب_كوديباج_ASCII` | `aesedb.eesentdb.CODEPAGE_ASCII` | ثابت |
| `ايسيدب_يسينتدب_كوديباج_ونيكود` | `aesedb.eesentdb.CODEPAGE_UNICODE` | ثابت |
| `ايسيدب_يسينتدب_كوديباج_ويستيرن` | `aesedb.eesentdb.CODEPAGE_WESTERN` | ثابت |
