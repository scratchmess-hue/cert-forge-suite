package com.certforge.cism2026.engine

import com.certforge.cism2026.model.FlashcardItem
import com.certforge.cism2026.model.QuestionItem
import org.json.JSONObject
import java.io.ByteArrayInputStream
import java.io.ByteArrayOutputStream
import java.util.UUID
import java.util.zip.Inflater
import java.util.zip.ZipInputStream

data class ParsedImportPayload(
    val format: String,
    val questions: List<QuestionItem>,
    val flashcards: List<FlashcardItem>,
    val warnings: List<String>,
)

class OfflineBankImporter(private val defaultDomainId: String, private val defaultPaperCode: String) {
    fun parseBytes(fileName: String, bytes: ByteArray): ParsedImportPayload {
        val lower = fileName.lowercase()
        return when {
            lower.endsWith(".json") -> parseJson(bytes.toString(Charsets.UTF_8))
            lower.endsWith(".csv") -> parseCsv(bytes.toString(Charsets.UTF_8))
            lower.endsWith(".md") || lower.endsWith(".txt") -> parseMarkdownQa(bytes.toString(Charsets.UTF_8))
            lower.endsWith(".apkg") -> parseApkgArchive(bytes)
            lower.endsWith(".pdf") -> parsePdfPlainText(bytes)
            else -> {
                val txt = bytes.toString(Charsets.UTF_8).trim()
                if (txt.startsWith("{")) parseJson(txt) else parseMarkdownQa(txt)
            }
        }
    }

    fun parseJson(text: String): ParsedImportPayload {
        val root = JSONObject(text)
        val questions = mutableListOf<QuestionItem>()
        val flashcards = mutableListOf<FlashcardItem>()
        val warnings = mutableListOf<String>()
        val qArr = root.optJSONArray("questions")
        if (qArr != null) {
            for (i in 0 until qArr.length()) {
                val obj = qArr.optJSONObject(i) ?: continue
                val optsArr = obj.optJSONArray("options") ?: continue
                val opts = (0 until optsArr.length()).map { optsArr.optString(it) }.filter { it.isNotBlank() }
                if (opts.size < 2) continue
                val corrArr = obj.optJSONArray("correct_indices")
                val corr = if (corrArr != null && corrArr.length() > 0) {
                    (0 until corrArr.length()).map { corrArr.optInt(it) }.filter { it in opts.indices }
                } else listOf(0)
                val distObj = obj.optJSONObject("distractor_analysis")
                val distMap = opts.indices.associateWith { oi ->
                    distObj?.optString(oi.toString())?.takeIf { it.isNotBlank() }
                        ?: if (oi in corr) "Verified executive option." else "Distractor option."
                }
                questions.add(
                    QuestionItem(
                        id = obj.optString("id").ifBlank { "IMP_Q_${UUID.randomUUID().toString().take(8)}" },
                        domainId = obj.optString("domain_id").ifBlank { defaultDomainId },
                        track = obj.optString("track").ifBlank { defaultDomainId },
                        paperCode = obj.optString("paper_code").ifBlank { defaultPaperCode },
                        itemType = obj.optString("item_type").ifBlank { if (corr.size > 1) "MULTI_SELECT" else "MCQ" },
                        stem = obj.optString("stem"),
                        options = opts,
                        correctIndices = corr.ifEmpty { listOf(0) },
                        explanationRight = obj.optString("explanation_right").ifBlank { "Imported local explanation." },
                        distractorAnalysis = distMap,
                        officialCitation = obj.optString("official_citation").ifBlank { "User Local Bank" },
                        communityTrapWarning = obj.optString("community_trap_warning"),
                        communityKeyCorrected = obj.optBoolean("community_key_corrected", false),
                        provenance = "USER_IMPORTED",
                        difficulty = obj.optInt("difficulty", 3).coerceIn(1, 5),
                        tags = listOf("imported"),
                    ),
                )
            }
        }
        val fArr = root.optJSONArray("flashcards")
        if (fArr != null) {
            for (i in 0 until fArr.length()) {
                val obj = fArr.optJSONObject(i) ?: continue
                val front = obj.optString("front").trim()
                val back = obj.optString("back").trim()
                if (front.isNotEmpty() && back.isNotEmpty()) {
                    flashcards.add(
                        FlashcardItem(
                            id = obj.optString("id").ifBlank { "IMP_FC_${UUID.randomUUID().toString().take(8)}" },
                            domainId = obj.optString("domain_id").ifBlank { defaultDomainId },
                            deckName = obj.optString("deck_name").ifBlank { "Imported CISM Deck" },
                            cardType = obj.optString("card_type").ifBlank { "DEFINITION" },
                            front = front, back = back, hint = obj.optString("hint"), tags = listOf("imported"),
                        ),
                    )
                }
            }
        }
        return ParsedImportPayload("JSON (bank_schema_v1)", questions, flashcards, warnings)
    }

