package com.certforge.ccnpnexus.model

data class DomainInfo(
    val id: String,
    val code: String,
    val name: String,
    val weightPct: Int,
    val track: String,
    val summary: String,
)

data class LessonItem(
    val id: String,
    val domainId: String,
    val track: String,
    val chapterNum: Int,
    val title: String,
    val readingMin: Int,
    val contentMd: String,
    val codeExample: String,
    val diagramType: String,
    val examCallout: String,
    val checkpointQ: String,
    val checkpointA: String,
    val completed: Boolean = false,
)

data class QuestionItem(
    val id: String,
    val domainId: String,
    val track: String,
    val paperCode: String,
    val itemType: String,
    val stem: String,
    val options: List<String>,
    val correctIndices: List<Int>,
    val explanationRight: String,
    val distractorAnalysis: Map<Int, String>,
    val officialCitation: String,
    val communityTrapWarning: String,
    val communityKeyCorrected: Boolean,
    val provenance: String,
    val difficulty: Int,
    val tags: List<String>,
)

data class CliLabStep(
    val instruction: String,
    val expectedPattern: String,
    val hint: String,
    val points: Int,
)

data class CliLabItem(
    val id: String,
    val domainId: String,
    val track: String,
    val title: String,
    val mode: String,
    val difficulty: Int,
    val timeLimitMin: Int,
    val scenarioMd: String,
    val osType: String,
    val deviceName: String,
    val runningConfig: String,
    val steps: List<CliLabStep>,
    val hint: String,
    val solutionMd: String,
    val bestScore: Int = 0,
)

data class CheatsheetItem(
    val id: String,
    val domainId: String,
    val category: String,
    val title: String,
    val headers: List<String>,
    val rows: List<List<String>>,
    val notesMd: String,
)

data class FlashcardItem(
    val id: String,
    val domainId: String,
    val deckName: String,
    val cardType: String,
    val front: String,
    val back: String,
    val hint: String,
    val tags: List<String>,
)

data class FsrsCardState(
    val cardId: String,
    val stability: Double = 0.0,
    val difficulty: Double = 5.0,
    val reps: Int = 0,
    val lapses: Int = 0,
    val dueEpochMs: Long = 0L,
    val lastReviewMs: Long = 0L,
)

data class CramItem(
    val id: String,
    val category: String,
    val rankOrder: Int,
    val title: String,
    val bodyMd: String,
    val mnemonic: String,
    val is2026Delta: Boolean,
)

data class SearchResultItem(
    val entityType: String,
    val entityId: String,
    val title: String,
    val snippet: String,
)

data class DomainMastery(
    val domain: DomainInfo,
    val totalQuestions: Int,
    val attempted: Int,
    val correct: Int,
) {
    val accuracyPct: Int
        get() = if (attempted == 0) 0 else ((correct * 100.0) / attempted).toInt()
}

data class ImportSummary(
    val format: String,
    val questionsImported: Int,
    val flashcardsImported: Int,
    val warnings: List<String> = emptyList(),
)
