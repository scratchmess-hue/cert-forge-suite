package com.certforge.ccnpnexus

import com.certforge.ccnpnexus.engine.*
import com.certforge.ccnpnexus.model.CliLabItem
import com.certforge.ccnpnexus.model.CliLabStep
import com.certforge.ccnpnexus.model.FsrsCardState
import org.junit.jupiter.api.Assertions.*
import org.junit.jupiter.api.Test

class CcnpEngineTest {

    @Test
    fun multiOsCliGradesIosXeAndIosXrCommitWorkflow() {
        val cli = MultiOsCliEngine()
        val lab = CliLabItem(
            id = "L_XR", domainId = "T6", track = "T6", title = "IOS-XR SR-MPLS", mode = "GUIDED",
            difficulty = 4, timeLimitMin = 15, scenarioMd = "", osType = "IOS-XR", deviceName = "PE1",
            runningConfig = "",
            steps = listOf(
                CliLabStep("Configure IS-IS", "router\\s+isis", "", 50),
                CliLabStep("Commit candidate config", "commit", "", 50),
            ),
            hint = "", solutionMd = "",
        )
        cli.reset(lab)
        val res = cli.executeBatch("configure\nrouter isis CORE\ncommit", lab)
        assertEquals(100, res.score)
        assertTrue(res.output.contains("Commit complete"))
        assertEquals(1000, cli.computeCiscoScaledScore(100, 100))
    }

    @Test
    fun networkMathCalculatesVlsmWildcardOspfEigrpQosAndRf() {
        val sub = NetworkMathEngine.calculateIpv4Subnet("192.168.10.77/26")
        assertTrue(sub.valid)
        assertEquals("192.168.10.64", sub.network)
        assertEquals("192.168.10.127", sub.broadcast)
        assertEquals("0.0.0.63", sub.wildcardMask)
        assertEquals(62L, sub.usableHosts)

        val sum = NetworkMathEngine.summarizeIpv4Prefixes(listOf("10.10.4.0/24", "10.10.7.0/24"))
        assertTrue(sum.startsWith("10.10.4.0/22"))

        // EIGRP Feasibility Condition trap: AD == FD is NOT feasible!
        val notFs = NetworkMathEngine.computeOspfAndEigrp(10000, 1000, 100000, 100, 30720, 30720)
        assertEquals(10L, notFs.ospfCost)
        assertFalse(notFs.eigrpFeasibleSuccessor)

        val qos = NetworkMathEngine.computeTokenBucket(10_000_000L, 125_000L)
        assertEquals(12.5, qos.tcMs, 0.01)

        val rf = NetworkMathEngine.computeRf(17.0, 2.0, 5.0, 0.1, 5180.0, -60.0, -92.0)
        assertEquals(20.0, rf.eirpDbm, 0.01)
        assertEquals(32.0, rf.snrDb, 0.01)
    }

    @Test
    fun fsrsAndMarkdownImporterWork() {
        val fsrs = FsrsEngine()
        val s = fsrs.schedule(FsrsCardState("CCNP_1"), FsrsRating.GOOD, 1_700_000_000_000L)
        assertEquals(1, s.reps)
        val imp = OfflineBankImporter("T1", "350-401")
        val md = "## Q1: CAPWAP control UDP port?\nA) 5246\nB) 5247\nAnswer: A\nExplanation: Control=5246, Data=5247."
        assertEquals(1, imp.parseBytes("wlcor.md", md.toByteArray()).questions.size)
    }
}
