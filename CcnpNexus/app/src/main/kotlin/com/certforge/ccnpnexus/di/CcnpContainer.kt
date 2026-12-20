package com.certforge.ccnpnexus.di

import android.content.Context
import com.certforge.ccnpnexus.data.CcnpRepository
import com.certforge.ccnpnexus.engine.FsrsEngine
import com.certforge.ccnpnexus.engine.MultiOsCliEngine
import com.certforge.ccnpnexus.engine.OfflineBankImporter

class CcnpContainer(context: Context) {
    val repository = CcnpRepository(context.applicationContext)
    val fsrsEngine = FsrsEngine()
    val cliEngine = MultiOsCliEngine()
    val bankImporter = OfflineBankImporter(defaultDomainId = "T1", defaultPaperCode = "350-401")
}
