package com.certforge.hcip5gcore.engine

import com.certforge.hcip5gcore.model.FlashcardItem
import com.certforge.hcip5gcore.model.QuestionItem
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

/**
 * 100% Offline Multi-Format Bank Importer (JSON bank_schema_v1, CSV, Markdown Q&A, Anki .apkg, plain-text PDF).
 */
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
                if (opts.size < 2) {
                    warnings.add("Skipped question #$i (<2 options)")
                    continue
                }
                val corrArr = obj.optJSONArray("correct_indices")
                val corr = if (corrArr != null && corrArr.length() > 0) {
                    (0 until corrArr.length()).map { corrArr.optInt(it) }.filter { it in opts.indices }
                } else listOf(0)

                val distObj = obj.optJSONObject("distractor_analysis")
                val distMap = mutableMapOf<Int, String>()
                opts.indices.forEach { oi ->
                    distMap[oi] = distObj?.optString(oi.toString())?.takeIf { it.isNotBlank() }
                        ?: if (oi in corr) "Verified correct option." else "Distractor option."
                }
                val tagsArr = obj.optJSONArray("tags")
                val tags = if (tagsArr != null) (0 until tagsArr.length()).map { tagsArr.optString(it) } else listOf("imported")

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
                        provenance = obj.optString("provenance").ifBlank { "USER_IMPORTED" },
                        difficulty = obj.optInt("difficulty", 3).coerceIn(1, 5),
                        tags = tags,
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
                if (front.isEmpty() || back.isEmpty()) continue
                flashcards.add(
                    FlashcardItem(
                        id = obj.optString("id").ifBlank { "IMP_FC_${UUID.randomUUID().toString().take(8)}" },
                        domainId = obj.optString("domain_id").ifBlank { defaultDomainId },
                        deckName = obj.optString("deck_name").ifBlank { "Imported Deck" },
                        cardType = obj.optString("card_type").ifBlank { "DEFINITION" },
                        front = front,
                        back = back,
                        hint = obj.optString("hint"),
                        tags = listOf("imported"),
                    ),
                )
            }
        }
        return ParsedImportPayload("JSON (bank_schema_v1)", questions, flashcards, warnings)
    }

    fun parseCsv(text: String): ParsedImportPayload {
        val lines = text.lines().map { it.trim() }.filter { it.isNotEmpty() }
        if (lines.size < 2) return ParsedImportPayload("CSV", emptyList(), emptyList(), listOf("CSV has fewer than 2 rows."))
        val header = splitCsvLine(lines.first()).map { it.lowercase() }
        val questions = mutableListOf<QuestionItem>()
        val flashcards = mutableListOf<FlashcardItem>()

        if ("front" in header && "back" in header) {
            val fi = header.indexOf("front")
            val bi = header.indexOf("back")
            val di = header.indexOf("deck")
            lines.drop(1).forEachIndexed { idx, row ->
                val cols = splitCsvLine(row)
                if (cols.size > maxOf(fi, bi)) {
                    flashcards.add(
                        FlashcardItem(
                            id = "IMP_CSV_FC_${idx}_${UUID.randomUUID().toString().take(5)}",
                            domainId = defaultDomainId,
                            deckName = if (di >= 0 && di < cols.size && cols[di].isNotBlank()) cols[di] else "Imported CSV Deck",
                            cardType = "DEFINITION",
                            front = cols[fi],
                            back = cols[bi],
                            hint = "",
                            tags = listOf("csv-import"),
                        ),
                    )
                }
            }
        } else {
            val si = header.indexOfFirst { it in listOf("stem", "question", "q") }.coerceAtLeast(0)
            val ai = header.indexOfFirst { it in listOf("answer", "correct", "correct_index") }
            val ei = header.indexOfFirst { it in listOf("explanation", "rationale") }
            lines.drop(1).forEachIndexed { idx, row ->
                val cols = splitCsvLine(row)
                if (cols.size >= 4) {
                    val stem = cols[si]
                    val opts = cols.drop(si + 1).take(4).filter { it.isNotBlank() }
                    val ansRaw = if (ai in cols.indices) cols[ai].trim().uppercase() else "A"
                    val ansIdx = when (ansRaw) {
                        "A", "0" -> 0
                        "B", "1" -> 1
                        "C", "2" -> 2
                        "D", "3" -> 3
                        else -> 0
                    }.coerceIn(0, (opts.size - 1).coerceAtLeast(0))
                    if (opts.size >= 2) {
                        questions.add(
                            QuestionItem(
                                id = "IMP_CSV_Q_${idx}_${UUID.randomUUID().toString().take(5)}",
                                domainId = defaultDomainId,
                                track = defaultDomainId,
                                paperCode = defaultPaperCode,
                                itemType = "MCQ",
                                stem = stem,
                                options = opts,
                                correctIndices = listOf(ansIdx),
                                explanationRight = if (ei in cols.indices) cols[ei] else "Imported from CSV.",
                                distractorAnalysis = opts.indices.associateWith { if (it == ansIdx) "Correct option." else "Distractor option." },
                                officialCitation = "Local CSV Bank",
                                communityTrapWarning = "",
                                communityKeyCorrected = false,
                                provenance = "USER_IMPORTED",
                                difficulty = 3,
                                tags = listOf("csv-import"),
                            ),
                        )
                    }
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
                val stem = lines.takeWhile { !Regex("^[A-E][).:]\\s+").matches(it) }
                    .joinToString(" ").replace(Regex("^#+\\s*|^Q\\d+[:.)]\\s*"), "")
                val opts = optLines.map { it.replace(Regex("^[A-E][).:]\\s+"), "") }
                val ansLine = lines.firstOrNull { it.startsWith("Answer:", true) || it.startsWith("Correct:", true) }.orEmpty()
                val letter = Regex("[A-E]").find(ansLine.substringAfter(':'))?.value?.first() ?: 'A'
                val ansIdx = (letter - 'A').coerceIn(0, opts.lastIndex)
                val expl = lines.firstOrNull { it.startsWith("Explanation:", true) }?.substringAfter(':')?.trim()
                    ?: "Imported from local Markdown/Text bank."
                questions.add(
                    QuestionItem(
                        id = "IMP_MD_Q_${idx}_${UUID.randomUUID().toString().take(5)}",
                        domainId = defaultDomainId,
                        track = defaultDomainId,
                        paperCode = defaultPaperCode,
                        itemType = "MCQ",
                        stem = stem,
                        options = opts,
                        correctIndices = listOf(ansIdx),
                        explanationRight = expl,
                        distractorAnalysis = opts.indices.associateWith { if (it == ansIdx) "Correct option." else "Distractor option." },
                        officialCitation = "Local Markdown Bank",
                        communityTrapWarning = "",
                        communityKeyCorrected = false,
                        provenance = "USER_IMPORTED",
                        difficulty = 3,
                        tags = listOf("md-import"),
                    ),
                )
            } else if (lines.size >= 2) {
                flashcards.add(
                    FlashcardItem(
                        id = "IMP_MD_FC_${idx}_${UUID.randomUUID().toString().take(5)}",
                        domainId = defaultDomainId,
                        deckName = "Imported Notes Deck",
                        cardType = "DEFINITION",
                        front = lines.first().removePrefix("##").trim(),
                        back = lines.drop(1).joinToString("\n"),
                        hint = "",
                        tags = listOf("md-import"),
                    ),
                )
            }
        }
        return ParsedImportPayload("Markdown/Text", questions, flashcards, emptyList())
    }

    private fun parseApkgArchive(bytes: ByteArray): ParsedImportPayload {
        // Pure-offline .apkg zip scanner extracting printable note pairs (flds separated by 0x1F)
        val flashcards = mutableListOf<FlashcardItem>()
        val warnings = mutableListOf<String>()
        var foundDb = false
        ZipInputStream(ByteArrayInputStream(bytes)).use { zis ->
            var entry = zis.nextEntry
            while (entry != null) {
                if (entry.name.endsWith(".anki2") || entry.name.endsWith(".anki21")) {
                    foundDb = true
                    val raw = zis.readBytes()
                    // Scan UTF-8 records containing Anki field separator 0x1F
                    val str = raw.toString(Charsets.UTF_8)
                    val matches = Regex("([A-Za-z0-9][^\\x00-\\x1E]{4,220})\\x1F([A-Za-z0-9][^\\x00-\\x1E]{2,400})").findAll(str)
                    var count = 0
                    for (m in matches) {
                        val f = m.groupValues[1].replace(Regex("<[^>]+>"), " ").trim()
                        val b = m.groupValues[2].replace(Regex("<[^>]+>"), " ").trim()
                        if (f.length >= 4 && b.length >= 2) {
                            flashcards.add(
                                FlashcardItem(
                                    id = "IMP_APKG_${count++}_${UUID.randomUUID().toString().take(5)}",
                                    domainId = defaultDomainId,
                                    deckName = "Imported Anki Deck",
                                    cardType = "DEFINITION",
                                    front = f,
                                    back = b,
                                    hint = "",
                                    tags = listOf("anki-import"),
                                ),
                            )
                            if (count >= 500) break
                        }
                    }
                }
                entry = zis.nextEntry
            }
        }
        if (!foundDb) warnings.add("No collection.anki2/anki21 database found inside .apkg archive.")
        return ParsedImportPayload("Anki (.apkg)", emptyList(), flashcards, warnings)
    }

    private fun parsePdfPlainText(bytes: ByteArray): ParsedImportPayload {
        // Pure-Kotlin offline PDF text stream extractor (uncompressed + FlateDecode streams)
        val rawStr = String(bytes, Charsets.ISO_8859_1)
        val extracted = StringBuilder()
        val streamRegex = Regex("stream\\r?\\n(.*?)\\r?\\nendstream", RegexOption.DOT_MATCHES_ALL)
        for (m in streamRegex.findAll(rawStr)) {
            val payload = m.groupValues[1].toByteArray(Charsets.ISO_8859_1)
            val decoded = tryInflate(payload) ?: payload
            val txt = String(decoded, Charsets.ISO_8859_1)
            for (tm in Regex("\\(([^()\\\\]{2,300})\\)\\s*Tj").findAll(txt)) {
                extracted.append(tm.groupValues[1]).append('\n')
            }
        }
        val body = extracted.toString().ifBlank { rawStr.replace(Regex("[^\\x20-\\x7E\\n]"), " ") }
        val res = parseMarkdownQa(body)
        return res.copy(format = "PDF Plain-Text")
    }

    private fun tryInflate(data: ByteArray): ByteArray? {
        return try {
            val inf = Inflater()
            inf.setInput(data)
            val out = ByteArrayOutputStream()
            val buf = ByteArray(4096)
            while (!inf.finished()) {
                val n = inf.inflate(buf)
                if (n <= 0) break
                out.write(buf, 0, n)
            }
            inf.end()
            if (out.size() > 0) out.toByteArray() else null
        } catch (_: Exception) {
            null
        }
    }

    private fun splitCsvLine(line: String): List<String> {
        val out = mutableListOf<String>()
        val cur = StringBuilder()
        var inQuote = false
        for (ch in line) {
            when {
                ch == '"' -> inQuote = !inQuote
                ch == ',' && !inQuote -> {
                    out.add(cur.toString().trim())
                    cur.clear()
                }
                else -> cur.append(ch)
            }
        }
        out.add(cur.toString().trim())
        return out
    }
}
