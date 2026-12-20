package com.certforge.gcpagentic

import com.certforge.gcpagentic.engine.*
import com.certforge.gcpagentic.model.FsrsCardState
import com.certforge.gcpagentic.model.Gate2LabItem
import com.certforge.gcpagentic.model.Gate2Step
import org.junit.jupiter.api.Assertions.*
import org.junit.jupiter.api.Test

class AgenticEngineTest {

    @Test
    fun gate2ValidatorChecksPythonAstJsonAndYamlFrontmatter() {
        val pyLab = Gate2LabItem(
            id = "L1", domainId = "S3", track = "S3", title = "ADK Pipeline", mode = "GUIDED",
            difficulty = 3, timeLimitMin = 15, scenarioMd = "", validatorType = "PYTHON_AST", starterCode = "",
            steps = listOf(
                Gate2Step("Use SequentialAgent", "SequentialAgent", "", 50),
                Gate2Step("Use LlmAgent", "LlmAgent", "", 50),
            ),
            hint = "", solutionMd = "",
        )
        val okPy = Gate2ValidatorEngine.validate("root = SequentialAgent(name='pipe', sub_agents=[LlmAgent(name='a')])", pyLab)
        assertTrue(okPy.syntaxValid)
        assertEquals(100, okPy.score)

        val badPy = Gate2ValidatorEngine.validate("root = SequentialAgent(name='pipe'", pyLab)
        assertFalse(badPy.syntaxValid)

        val yamlLab = pyLab.copy(
            validatorType = "YAML_FRONTMATTER",
            steps = listOf(Gate2Step("Declare name", "name:", "", 100)),
        )
        val okYaml = Gate2ValidatorEngine.validate("---\nname: gcp-agent\ndescription: Deploys ADK\n---\n# Instructions", yamlLab)
        assertTrue(okYaml.syntaxValid)
        assertEquals(100, okYaml.score)
    }

    @Test
    fun econAndRagWorkbenchComputesExactMetrics() {
        val wf = AgenticEconWorkbench.computeContextWaterfall(4000, 6, 2500, 400, 2, 350, 220)
        assertTrue(wf.totalTokensPerSession > 100_000L)
        assertTrue(wf.e2eLatencyMs > 2000L)

        val rag = AgenticEconWorkbench.computeRagMetrics(listOf(1, 0, 1, 0), totalRelevantInCorpus = 2, groundedClaims = 9, totalClaims = 10)
        assertEquals(0.5, rag.precisionAtK, 0.001)
        assertEquals(1.0, rag.recallAtK, 0.001)
        assertEquals(1.0, rag.mrr, 0.001)
        assertEquals(0.9, rag.faithfulness, 0.001)
    }

    @Test
    fun fsrsAndJsonImporterWork() {
        val fsrs = FsrsEngine()
        val s1 = fsrs.schedule(FsrsCardState("PAA_1"), FsrsRating.EASY, 1_700_000_000_000L)
        assertTrue(s1.stability > 10.0)
        val imp = OfflineBankImporter("S3", "GCP-PAA-2026")
        val json = """{"schema_version":"1.0","exam_code":"GCP-PAA-2026","flashcards":[{"id":"F1","domain_id":"S3","deck_name":"MCP","front":"MCP connects?","back":"Agent to tools/data"}]}"""
        val res = imp.parseBytes("bank.json", json.toByteArray())
        assertEquals(1, res.flashcards.size)
    }
}
