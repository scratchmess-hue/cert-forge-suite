package com.certforge.gcpagentic.engine

import kotlin.math.ln
import kotlin.math.max
import kotlin.math.min

data class WaterfallResult(
    val totalTokensPerSession: Long,
    val e2eLatencyMs: Long,
    val costPer1kSessionsUsd: Double,
    val contextRotRisk: String,
    val recommendation: String,
)

data class RagMetricsResult(
    val precisionAtK: Double,
    val recallAtK: Double,
    val mrr: Double,
    val ndcgAtK: Double,
    val faithfulness: Double,
    val verdict: String,
)

data class ComputeTierComparison(
    val workload: String,
    val winner: String,
    val agentRuntimeFit: String,
    val cloudRunFit: String,
    val gkeFit: String,
    val examRule: String,
)

/**
 * Agentic Economics, Context-Rot Waterfall, RAG Metric Simulator & GCP Runtime Comparator.
 */
object AgenticEconWorkbench {

    fun computeContextWaterfall(
        basePromptTokens: Int,
        toolTurns: Int,
        avgToolPayloadTokens: Int,
        outputTokensPerTurn: Int,
        parallelFanOut: Int,
        ttftMs: Int,
        toolRttMs: Int,
        inputUsdPerMillion: Double = 1.25,
        outputUsdPerMillion: Double = 5.00,
    ): WaterfallResult {
        val turns = toolTurns.coerceIn(1, 30)
        val fanOut = parallelFanOut.coerceIn(1, 10)
        var cumulativeInput = 0L
        var currentContext = basePromptTokens.coerceAtLeast(100).toLong()
        for (t in 1..turns) {
            cumulativeInput += currentContext * fanOut
            currentContext += (avgToolPayloadTokens + outputTokensPerTurn).toLong() * fanOut
        }
        val totalOutput = (turns * outputTokensPerTurn * fanOut).toLong()
        val totalTokens = cumulativeInput + totalOutput
        val costPerSession = (cumulativeInput / 1_000_000.0) * inputUsdPerMillion + (totalOutput / 1_000_000.0) * outputUsdPerMillion
        val sequentialRounds = max(1, turns)
        val e2eLatency = (ttftMs * sequentialRounds + toolRttMs * sequentialRounds + (outputTokensPerTurn * 18 * sequentialRounds)).toLong()
        val risk = when {
            currentContext > 80_000L -> "CRITICAL CONTEXT ROT (>80k tokens) — Use Subagent Isolation + Context Compaction"
            currentContext > 32_000L -> "MODERATE ROT RISK (>32k tokens) — Prune verbose tool JSON & summarize memory"
            else -> "HEALTHY CONTEXT BUDGET (<32k tokens)"
        }
        val rec = if (fanOut > 1) {
            "ParallelAgent fan-out ($fanOut) hides tool RTT latency, but watch quadratic token growth across $turns turns."
        } else {
            "Consider ParallelAgent for independent tool calls and Memory Bank compaction after turn 5."
        }
        return WaterfallResult(totalTokens, e2eLatency, costPerSession * 1000.0, risk, rec)
    }

    /**
     * relevanceBinary: e.g. [1, 0, 1, 1, 0] for top-k retrieved chunks.
     */
    fun computeRagMetrics(
        relevanceBinary: List<Int>,
        totalRelevantInCorpus: Int,
        groundedClaims: Int,
        totalClaims: Int,
    ): RagMetricsResult {
        val k = max(1, relevanceBinary.size)
        val hits = relevanceBinary.count { it > 0 }
        val precision = hits.toDouble() / k.toDouble()
        val recall = hits.toDouble() / max(1, totalRelevantInCorpus).toDouble()
        val firstHitIdx = relevanceBinary.indexOfFirst { it > 0 }
        val mrr = if (firstHitIdx >= 0) 1.0 / (firstHitIdx + 1).toDouble() else 0.0

        var dcg = 0.0
        var idcg = 0.0
        val idealOnes = min(k, max(1, totalRelevantInCorpus))
        for (i in 0 until k) {
            val denom = ln((i + 2).toDouble()) / ln(2.0)
            if (relevanceBinary[i] > 0) dcg += 1.0 / denom
            if (i < idealOnes) idcg += 1.0 / denom
        }
        val ndcg = if (idcg > 0.0) dcg / idcg else 0.0
        val faith = groundedClaims.toDouble() / max(1, totalClaims).toDouble()
        val verdict = when {
            faith < 0.80 -> "HALLUCINATION ALERT: Faithfulness < 80% — tighten grounding instructions & Model Armor."
            recall < 0.70 -> "RETRIEVAL BOTTLENECK: Low Recall@k — tune chunk size, hybrid BM25+Vector Search, or reranker."
            mrr < 0.50 -> "RANKING ISSUE: Relevant doc is buried — add cross-encoder reranking before LLM synthesis."
            else -> "PRODUCTION-GRADE RAG: High grounding faithfulness and top-rank retrieval."
        }
        return RagMetricsResult(precision, min(1.0, recall), mrr, ndcg, min(1.0, faith), verdict)
    }

    val runtimeComparisons: List<ComputeTierComparison> = listOf(
        ComputeTierComparison(
            "Stateful ADK Multi-Agent Orchestrator with A2A + Sessions + Memory Bank",
            "Vertex AI Agent Runtime (formerly Agent Engine)",
            "BEST FIT: Managed ADK runtime, built-in VertexAiSessionService, Memory Bank, A2A endpoints, and Cloud Trace OTel.",
            "Manual session/memory plumbing required; stateless container model.",
            "High operational overhead unless custom GPUs or kernel isolation are needed.",
            "Exam Rule: Default to Agent Runtime for managed custom Python ADK agents.",
        ),
        ComputeTierComparison(
            "Stateless Remote MCP Tool Server (Streamable HTTP) with Scale-to-Zero",
            "Cloud Run",
            "Overkill for a simple stateless tool microservice.",
            "BEST FIT: Serverless HTTP containers, scale-to-zero economics, IAM invoker auth, easy Agent Registry registration.",
            "Cluster management cost unnecessary for bursty stateless MCP endpoints.",
            "Exam Rule: Host stateless remote MCP servers on Cloud Run behind IAM + Agent Gateway.",
        ),
        ComputeTierComparison(
            "Untrusted LLM Code Execution Sandbox / Custom Open-Weight GPU Inference",
            "Google Kubernetes Engine (GKE) with gVisor / Agent Sandbox",
            "Managed runtime lacks custom kernel/GPU pod scheduling.",
            "No custom gVisor kernel policy or specialized multi-GPU node pools.",
            "BEST FIT: GKE Sandbox (gVisor), Pod Security Standards, NetworkPolicies, VPC-SC, and GPU/TPU node pools.",
            "Exam Rule: Use GKE + gVisor sandboxes for untrusted generated code or custom open models.",
        ),
    )
}
