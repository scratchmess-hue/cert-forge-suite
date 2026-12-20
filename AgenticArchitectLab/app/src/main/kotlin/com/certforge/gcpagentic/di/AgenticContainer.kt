package com.certforge.gcpagentic.di

import android.content.Context
import com.certforge.gcpagentic.data.AgenticRepository
import com.certforge.gcpagentic.engine.FsrsEngine
import com.certforge.gcpagentic.engine.OfflineBankImporter

class AgenticContainer(context: Context) {
    val repository = AgenticRepository(context.applicationContext)
    val fsrsEngine = FsrsEngine()
    val bankImporter = OfflineBankImporter(defaultDomainId = "S3", defaultPaperCode = "GCP-PAA-2026")
}
