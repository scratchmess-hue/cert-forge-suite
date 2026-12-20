package com.certforge.gcpagentic.engine

import com.certforge.gcpagentic.model.FlashcardItem
import com.certforge.gcpagentic.model.QuestionItem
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
        val qArr = root.optJSONArray("questions")
        if (qArr != null) {
            for (i in 0 until qArr.length()) {
                val obj = qArr.optJSONObject(i) ?: continue
                val optsArr = obj.optJSONArray("options") ?: continue
                val opts = (0 until optsArr.length()).map { optsArr.optString(it) }.filter { it.isNotBlank() }
                if (opts.size < 2) continue
                val corrArr = obj.optJSONArray("correct_indices")
                val corr = if (corrArr != null && corrArr.length() > 0) (0 until corrArr.length()).map { corrArr.optInt(it) }.filter { it in opts.indices } else listOf(0)
                val distObj = obj.optJSONObject("distractor_analysis")
                val distMap = opts.indices.associateWith { oi -> distObj?.optString(oi.toString())?.takeIf { it.isNotBlank() } ?: if (oi in corr) "Verified correct." else "Distractor." }
                questions.add(
                    QuestionItem(
                        obj.optString("id").ifBlank { "IMP_Q_${UUID.randomUUID().toString().take(8)}" },
                        obj.optString("domain_id").ifBlank { defaultDomainId }, obj.optString("track").ifBlank { defaultDomainId },
                        obj.optString("paper_code").ifBlank { defaultPaperCode }, obj.optString("item_type").ifBlank { "MCQ" },
                        obj.optString("stem"), opts, corr.ifEmpty { listOf(0) }, obj.optString("explanation_right").ifBlank { "Imported explanation." },
                        distMap, obj.optString("official_citation").ifBlank { "User Local Bank" }, obj.optString("community_trap_warning"),
                        obj.optBoolean("community_key_corrected", false), "USER_IMPORTED", obj.optInt("difficulty", 3).coerceIn(1, 5), listOf("imported"),
                    ),
                )
            }
        }
        val fArr = root.optJSONArray("flashcards")
        if (fArr != null) {
            for (i in 0 until fArr.length()) {
                val obj = fArr.optJSONObject(i) ?: continue
                val f = obj.optString("front").trim(); val b = obj.optString("back").trim()
                if (f.isNotEmpty() && b.isNotEmpty()) {
                    flashcards.add(FlashcardItem(obj.optString("id").ifBlank { "IMP_FC_${UUID.randomUUID().toString().take(8)}" }, obj.optString("domain_id").ifBlank { defaultDomainId }, obj.optString("deck_name").ifBlank { "Imported PAA Deck" }, obj.optString("card_type").ifBlank { "DEFINITION" }, f, b, obj.optString("hint"), listOf("imported")))
                }
            }
        }
        return ParsedImportPayload("JSON (bank_schema_v1)", questions, flashcards, emptyList())
    }

    fun parseCsv(text: String): ParsedImportPayload {
        val lines = text.lines().map { it.trim() }.filter { it.isNotEmpty() }
        if (lines.size < 2) return ParsedImportPayload("CSV", emptyList(), emptyList(), listOf("CSV <2 rows."))
        val header = lines.first().split(',').map { it.trim().trim('"').lowercase() }
        val fcs = mutableListOf<FlashcardItem>(); val qs = mutableListOf<QuestionItem>()
        if ("front" in header && "back" in header) {
            val fi = header.indexOf("front"); val bi = header.indexOf("back")
            lines.drop(1).forEachIndexed { i, r ->
                val c = r.split(',').map { it.trim().trim('"') }
                if (c.size > maxOf(fi, bi)) fcs.add(FlashcardItem("IMP_CSV_FC_$i", defaultDomainId, "Imported CSV", "DEFINITION", c[fi], c[bi], "", listOf("csv")))
            }
        } else {
            lines.drop(1).forEachIndexed { i, r ->
                val c = r.split(',').map { it.trim().trim('"') }
                if (c.size >= 5) {
                    val opts = c.subList(1, 5)
                    val a = when (c.getOrNull(5)?.uppercase()) { "B", "1" -> 1; "C", "2" -> 2; "D", "3" -> 3; else -> 0 }
                    qs.add(QuestionItem("IMP_CSV_Q_$i", defaultDomainId, defaultDomainId, defaultPaperCode, "MCQ", c[0], opts, listOf(a), c.getOrNull(6) ?: "CSV import.", opts.indices.associateWith { if (it == a) "Correct." else "Distractor." }, "Local CSV", "", false, "USER_IMPORTED", 3, listOf("csv")))
                }
            }
        }
        return ParsedImportPayload("CSV", qs, fcs, emptyList())
    }

    fun parseMarkdownQa(text: String): ParsedImportPayload {
        val blocks = text.split(Regex("(?m)^(?=##\\s+|Q\\d+[:.)]|\\d+\\.\\s+)")).map { it.trim() }.filter { it.length > 15 }
        val qs = mutableListOf<QuestionItem>(); val fcs = mutableListOf<FlashcardItem>()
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
                qs.add(QuestionItem("IMP_MD_Q_${idx}_${UUID.randomUUID().toString().take(5)}", defaultDomainId, defaultDomainId, defaultPaperCode, "MCQ", stem, opts, listOf(ansIdx), expl, opts.indices.associateWith { if (it == ansIdx) "Correct." else "Distractor." }, "Local Markdown", "", false, "USER_IMPORTED", 3, listOf("md")))
            } else if (lines.size >= 2) {
                fcs.add(FlashcardItem("IMP_MD_FC_$idx", defaultDomainId, "Imported Notes", "DEFINITION", lines.first().removePrefix("##").trim(), lines.drop(1).joinToString("\n"), "", listOf("md")))
            }
        }
        return ParsedImportPayload("Markdown/Text", qs, fcs, emptyList())
    }

    private fun parseApkgArchive(bytes: ByteArray): ParsedImportPayload {
        val fcs = mutableListOf<FlashcardItem>()
        ZipInputStream(ByteArrayInputStream(bytes)).use { zis ->
            var entry = zis.nextEntry
            while (entry != null) {
                if (entry.name.endsWith(".anki2") || entry.name.endsWith(".anki21")) {
                    val str = zis.readBytes().toString(Charsets.UTF_8)
                    var count = 0
                    for (m in Regex("([A-Za-z0-9][^\\x00-\\x1E]{4,220})\\x1F([A-Za-z0-9][^\\x00-\\x1E]{2,400})").findAll(str)) {
                        val f = m.groupValues[1].replace(Regex("<[^>]+>"), " ").trim()
                        val b = m.groupValues[2].replace(Regex("<[^>]+>"), " ").trim()
                        if (f.length >= 4 && b.length >= 2) {
                            fcs.add(FlashcardItem("IMP_APKG_${count++}", defaultDomainId, "Imported Anki Deck", "DEFINITION", f, b, "", listOf("anki")))
                            if (count >= 500) break
                        }
                    }
                }
                entry = zis.nextEntry
            }
        }
        return ParsedImportPayload("Anki (.apkg)", emptyList(), fcs, emptyList())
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
        return parseMarkdownQa(extracted.toString().ifBlank { rawStr.replace(Regex("[^\\x20-\\x7E\\n]"), " ") }).copy(format = "PDF Plain-Text")
    }
}
