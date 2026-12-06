"""مولّد تلقائياً — مكتبة aesedb لـ APL.

مكتبة aesedb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aesedb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AESEDB_FUNCS = {
    "ايسيدب_ستروكتوريس_باج_ESENT_PAGE": "aesedb.structures.page.ESENT_PAGE",
    "ايسيدب_ستروكتوريس_باج_ESENT_PAGE_اقرأ": "aesedb.structures.page.ESENT_PAGE.read",
    "ايسيدب_ستروكتوريس_باج_ESENT_PAGE_برينت_أعلام": "aesedb.structures.page.ESENT_PAGE.printFlags",
    "ايسيدب_ستروكتوريس_باج_ESENT_PAGE_جلب_تاج": "aesedb.structures.page.ESENT_PAGE.get_tag",
    "ايسيدب_ستروكتوريس_باج_ESENT_PAGE_فرّغ": "aesedb.structures.page.ESENT_PAGE.dump",
    "ايسيدب_ستروكتوريس_باج_باجيفلاجس": "aesedb.structures.page.PAGEFLAGS",
    "ايسيدب_ستروكتوريس_باج_ويلكنونباجينو": "aesedb.structures.page.WELLKNOWNPAGENO",
    "ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_2003_SP0": "aesedb.structures.pageheader.ESENT_PAGE_HEADER_2003_SP0",
    "ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_2003_SP0_فروم_بايتات": "aesedb.structures.pageheader.ESENT_PAGE_HEADER_2003_SP0.from_bytes",
    "ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_2003_SP0_فروم_بوفير": "aesedb.structures.pageheader.ESENT_PAGE_HEADER_2003_SP0.from_buffer",
    "ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_620_0_ب": "aesedb.structures.pageheader.ESENT_PAGE_HEADER_620_0b",
    "ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_620_0_ب_فروم_بايتات": "aesedb.structures.pageheader.ESENT_PAGE_HEADER_620_0b.from_bytes",
    "ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_620_0_ب_فروم_بوفير": "aesedb.structures.pageheader.ESENT_PAGE_HEADER_620_0b.from_buffer",
    "ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_WIN7": "aesedb.structures.pageheader.ESENT_PAGE_HEADER_WIN7",
    "ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_WIN7_EXT": "aesedb.structures.pageheader.ESENT_PAGE_HEADER_WIN7_EXT",
    "ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_WIN7_EXT_فروم_بايتات": "aesedb.structures.pageheader.ESENT_PAGE_HEADER_WIN7_EXT.from_bytes",
    "ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_WIN7_EXT_فروم_بوفير": "aesedb.structures.pageheader.ESENT_PAGE_HEADER_WIN7_EXT.from_buffer",
    "ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_WIN7_فروم_بايتات": "aesedb.structures.pageheader.ESENT_PAGE_HEADER_WIN7.from_bytes",
    "ايسيدب_ستروكتوريس_باجيهيدير_ESENT_PAGE_هيدير_WIN7_فروم_بوفير": "aesedb.structures.pageheader.ESENT_PAGE_HEADER_WIN7.from_buffer",
    "ايسيدب_ستروكتوريس_باجيهيدير_ريدهيدير": "aesedb.structures.pageheader.readheader",
    "ايسيدب_ستروكتوريس_برانتشهيدير_ESENT_برانتش_هيدير": "aesedb.structures.branchheader.ESENT_BRANCH_HEADER",
    "ايسيدب_ستروكتوريس_برانتشهيدير_ESENT_برانتش_هيدير_فروم_بايتات": "aesedb.structures.branchheader.ESENT_BRANCH_HEADER.from_bytes",
    "ايسيدب_ستروكتوريس_برانتشهيدير_ESENT_برانتش_هيدير_فروم_بوفير": "aesedb.structures.branchheader.ESENT_BRANCH_HEADER.from_buffer",
    "ايسيدب_ستروكتوريس_برانتشينتري_ESENT_TAGS": "aesedb.structures.branchentry.ESENT_TAGS",
    "ايسيدب_ستروكتوريس_برانتشينتري_ESENT_برانتش_ENTRY": "aesedb.structures.branchentry.ESENT_BRANCH_ENTRY",
    "ايسيدب_ستروكتوريس_برانتشينتري_ESENT_برانتش_ENTRY_فروم_بايتات": "aesedb.structures.branchentry.ESENT_BRANCH_ENTRY.from_bytes",
    "ايسيدب_ستروكتوريس_برانتشينتري_ESENT_برانتش_ENTRY_فروم_بوفير": "aesedb.structures.branchentry.ESENT_BRANCH_ENTRY.from_buffer",
    "ايسيدب_ستروكتوريس_برانتشينتري_ESENT_برانتش_ENTRY_كومون": "aesedb.structures.branchentry.ESENT_BRANCH_ENTRY_COMMON",
    "ايسيدب_ستروكتوريس_برانتشينتري_ESENT_برانتش_ENTRY_كومون_فروم_بايتات": "aesedb.structures.branchentry.ESENT_BRANCH_ENTRY_COMMON.from_bytes",
    "ايسيدب_ستروكتوريس_برانتشينتري_ESENT_برانتش_ENTRY_كومون_فروم_بوفير": "aesedb.structures.branchentry.ESENT_BRANCH_ENTRY_COMMON.from_buffer",
    "ايسيدب_ستروكتوريس_برانتشينتري_ريدبرانتشينتري": "aesedb.structures.branchentry.readbranchentry",
    "ايسيدب_ستروكتوريس_جيتسيجناتور_ESENT_JET_سيجناتور": "aesedb.structures.jetsignature.ESENT_JET_SIGNATURE",
    "ايسيدب_ستروكتوريس_جيتسيجناتور_ESENT_JET_سيجناتور_فروم_بايتات": "aesedb.structures.jetsignature.ESENT_JET_SIGNATURE.from_bytes",
    "ايسيدب_ستروكتوريس_جيتسيجناتور_ESENT_JET_سيجناتور_فروم_بوفير": "aesedb.structures.jetsignature.ESENT_JET_SIGNATURE.from_buffer",
    "ايسيدب_ستروكتوريس_داتاديفينيتيونهيدير_ESENT_DATA_ديفينيتيون_هيدير": "aesedb.structures.datadefinitionheader.ESENT_DATA_DEFINITION_HEADER",
    "ايسيدب_ستروكتوريس_داتاديفينيتيونهيدير_ESENT_DATA_ديفينيتيون_هيدير_فروم_بايتات": "aesedb.structures.datadefinitionheader.ESENT_DATA_DEFINITION_HEADER.from_bytes",
    "ايسيدب_ستروكتوريس_داتاديفينيتيونهيدير_ESENT_DATA_ديفينيتيون_هيدير_فروم_بوفير": "aesedb.structures.datadefinitionheader.ESENT_DATA_DEFINITION_HEADER.from_buffer",
    "ايسيدب_ستروكتوريس_روثيدير_ESENT_ROOT_هيدير": "aesedb.structures.rootheader.ESENT_ROOT_HEADER",
    "ايسيدب_ستروكتوريس_روثيدير_ESENT_ROOT_هيدير_فروم_بايتات": "aesedb.structures.rootheader.ESENT_ROOT_HEADER.from_bytes",
    "ايسيدب_ستروكتوريس_روثيدير_ESENT_ROOT_هيدير_فروم_بوفير": "aesedb.structures.rootheader.ESENT_ROOT_HEADER.from_buffer",
    "ايسيدب_ستروكتوريس_سباسيترينتري_ESENT_SPACE_TREE_ENTRY": "aesedb.structures.spacetreeentry.ESENT_SPACE_TREE_ENTRY",
    "ايسيدب_ستروكتوريس_سباسيترينتري_ESENT_SPACE_TREE_ENTRY_فروم_بايتات": "aesedb.structures.spacetreeentry.ESENT_SPACE_TREE_ENTRY.from_bytes",
    "ايسيدب_ستروكتوريس_سباسيترينتري_ESENT_SPACE_TREE_ENTRY_فروم_بوفير": "aesedb.structures.spacetreeentry.ESENT_SPACE_TREE_ENTRY.from_buffer",
    "ايسيدب_ستروكتوريس_سباسيتريهيدير_ESENT_SPACE_TREE_هيدير": "aesedb.structures.spacetreeheader.ESENT_SPACE_TREE_HEADER",
    "ايسيدب_ستروكتوريس_سباسيتريهيدير_ESENT_SPACE_TREE_هيدير_فروم_بايتات": "aesedb.structures.spacetreeheader.ESENT_SPACE_TREE_HEADER.from_bytes",
    "ايسيدب_ستروكتوريس_سباسيتريهيدير_ESENT_SPACE_TREE_هيدير_فروم_بوفير": "aesedb.structures.spacetreeheader.ESENT_SPACE_TREE_HEADER.from_buffer",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_COL": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_COL",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_COL_فروم_بايتات": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_COL.from_bytes",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_COL_فروم_بوفير": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_COL.from_buffer",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_INDEX": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_INDEX",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_INDEX_فروم_بايتات": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_INDEX.from_bytes",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_INDEX_فروم_بوفير": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_INDEX.from_buffer",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_LV": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_LV",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_LV_فروم_بايتات": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_LV.from_bytes",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_LV_فروم_بوفير": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_LV.from_buffer",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_OTHER": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_OTHER",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_OTHER_فروم_بايتات": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_OTHER.from_bytes",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_OTHER_فروم_بوفير": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_OTHER.from_buffer",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_TABLE": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_TABLE",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_TABLE_فروم_بايتات": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_TABLE.from_bytes",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_TABLE_فروم_بوفير": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY_TABLE.from_buffer",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_فروم_بايتات": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY.from_bytes",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_ESENT_كاتالوج_DATA_ديفينيتيون_ENTRY_فروم_بوفير": "aesedb.structures.catalogdatadefentry.ESENT_CATALOG_DATA_DEFINITION_ENTRY.from_buffer",
    "ايسيدب_ستروكتوريس_كاتالوجداتاديفينتري_كاتالوج_TYPE": "aesedb.structures.catalogdatadefentry.CATALOG_TYPE",
    "ايسيدب_ستروكتوريس_ليفهيدير_ESENT_LEAF_هيدير": "aesedb.structures.leafheader.ESENT_LEAF_HEADER",
    "ايسيدب_ستروكتوريس_ليفهيدير_ESENT_LEAF_هيدير_فروم_بايتات": "aesedb.structures.leafheader.ESENT_LEAF_HEADER.from_bytes",
    "ايسيدب_ستروكتوريس_ليفهيدير_ESENT_LEAF_هيدير_فروم_بوفير": "aesedb.structures.leafheader.ESENT_LEAF_HEADER.from_buffer",
    "ايسيدب_ستروكتوريس_ليفينتري_ESENT_LEAF_ENTRY": "aesedb.structures.leafentry.ESENT_LEAF_ENTRY",
    "ايسيدب_ستروكتوريس_ليفينتري_ESENT_LEAF_ENTRY_فروم_بايتات": "aesedb.structures.leafentry.ESENT_LEAF_ENTRY.from_bytes",
    "ايسيدب_ستروكتوريس_ليفينتري_ESENT_LEAF_ENTRY_فروم_بوفير": "aesedb.structures.leafentry.ESENT_LEAF_ENTRY.from_buffer",
    "ايسيدب_ستروكتوريس_ليفينتري_ESENT_LEAF_ENTRY_كومون": "aesedb.structures.leafentry.ESENT_LEAF_ENTRY_COMMON",
    "ايسيدب_ستروكتوريس_ليفينتري_ESENT_LEAF_ENTRY_كومون_فروم_بايتات": "aesedb.structures.leafentry.ESENT_LEAF_ENTRY_COMMON.from_bytes",
    "ايسيدب_ستروكتوريس_ليفينتري_ESENT_LEAF_ENTRY_كومون_فروم_بوفير": "aesedb.structures.leafentry.ESENT_LEAF_ENTRY_COMMON.from_buffer",
    "ايسيدب_ستروكتوريس_ليفينتري_ريدليفينتري": "aesedb.structures.leafentry.readleafentry",
    "ايسيدب_ستروكتوريس_هيدير_ESENT_DB_هيدير": "aesedb.structures.header.ESENT_DB_HEADER",
    "ايسيدب_ستروكتوريس_هيدير_ESENT_DB_هيدير_فروم_بايتات": "aesedb.structures.header.ESENT_DB_HEADER.from_bytes",
    "ايسيدب_ستروكتوريس_هيدير_ESENT_DB_هيدير_فروم_بوفير": "aesedb.structures.header.ESENT_DB_HEADER.from_buffer",
    "ايسيدب_ستروكتوريس_ينديكسينتري_ESENT_INDEX_ENTRY": "aesedb.structures.indexentry.ESENT_INDEX_ENTRY",
    "ايسيدب_ستروكتوريس_ينديكسينتري_ESENT_INDEX_ENTRY_فروم_بايتات": "aesedb.structures.indexentry.ESENT_INDEX_ENTRY.from_bytes",
    "ايسيدب_ستروكتوريس_ينديكسينتري_ESENT_INDEX_ENTRY_فروم_بوفير": "aesedb.structures.indexentry.ESENT_INDEX_ENTRY.from_buffer",
    "ايسيدب_سيكوريتي_ستروكتوريس_بيك_PEK_KEY": "aesedb.security.structures.pek.PEK_KEY",
    "ايسيدب_سيكوريتي_ستروكتوريس_بيك_PEK_KEY_فروم_بايتات": "aesedb.security.structures.pek.PEK_KEY.from_bytes",
    "ايسيدب_سيكوريتي_ستروكتوريس_بيك_PEK_KEY_فروم_بوفير": "aesedb.security.structures.pek.PEK_KEY.from_buffer",
    "ايسيدب_سيكوريتي_ستروكتوريس_بيك_بيكليست_ENC": "aesedb.security.structures.pek.PEKLIST_ENC",
    "ايسيدب_سيكوريتي_ستروكتوريس_بيك_بيكليست_ENC_فروم_بايتات": "aesedb.security.structures.pek.PEKLIST_ENC.from_bytes",
    "ايسيدب_سيكوريتي_ستروكتوريس_بيك_بيكليست_ENC_فروم_بوفير": "aesedb.security.structures.pek.PEKLIST_ENC.from_buffer",
    "ايسيدب_سيكوريتي_ستروكتوريس_بيك_بيكليست_PLAIN": "aesedb.security.structures.pek.PEKLIST_PLAIN",
    "ايسيدب_سيكوريتي_ستروكتوريس_بيك_بيكليست_PLAIN_فروم_بايتات": "aesedb.security.structures.pek.PEKLIST_PLAIN.from_bytes",
    "ايسيدب_سيكوريتي_ستروكتوريس_بيك_بيكليست_PLAIN_فروم_بوفير": "aesedb.security.structures.pek.PEKLIST_PLAIN.from_buffer",
    "ايسيدب_سيكوريتي_ستروكتوريس_سيد_SAMR_RPC_SID": "aesedb.security.structures.sid.SAMR_RPC_SID",
    "ايسيدب_سيكوريتي_ستروكتوريس_سيد_SAMR_RPC_SID_فروم_بايتات": "aesedb.security.structures.sid.SAMR_RPC_SID.from_bytes",
    "ايسيدب_سيكوريتي_ستروكتوريس_سيد_SAMR_RPC_SID_فروم_بوفير": "aesedb.security.structures.sid.SAMR_RPC_SID.from_buffer",
    "ايسيدب_سيكوريتي_ستروكتوريس_سيد_SAMR_RPC_SID_يدينتيفير_اوثوريتي": "aesedb.security.structures.sid.SAMR_RPC_SID_IDENTIFIER_AUTHORITY",
    "ايسيدب_سيكوريتي_ستروكتوريس_سيد_SAMR_RPC_SID_يدينتيفير_اوثوريتي_فروم_بايتات": "aesedb.security.structures.sid.SAMR_RPC_SID_IDENTIFIER_AUTHORITY.from_bytes",
    "ايسيدب_سيكوريتي_ستروكتوريس_سيد_SAMR_RPC_SID_يدينتيفير_اوثوريتي_فروم_بوفير": "aesedb.security.structures.sid.SAMR_RPC_SID_IDENTIFIER_AUTHORITY.from_buffer",
    "ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_BLOB": "aesedb.security.structures.crypted.CRYPTED_BLOB",
    "ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_BLOB_فروم_بايتات": "aesedb.security.structures.crypted.CRYPTED_BLOB.from_bytes",
    "ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_BLOB_فروم_بوفير": "aesedb.security.structures.crypted.CRYPTED_BLOB.from_buffer",
    "ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_HASH": "aesedb.security.structures.crypted.CRYPTED_HASH",
    "ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_HASH_فروم_بايتات": "aesedb.security.structures.crypted.CRYPTED_HASH.from_bytes",
    "ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_HASH_فروم_بوفير": "aesedb.security.structures.crypted.CRYPTED_HASH.from_buffer",
    "ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_هاشو16": "aesedb.security.structures.crypted.CRYPTED_HASHW16",
    "ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_هاشو16_فروم_بايتات": "aesedb.security.structures.crypted.CRYPTED_HASHW16.from_bytes",
    "ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_هاشو16_فروم_بوفير": "aesedb.security.structures.crypted.CRYPTED_HASHW16.from_buffer",
    "ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_هيستوري": "aesedb.security.structures.crypted.CRYPTED_HISTORY",
    "ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_هيستوري_فروم_بايتات": "aesedb.security.structures.crypted.CRYPTED_HISTORY.from_bytes",
    "ايسيدب_سيكوريتي_ستروكتوريس_كريبتيد_كريبتيد_هيستوري_فروم_بوفير": "aesedb.security.structures.crypted.CRYPTED_HISTORY.from_buffer",
    "ايسيدب_سيكوريتي_ستروكتوريس_كيربسيكريت_KERB_KEY_DATA_NEW": "aesedb.security.structures.kerbsecret.KERB_KEY_DATA_NEW",
    "ايسيدب_سيكوريتي_ستروكتوريس_كيربسيكريت_KERB_KEY_DATA_NEW_فروم_بايتات": "aesedb.security.structures.kerbsecret.KERB_KEY_DATA_NEW.from_bytes",
    "ايسيدب_سيكوريتي_ستروكتوريس_كيربسيكريت_KERB_KEY_DATA_NEW_فروم_بوفير": "aesedb.security.structures.kerbsecret.KERB_KEY_DATA_NEW.from_buffer",
    "ايسيدب_سيكوريتي_ستروكتوريس_كيربسيكريت_KERB_ستوريد_كريدينتيال_NEW": "aesedb.security.structures.kerbsecret.KERB_STORED_CREDENTIAL_NEW",
    "ايسيدب_سيكوريتي_ستروكتوريس_كيربسيكريت_KERB_ستوريد_كريدينتيال_NEW_فروم_بايتات": "aesedb.security.structures.kerbsecret.KERB_STORED_CREDENTIAL_NEW.from_bytes",
    "ايسيدب_سيكوريتي_ستروكتوريس_كيربسيكريت_KERB_ستوريد_كريدينتيال_NEW_فروم_بوفير": "aesedb.security.structures.kerbsecret.KERB_STORED_CREDENTIAL_NEW.from_buffer",
    "ايسيدب_سيكوريتي_ستروكتوريس_وسيربروبس_USER_بروبيرتي": "aesedb.security.structures.userprops.USER_PROPERTY",
    "ايسيدب_سيكوريتي_ستروكتوريس_وسيربروبس_USER_بروبيرتي_فروم_بايتات": "aesedb.security.structures.userprops.USER_PROPERTY.from_bytes",
    "ايسيدب_سيكوريتي_ستروكتوريس_وسيربروبس_USER_بروبيرتي_فروم_بوفير": "aesedb.security.structures.userprops.USER_PROPERTY.from_buffer",
    "ايسيدب_سيكوريتي_ستروكتوريس_وسيربروبس_USER_بروبيرتيس": "aesedb.security.structures.userprops.USER_PROPERTIES",
    "ايسيدب_سيكوريتي_ستروكتوريس_وسيربروبس_USER_بروبيرتيس_فروم_بايتات": "aesedb.security.structures.userprops.USER_PROPERTIES.from_bytes",
    "ايسيدب_سيكوريتي_ستروكتوريس_وسيربروبس_USER_بروبيرتيس_فروم_بوفير": "aesedb.security.structures.userprops.USER_PROPERTIES.from_buffer",
    "ايسيدب_سيكوريتي_كومون_وسيرسيكريت_وسير_سيكريتس": "aesedb.security.common.usersecret.UserSecrets",
    "ايسيدب_سيكوريتي_كومون_وسيرسيكريت_وسير_سيكريتس_إلى_قاموس": "aesedb.security.common.usersecret.UserSecrets.to_dict",
    "ايسيدب_سيكوريتي_كونستانتس_سيكريت_TYPE": "aesedb.security.constants.SECRET_TYPE",
    "ايسيدب_سيكوريتي_نتدس_NTDS": "aesedb.security.ntds.NTDS",
    "ايسيدب_سيكوريتي_نتدس_NTDS_افتح_دب_تابل": "aesedb.security.ntds.NTDS.open_db_table",
    "ايسيدب_سيكوريتي_نتدس_NTDS_جلب_بيك": "aesedb.security.ntds.NTDS.get_pek",
    "ايسيدب_سيكوريتي_نتدس_NTDS_ريسولف_ريكورد_ناميس": "aesedb.security.ntds.NTDS.resolve_record_names",
    "ايسيدب_سيكوريتي_نتدس_NTDS_فرّغ_سيكريتس": "aesedb.security.ntds.NTDS.dump_secrets",
    "ايسيدب_وتيلس_افيل_A_ملف": "aesedb.utils.afile.AFile",
    "ايسيدب_وتيلس_افيل_A_ملف_أغلق": "aesedb.utils.afile.AFile.close",
    "ايسيدب_وتيلس_افيل_A_ملف_ابحث": "aesedb.utils.afile.AFile.seek",
    "ايسيدب_وتيلس_افيل_A_ملف_اقرأ": "aesedb.utils.afile.AFile.read",
    "ايسيدب_وتيلس_افيل_A_ملف_تيل": "aesedb.utils.afile.AFile.tell",
    "ايسيدب_وتيلس_سيستيمهيف_سيستيم": "aesedb.utils.systemhive.SYSTEM",
    "ايسيدب_وتيلس_سيستيمهيف_سيستيم_إلى_قاموس": "aesedb.utils.systemhive.SYSTEM.to_dict",
    "ايسيدب_وتيلس_سيستيمهيف_سيستيم_جلب_بوتكي": "aesedb.utils.systemhive.SYSTEM.get_bootkey",
    "ايسيدب_وتيلس_سيستيمهيف_سيستيم_جلب_سيرفيك_وسير": "aesedb.utils.systemhive.SYSTEM.get_service_user",
    "ايسيدب_وتيلس_سيستيمهيف_سيستيم_جلب_سيكريتس": "aesedb.utils.systemhive.SYSTEM.get_secrets",
    "ايسيدب_وتيلس_سيستيمهيف_سيستيم_جلب_كورينتكونترول": "aesedb.utils.systemhive.SYSTEM.get_currentcontrol",
    "ايسيدب_وتيلس_هيكسدومب_هيكسدومب": "aesedb.utils.hexdump.hexdump",
    "ايسيدب_يسينتدب_ESENT_DB": "aesedb.eesentdb.ESENT_DB",
    "ايسيدب_يسينتدب_ESENT_DB_افتح_تابل": "aesedb.eesentdb.ESENT_DB.open_table",
    "ايسيدب_يسينتدب_ESENT_DB_بارس": "aesedb.eesentdb.ESENT_DB.parse",
    "ايسيدب_يسينتدب_ESENT_DB_بارس_باج": "aesedb.eesentdb.ESENT_DB.parse_page",
    "ايسيدب_يسينتدب_ESENT_DB_بارس_كاتالوج": "aesedb.eesentdb.ESENT_DB.parse_catalog",
    "ايسيدب_يسينتدب_ESENT_DB_جلب_التالي_رو": "aesedb.eesentdb.ESENT_DB.get_next_row",
    "ايسيدب_يسينتدب_ESENT_DB_جلب_باج": "aesedb.eesentdb.ESENT_DB.get_page",
    "ايسيدب_يسينتدب_ESENT_DB_جلب_روكنت": "aesedb.eesentdb.ESENT_DB.get_rowcnt",
    "ايسيدب_يسينتدب_تاجيد_DATA_TYPE": "aesedb.eesentdb.TAGGED_DATA_TYPE",
    "ايسيدب_يكسامبليس_نتدسبارس_NTDS_بارسير_كونسول": "aesedb.examples.ntdsparse.NTDSParserConsole",
    "ايسيدب_يكسامبليس_نتدسبارس_NTDS_بارسير_كونسول_جلب_إجمالي_روس": "aesedb.examples.ntdsparse.NTDSParserConsole.get_total_rows",
    "ايسيدب_يكسامبليس_نتدسبارس_NTDS_بارسير_كونسول_جلب_سيكريتس": "aesedb.examples.ntdsparse.NTDSParserConsole.get_secrets",
    "ايسيدب_يكسامبليس_نتدسبارس_امين": "aesedb.examples.ntdsparse.amain",
    "ايسيدب_يكسامبليس_نتدسبارس_فلوش_بوفير": "aesedb.examples.ntdsparse.flush_buffer",
    "ايسيدب_يكسامبليس_نتدسبارس_مين": "aesedb.examples.ntdsparse.main",
}

AESEDB_CONSTS = {
    "ايسيدب_ستروكتوريس_باج_باجيفلاجس_EMPTY": "aesedb.structures.page.PAGEFLAGS.EMPTY",
    "ايسيدب_ستروكتوريس_باج_باجيفلاجس_INDEX": "aesedb.structures.page.PAGEFLAGS.INDEX",
    "ايسيدب_ستروكتوريس_باج_باجيفلاجس_LEAF": "aesedb.structures.page.PAGEFLAGS.LEAF",
    "ايسيدب_ستروكتوريس_باج_باجيفلاجس_LONG_VALUE": "aesedb.structures.page.PAGEFLAGS.LONG_VALUE",
    "ايسيدب_ستروكتوريس_باج_باجيفلاجس_NEW_تشيكسوم": "aesedb.structures.page.PAGEFLAGS.NEW_CHECKSUM",
    "ايسيدب_ستروكتوريس_باج_باجيفلاجس_NEW_فورمات": "aesedb.structures.page.PAGEFLAGS.NEW_FORMAT",
    "ايسيدب_ستروكتوريس_باج_باجيفلاجس_ROOT": "aesedb.structures.page.PAGEFLAGS.ROOT",
    "ايسيدب_ستروكتوريس_باج_باجيفلاجس_SPACE_TREE": "aesedb.structures.page.PAGEFLAGS.SPACE_TREE",
    "ايسيدب_ستروكتوريس_باج_باجيفلاجس_بارينت": "aesedb.structures.page.PAGEFLAGS.PARENT",
    "ايسيدب_ستروكتوريس_برانتشينتري_ESENT_TAGS_ديفونكت": "aesedb.structures.branchentry.ESENT_TAGS.DEFUNCT",
    "ايسيدب_ستروكتوريس_برانتشينتري_ESENT_TAGS_كومون": "aesedb.structures.branchentry.ESENT_TAGS.COMMON",
    "ايسيدب_ستروكتوريس_برانتشينتري_ESENT_TAGS_ونكنون": "aesedb.structures.branchentry.ESENT_TAGS.UNKNOWN",
    "ايسيدب_سيكوريتي_كونستانتس_SAM_TRUST_اكاونت": "aesedb.security.constants.SAM_TRUST_ACCOUNT",
    "ايسيدب_سيكوريتي_كونستانتس_SAM_ماتشين_اكاونت": "aesedb.security.constants.SAM_MACHINE_ACCOUNT",
    "ايسيدب_سيكوريتي_كونستانتس_SAM_نورمال_USER_اكاونت": "aesedb.security.constants.SAM_NORMAL_USER_ACCOUNT",
    "ايسيدب_يسينتدب_تاجيد_DATA_TYPE_MULTI_VALUE": "aesedb.eesentdb.TAGGED_DATA_TYPE.MULTI_VALUE",
    "ايسيدب_يسينتدب_تاجيد_DATA_TYPE_WHO_KNOWS": "aesedb.eesentdb.TAGGED_DATA_TYPE.WHO_KNOWS",
    "ايسيدب_يسينتدب_تاجيد_DATA_TYPE_ستوريد": "aesedb.eesentdb.TAGGED_DATA_TYPE.STORED",
    "ايسيدب_يسينتدب_تاجيد_DATA_TYPE_فاريابل_SIZE": "aesedb.eesentdb.TAGGED_DATA_TYPE.VARIABLE_SIZE",
    "ايسيدب_يسينتدب_تاجيد_DATA_TYPE_كومبريسيد": "aesedb.eesentdb.TAGGED_DATA_TYPE.COMPRESSED",
    "ايسيدب_يسينتدب_كوديباج_ASCII": "aesedb.eesentdb.CODEPAGE_ASCII",
    "ايسيدب_يسينتدب_كوديباج_ونيكود": "aesedb.eesentdb.CODEPAGE_UNICODE",
    "ايسيدب_يسينتدب_كوديباج_ويستيرن": "aesedb.eesentdb.CODEPAGE_WESTERN",
}

IMPORT_MODULES = ['aesedb', 'aesedb.eesentdb', 'aesedb.examples.ntdsparse', 'aesedb.security.common.usersecret', 'aesedb.security.constants', 'aesedb.security.ntds', 'aesedb.security.structures.crypted', 'aesedb.security.structures.kerbsecret', 'aesedb.security.structures.pek', 'aesedb.security.structures.sid', 'aesedb.security.structures.userprops', 'aesedb.structures.branchentry', 'aesedb.structures.branchheader', 'aesedb.structures.catalogdatadefentry', 'aesedb.structures.datadefinitionheader', 'aesedb.structures.header', 'aesedb.structures.indexentry', 'aesedb.structures.jetsignature', 'aesedb.structures.leafentry', 'aesedb.structures.leafheader', 'aesedb.structures.page', 'aesedb.structures.pageheader', 'aesedb.structures.rootheader', 'aesedb.structures.spacetreeentry', 'aesedb.structures.spacetreeheader', 'aesedb.utils.afile', 'aesedb.utils.hexdump', 'aesedb.utils.systemhive']
IMPORT_CHECK = r"(?<![\w.])(?:aesedb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AESEDB_HELP = [
    "# aesedb - مكتبة aesedb للغة APL",
]

_AESEDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aesedb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AESEDB_CONSTS:
        return AESEDB_CONSTS[word]
    if word in AESEDB_FUNCS:
        return AESEDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AESEDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AESEDB_TOKEN.sub(_aesedb_replace, text)
