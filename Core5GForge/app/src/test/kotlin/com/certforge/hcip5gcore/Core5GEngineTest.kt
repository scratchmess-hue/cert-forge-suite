package com.certforge.hcip5gcore

import com.certforge.hcip5gcore.engine.*
import com.certforge.hcip5gcore.model.FsrsCardState
import com.certforge.hcip5gcore.model.LabItem
import com.certforge.hcip5gcore.model.LabStep
import org.junit.jupiter.api.Assertions.*
import org.junit.jupiter.api.Test

class Core5GEngineTest {

    @Test
    fun mmlEngineExecutesCommissioningSequenceAndGradesRubric() {
        val engine = MmlEngine()
        engine.reset("UNC")
        val lab = LabItem(
            id = "LAB_T1", domainId = "D1", track = "D1", title = "UNC Slice Commissioning",
            mode = "GUIDED", difficulty = 3, timeLimitMin = 10, scenarioMd = "Configure slice",
            neType = "UNC", initialStateJson = "{}",
            steps = listOf(
                LabStep("Add UPAREA", "ADD\\s+UPAREA", "ADD UPAREA:...", 50),
                LabStep("Add PNFNS", "ADD\\s+PNFNS", "ADD PNFNS:...", 50),
            ),
            hint = "", solutionMd = "",
        )
        val r1 = engine.execute("ADD UPAREA: AREANAME=\"AREA1\", TAC=000101;", "UNC", lab)
        assertTrue(r1.success)
        assertEquals(0, r1.retCode)
        assertEquals(listOf(0), r1.matchedStepIndices)

        val r2 = engine.execute("ADD PNFNS: SST=1, SD=010203;", "UNC", lab)
        assertTrue(r2.success)
        assertEquals(100, engine.computeScore(lab))

        val lst = engine.execute("LST UPAREA;", "UNC", lab)
        assertTrue(lst.output.contains("AREA1"))
    }

    @Test
    fun telecomCalculatorsDecode5QiSnssaiAndSuci() {
        val qi1 = TelecomCalculators.lookup5Qi(1)
        assertNotNull(qi1)
        assertEquals("GBR", qi1!!.resourceType)
        assertEquals(80, TelecomCalculators.effectiveRanPdbMs(1, 20))

        val snssai = TelecomCalculators.decodeSnssai("1", "010203")
        assertTrue(snssai.valid)
        assertEquals("1-010203", snssai.canonicalString)

        val suci = TelecomCalculators.decodeSupiOrSuci("suci-0-460-00-0001-1-27-deadbeef")
        assertTrue(suci.valid)
        assertEquals("460", suci.mcc)
        assertTrue(suci.protectionScheme.contains("Curve25519"))
    }

    @Test
    fun fsrsSchedulerIncreasesStabilityOnGoodAndResetsIntervalOnAgain() {
        val fsrs = FsrsEngine()
        val now = 1_700_000_000_000L
        val s1 = fsrs.schedule(FsrsCardState("C1"), FsrsRating.GOOD, now)
        assertEquals(1, s1.reps)
        assertTrue(s1.dueEpochMs > now + 86_400_000L)

        val s2 = fsrs.schedule(s1, FsrsRating.EASY, s1.dueEpochMs)
        assertTrue(s2.stability > s1.stability)

        val lapsed = fsrs.schedule(s2, FsrsRating.AGAIN, s2.dueEpochMs)
        assertEquals(1, lapsed.lapses)
        assertTrue(lapsed.dueEpochMs <= s2.dueEpochMs + 15 * 60_000L)
    }

    @Test
    fun offlineBankImporterParsesJsonAndMarkdown() {
        val imp = OfflineBankImporter("D1", "H35-651")
        val md = """
            ## Q1: Which UDP port carries N4 PFCP?
            A) 38412
            B) 8805
            C) 2152
            D) 3868
            Answer: B
            Explanation: 3GPP TS 29.244 specifies UDP port 8805 for PFCP.
        """.trimIndent()
        val res = imp.parseBytes("pfcp.md", md.toByteArray())
        assertEquals(1, res.questions.size)
        assertEquals(listOf(1), res.questions.first().correctIndices)
    }
}
