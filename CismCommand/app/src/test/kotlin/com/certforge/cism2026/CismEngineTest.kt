package com.certforge.cism2026

import com.certforge.cism2026.engine.*
import com.certforge.cism2026.model.FsrsCardState
import org.junit.jupiter.api.Assertions.*
import org.junit.jupiter.api.Test

class CismEngineTest {

    @Test
    fun mindsetEngineDetectsQualifiersAndComputesScaledScore() {
        val hits = IsacaMindsetEngine.detectQualifiers("What should the CISO do FIRST to BEST align security with Enterprise Architecture?")
        assertEquals(2, hits.size)
        assertTrue(hits.any { it.keyword == "FIRST" })
        assertTrue(hits.any { it.keyword == "BEST" })

        assertEquals(200, IsacaMindsetEngine.computeScaledScore(0, 150))
        assertEquals(800, IsacaMindsetEngine.computeScaledScore(150, 150))
        assertTrue(IsacaMindsetEngine.computeScaledScore(90, 150) >= 450)
    }

    @Test
    fun riskAndBiaCalculatorEnforcesRoiAndMtdInvariants() {
        val risk = RiskBiaCalculator.computeRiskRoi(
            assetValue = 1_000_000.0,
            exposureFactorBefore = 0.5,
            aroBefore = 1.0,
            exposureFactorAfter = 0.1,
            aroAfter = 0.5,
            annualControlCost = 100_000.0,
        )
        assertEquals(500_000.0, risk.sle, 0.01)
        assertEquals(500_000.0, risk.aleBefore, 0.01)
        assertEquals(50_000.0, risk.aleAfter, 0.01)
        assertEquals(350_000.0, risk.safeguardRoi, 0.01)
        assertTrue(risk.justified)

        val okBia = RiskBiaCalculator.auditBiaTimeline(2.0, 6.0, 4.0, 12.0)
        assertTrue(okBia.compliant)

        val badBia = RiskBiaCalculator.auditBiaTimeline(1.0, 10.0, 5.0, 12.0)
        assertFalse(badBia.compliant)
    }

    @Test
    fun fsrsAndImporterWorkOffline() {
        val fsrs = FsrsEngine()
        val s1 = fsrs.schedule(FsrsCardState("CISM_1"), FsrsRating.GOOD, 1_700_000_000_000L)
        assertEquals(1, s1.reps)

        val imp = OfflineBankImporter("D1", "CISM-2026")
        val csv = "front,back\nBIA,Business Impact Analysis precedes BCP/DRP\n"
        val res = imp.parseBytes("cism.csv", csv.toByteArray())
        assertEquals(1, res.flashcards.size)
    }
}
