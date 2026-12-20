package com.certforge.cism2026.di

import android.content.Context
import com.certforge.cism2026.data.CismRepository
import com.certforge.cism2026.engine.FsrsEngine
import com.certforge.cism2026.engine.OfflineBankImporter

class CismContainer(context: Context) {
    val repository = CismRepository(context.applicationContext)
    val fsrsEngine = FsrsEngine()
    val bankImporter = OfflineBankImporter(defaultDomainId = "D1", defaultPaperCode = "CISM-2026")
}