    fun parseCsv(text: String): ParsedImportPayload {
        val lines = text.lines().map { it.trim() }.filter { it.isNotEmpty() }
        if (lines.size < 2) return ParsedImportPayload("CSV", emptyList(), emptyList(), listOf("CSV has <2 rows."))
        val header = lines.first().split(',').map { it.trim().trim('"').lowercase() }
        val flashcards = mutableListOf<FlashcardItem>()
        val questions = mutableListOf<QuestionItem>()
        if ("front" in header && "back" in header) {
            val fi = header.indexOf("front")
            val bi = header.indexOf("back")
            lines.drop(1).forEachIndexed { idx, row ->
                val cols = row.split(',').map { it.trim().trim('"') }
                if (cols.size > maxOf(fi, bi)) {
                    flashcards.add(FlashcardItem("IMP_CSV_FC_$idx", defaultDomainId, "Imported CSV Deck", "DEFINITION", cols[fi], cols[bi], "", listOf("csv")))
                }
            }
        } else {
            lines.drop(1).forEachIndexed { idx, row ->
                val cols = row.split(',').map { it.trim().trim('"') }
                if (cols.size >= 5) {
                    val opts = cols.subList(1, 5)
                    val ansIdx = when (cols.getOrNull(5)?.uppercase()) { "B", "1" -> 1; "C", "2" -> 2; "D", "3" -> 3; else -> 0 }
                    questions.add(
                        QuestionItem(
                            "IMP_CSV_Q_$idx", defaultDomainId, defaultDomainId, defaultPaperCode, "MCQ", cols[0], opts,
                            listOf(ansIdx), cols.getOrNull(6) ?: "Imported from CSV.",
                            opts.indices.associateWith { if (it == ansIdx) "Correct." else "Distractor." },
                            "Local CSV Bank", "", false, "USER_IMPORTED", 3, listOf("csv"),
                        ),
                    )
                }
            }
        }
        return ParsedImportPayload("CSV", questions, flashcards, emptyList())
    }

