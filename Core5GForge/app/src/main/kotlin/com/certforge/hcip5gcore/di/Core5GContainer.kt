package com.certforge.hcip5gcore.di

import android.content.Context
import com.certforge.hcip5gcore.data.Core5GRepository
import com.certforge.hcip5gcore.engine.FsrsEngine
import com.certforge.hcip5gcore.engine.MmlEngine
import com.certforge.hcip5gcore.engine.OfflineBankImporter

class Core5GContainer(context: Context) {
    val repository = Core5GRepository(context.applicationContext)
    val fsrsEngine = FsrsEngine()
    val mmlEngine = MmlEngine()
    val bankImporter = OfflineBankImporter(defaultDomainId = "D1", defaultPaperCode = "H35-651")
}