    fun parseMarkdownQa(text: String): ParsedImportPayload {
        val blocks = text.split(Regex("(?m)^(?=##\\s+|Q\\d+[:.)]|\\d+\\.\\s+)")).map { it.trim() }.filter { it.length > 15 }
        val questions = mutableListOf<QuestionItem>()
        val flashcards = mutableListOf<FlashcardItem>()
        for ((idx, blk) in blocks.withIndex()) {
            val lines = blk.lines().map { it.trim() }.filter { it.isNotEmpty() }
            val optLines = lines.filter { Regex("^[A-E][).:]\\s+.+").matches(it) }
            if (optLines.size >= 2) {
                val stem = lines.takeWhile { !Regex("^[A-E][).:]\\s+").matches(it) }.joinToString(" ").replace(Regex("^#+\\s*|^Q\\d+[:.)]\\s*"), "")
                val opts = optLines.map { it.replace(Regex("^[A-E][).:]\\s+"), "") }
                val ansLine = lines.firstOrNull { it.startsWith("Answer:", true) || it.startsWith("Correct:", true) }.orEmpty()
                val letter = Regex("[A-E]").find(ansLine.substringAfter(':'))?.value?.first() ?: 'A'
                val ansIdx = (letter - 'A').coerceIn(0, opts.lastIndex)
                val expl = lines.firstOrNull { it.startsWith("Explanation:", true) }?.substringAfter(':')?.trim() ?: "Imported Markdown Q&A."
                questions.add(
                    QuestionItem(
                        "IMP_MD_Q_${idx}_${UUID.randomUUID().toString().take(5)}", defaultDomainId, defaultDomainId, defaultPaperCode,
                        "MCQ", stem, opts, listOf(ansIdx), expl,
                        opts.indices.associateWith { if (it == ansIdx) "Correct option." else "Distractor." },
                        "Local Markdown Bank", "", false, "USER_IMPORTED", 3, listOf("md"),
                    ),
                )
            } else if (lines.size >= 2) {
                flashcards.add(FlashcardItem("IMP_MD_FC_$idx", defaultDomainId, "Imported Notes", "DEFINITION", lines.first().removePrefix("##").trim(), lines.drop(1).joinToString("\n"), "", listOf("md")))
            }
        }
        return ParsedImportPayload("Markdown/Text", questions, flashcards, emptyList())
    }

    private fun parseApkgArchive(bytes: ByteArray): ParsedImportPayload {
        val flashcards = mutableListOf<FlashcardItem>()
        ZipInputStream(ByteArrayInputStream(bytes)).use { zis ->
            var entry = zis.nextEntry
            while (entry != null) {
                if (entry.name.endsWith(".anki2") || entry.name.endsWith(".anki21")) {
                    val str = zis.readBytes().toString(Charsets.UTF_8)
                    val matches = Regex("([A-Za-z0-9][^\\x00-\\x1E]{4,220})\\x1F([A-Za-z0-9][^\\x00-\\x1E]{2,400})").findAll(str)
                    var count = 0
                    for (m in matches) {
                        val f = m.groupValues[1].replace(Regex("<[^>]+>"), " ").trim()
                        val b = m.groupValues[2].replace(Regex("<[^>]+>"), " ").trim()
                        if (f.length >= 4 && b.length >= 2) {
                            flashcards.add(FlashcardItem("IMP_APKG_${count++}", defaultDomainId, "Imported Anki Deck", "DEFINITION", f, b, "", listOf("anki")))
                            if (count >= 500) break
                        }
                    }
                }
                entry = zis.nextEntry
            }
        }
        return ParsedImportPayload("Anki (.apkg)", emptyList(), flashcards, emptyList())
    }

    private fun parsePdfPlainText(bytes: ByteArray): ParsedImportPayload {
        val rawStr = String(bytes, Charsets.ISO_8859_1)
        val extracted = StringBuilder()
        for (m in Regex("stream\\r?\\n(.*?)\\r?\\nendstream", RegexOption.DOT_MATCHES_ALL).findAll(rawStr)) {
            val payload = m.groupValues[1].toByteArray(Charsets.ISO_8859_1)
            val decoded = runCatching {
                val inf = Inflater(); inf.setInput(payload)
                val out = ByteArrayOutputStream(); val buf = ByteArray(4096)
                while (!inf.finished()) { val n = inf.inflate(buf); if (n <= 0) break; out.write(buf, 0, n) }
                inf.end(); out.toByteArray()
            }.getOrDefault(payload)
            val txt = String(decoded, Charsets.ISO_8859_1)
            for (tm in Regex("\\(([^()\\\\]{2,300})\\)\\s*Tj").findAll(txt)) extracted.append(tm.groupValues[1]).append('\n')
        }
        val body = extracted.toString().ifBlank { rawStr.replace(Regex("[^\\x20-\\x7E\\n]"), " ") }
        return parseMarkdownQa(body).copy(format = "PDF Plain-Text")
    }
}
