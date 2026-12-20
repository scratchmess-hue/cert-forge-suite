package com.certforge.hcip5gcore.data

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import com.certforge.hcip5gcore.engine.ParsedImportPayload
import com.certforge.hcip5gcore.model.*
import org.json.JSONArray
import org.json.JSONObject
import java.io.File
import java.util.UUID

class Core5GRepository(private val context: Context) {
    private val dbFile: File by lazy { File(context.filesDir, "core5gforge_bank_v1.db") }
    private val db: SQLiteDatabase by lazy { openOrInstallDb() }

    private fun openOrInstallDb(): SQLiteDatabase {
        if (!dbFile.exists() || dbFile.length() < 4096L) {
            dbFile.parentFile?.mkdirs()
            context.assets.open("db/core5gforge_bank.db").use { inp ->
                dbFile.outputStream().use { out -> inp.copyTo(out) }
            }
        }
        val database = SQLiteDatabase.openDatabase(dbFile.absolutePath, null, SQLiteDatabase.OPEN_READWRITE)
        ensureUserTables(database)
        return database
    }

    private fun ensureUserTables(d: SQLiteDatabase) {
        d.execSQL(
            """
            CREATE TABLE IF NOT EXISTS user_card_state (
                card_id TEXT PRIMARY KEY,
                stability REAL NOT NULL DEFAULT 0.0,
                difficulty REAL NOT NULL DEFAULT 5.0,
                reps INTEGER NOT NULL DEFAULT 0,
                lapses INTEGER NOT NULL DEFAULT 0,
                due_epoch_ms INTEGER NOT NULL DEFAULT 0,
                last_review_ms INTEGER NOT NULL DEFAULT 0
            )
            """.trimIndent(),
        )
        d.execSQL(
            """
            CREATE TABLE IF NOT EXISTS user_question_stats (
                question_id TEXT PRIMARY KEY,
                attempts INTEGER NOT NULL DEFAULT 0,
                correct_count INTEGER NOT NULL DEFAULT 0,
                last_correct INTEGER NOT NULL DEFAULT 0,
                last_seen_ms INTEGER NOT NULL DEFAULT 0
            )
            """.trimIndent(),
        )
        d.execSQL(
            """
            CREATE TABLE IF NOT EXISTS user_lab_progress (
                lab_id TEXT PRIMARY KEY,
                best_score INTEGER NOT NULL DEFAULT 0,
                completed_ms INTEGER NOT NULL DEFAULT 0
            )
            """.trimIndent(),
        )
        d.execSQL(
            """
            CREATE TABLE IF NOT EXISTS user_lesson_done (
                lesson_id TEXT PRIMARY KEY,
                done_ms INTEGER NOT NULL DEFAULT 0
            )
            """.trimIndent(),
        )
    }

    fun getMeta(): Map<String, String> {
        val out = linkedMapOf<String, String>()
        db.rawQuery("SELECT key, value FROM meta", null).use { c ->
            while (c.moveToNext()) out[c.getString(0)] = c.getString(1)
        }
        return out
    }

    fun getDomains(): List<DomainInfo> {
        val list = mutableListOf<DomainInfo>()
        db.rawQuery("SELECT id, code, name, weight_pct, track, summary FROM domains ORDER BY weight_pct DESC, id ASC", null).use { c ->
            while (c.moveToNext()) {
                list.add(DomainInfo(c.getString(0), c.getString(1), c.getString(2), c.getInt(3), c.getString(4), c.getString(5)))
            }
        }
        return list
    }

    fun getDomainMastery(): List<DomainMastery> {
        val domains = getDomains()
        return domains.map { dom ->
            val tot = scalarInt("SELECT count(*) FROM questions WHERE domain_id=?", arrayOf(dom.id))
            val att = scalarInt(
                "SELECT count(*) FROM user_question_stats s JOIN questions q ON q.id=s.question_id WHERE q.domain_id=? AND s.attempts>0",
                arrayOf(dom.id),
            )
            val cor = scalarInt(
                "SELECT count(*) FROM user_question_stats s JOIN questions q ON q.id=s.question_id WHERE q.domain_id=? AND s.last_correct=1",
                arrayOf(dom.id),
            )
            DomainMastery(dom, tot, att, cor)
        }
    }

    fun getLessons(domainId: String? = null): List<LessonItem> {
        val doneSet = mutableSetOf<String>()
        db.rawQuery("SELECT lesson_id FROM user_lesson_done", null).use { c ->
            while (c.moveToNext()) doneSet.add(c.getString(0))
        }
        val sql = if (domainId.isNullOrBlank() || domainId == "ALL") {
            "SELECT id, domain_id, track, chapter_num, title, reading_min, content_md, code_example, diagram_type, exam_callout, checkpoint_q, checkpoint_a FROM lessons ORDER BY chapter_num ASC"
        } else {
            "SELECT id, domain_id, track, chapter_num, title, reading_min, content_md, code_example, diagram_type, exam_callout, checkpoint_q, checkpoint_a FROM lessons WHERE domain_id=? ORDER BY chapter_num ASC"
        }
        val args = if (domainId.isNullOrBlank() || domainId == "ALL") null else arrayOf(domainId)
        val out = mutableListOf<LessonItem>()
        db.rawQuery(sql, args).use { c ->
            while (c.moveToNext()) {
                val id = c.getString(0)
                out.add(
                    LessonItem(
                        id, c.getString(1), c.getString(2), c.getInt(3), c.getString(4),
                        c.getInt(5), c.getString(6), c.getString(7), c.getString(8),
                        c.getString(9), c.getString(10), c.getString(11), id in doneSet,
                    ),
                )
            }
        }
        return out
    }

    fun toggleLessonComplete(lessonId: String, done: Boolean) {
        if (done) {
            val cv = ContentValues().apply {
                put("lesson_id", lessonId)
                put("done_ms", System.currentTimeMillis())
            }
            db.insertWithOnConflict("user_lesson_done", null, cv, SQLiteDatabase.CONFLICT_REPLACE)
        } else {
            db.delete("user_lesson_done", "lesson_id=?", arrayOf(lessonId))
        }
    }

    fun getQuestions(domainId: String? = null, limit: Int = 200): List<QuestionItem> {
        val sql = if (domainId.isNullOrBlank() || domainId == "ALL") {
            "SELECT id, domain_id, track, paper_code, item_type, stem, options_json, correct_indices_json, explanation_right, distractor_analysis_json, official_citation, community_trap_warning, community_key_corrected, provenance, difficulty, tags FROM questions LIMIT ?"
        } else {
            "SELECT id, domain_id, track, paper_code, item_type, stem, options_json, correct_indices_json, explanation_right, distractor_analysis_json, official_citation, community_trap_warning, community_key_corrected, provenance, difficulty, tags FROM questions WHERE domain_id=? LIMIT ?"
        }
        val args = if (domainId.isNullOrBlank() || domainId == "ALL") arrayOf(limit.toString()) else arrayOf(domainId, limit.toString())
        return queryQuestions(sql, args)
    }

    fun getPunisherQuestions(limit: Int = 35): List<QuestionItem> {
        val sql = """
            SELECT q.id, q.domain_id, q.track, q.paper_code, q.item_type, q.stem, q.options_json,
                   q.correct_indices_json, q.explanation_right, q.distractor_analysis_json,
                   q.official_citation, q.community_trap_warning, q.community_key_corrected,
                   q.provenance, q.difficulty, q.tags
            FROM questions q
            LEFT JOIN user_question_stats s ON s.question_id = q.id
            WHERE s.question_id IS NULL OR s.last_correct = 0
            ORDER BY CASE WHEN s.last_correct = 0 THEN 0 ELSE 1 END, q.difficulty DESC
            LIMIT ?
        """.trimIndent()
        return queryQuestions(sql, arrayOf(limit.toString()))
    }

    private fun queryQuestions(sql: String, args: Array<String>?): List<QuestionItem> {
        val out = mutableListOf<QuestionItem>()
        db.rawQuery(sql, args).use { c ->
            while (c.moveToNext()) {
                val opts = jsonToStringList(c.getString(6))
                val corr = jsonToIntList(c.getString(7))
                val dist = jsonToIntStringMap(c.getString(9))
                val tags = c.getString(15).split(',').map { it.trim() }.filter { it.isNotEmpty() }
                out.add(
                    QuestionItem(
                        c.getString(0), c.getString(1), c.getString(2), c.getString(3), c.getString(4),
                        c.getString(5), opts, corr, c.getString(8), dist, c.getString(10),
                        c.getString(11), c.getInt(12) == 1, c.getString(13), c.getInt(14), tags,
                    ),
                )
            }
        }
        return out
    }

    fun recordQuestionAttempt(questionId: String, correct: Boolean) {
        var attempts = 0
        var correctCnt = 0
        db.rawQuery("SELECT attempts, correct_count FROM user_question_stats WHERE question_id=?", arrayOf(questionId)).use { c ->
            if (c.moveToFirst()) {
                attempts = c.getInt(0)
                correctCnt = c.getInt(1)
            }
        }
        val cv = ContentValues().apply {
            put("question_id", questionId)
            put("attempts", attempts + 1)
            put("correct_count", correctCnt + if (correct) 1 else 0)
            put("last_correct", if (correct) 1 else 0)
            put("last_seen_ms", System.currentTimeMillis())
        }
        db.insertWithOnConflict("user_question_stats", null, cv, SQLiteDatabase.CONFLICT_REPLACE)
    }

    fun getLabs(): List<LabItem> {
        val scores = mutableMapOf<String, Int>()
        db.rawQuery("SELECT lab_id, best_score FROM user_lab_progress", null).use { c ->
            while (c.moveToNext()) scores[c.getString(0)] = c.getInt(1)
        }
        val out = mutableListOf<LabItem>()
        db.rawQuery(
            "SELECT id, domain_id, track, title, mode, difficulty, time_limit_min, scenario_md, initial_state_json, steps_json, hint, solution_md FROM labs ORDER BY id ASC",
            null,
        ).use { c ->
            while (c.moveToNext()) {
                val id = c.getString(0)
                val initJson = c.getString(8)
                val neType = runCatching { JSONObject(initJson).optString("ne_type", "UNC") }.getOrDefault("UNC")
                val steps = parseLabSteps(c.getString(9))
                out.add(
                    LabItem(
                        id, c.getString(1), c.getString(2), c.getString(3), c.getString(4),
                        c.getInt(5), c.getInt(6), c.getString(7), neType, initJson, steps,
                        c.getString(10), c.getString(11), scores[id] ?: 0,
                    ),
                )
            }
        }
        return out
    }

    fun saveLabScore(labId: String, score: Int) {
        val prev = scalarInt("SELECT best_score FROM user_lab_progress WHERE lab_id=?", arrayOf(labId))
        if (score >= prev) {
            val cv = ContentValues().apply {
                put("lab_id", labId)
                put("best_score", score)
                put("completed_ms", System.currentTimeMillis())
            }
            db.insertWithOnConflict("user_lab_progress", null, cv, SQLiteDatabase.CONFLICT_REPLACE)
        }
    }

    fun getCheatsheets(): List<CheatsheetItem> {
        val out = mutableListOf<CheatsheetItem>()
        db.rawQuery("SELECT id, domain_id, category, title, headers_json, rows_json, notes_md FROM cheatsheets ORDER BY id ASC", null).use { c ->
            while (c.moveToNext()) {
                out.add(
                    CheatsheetItem(
                        c.getString(0), c.getString(1), c.getString(2), c.getString(3),
                        jsonToStringList(c.getString(4)), jsonToMatrix(c.getString(5)), c.getString(6),
                    ),
                )
            }
        }
        return out
    }

    fun getDeckNames(): List<String> {
        val out = mutableListOf<String>()
        db.rawQuery("SELECT DISTINCT deck_name FROM flashcards ORDER BY deck_name ASC", null).use { c ->
            while (c.moveToNext()) out.add(c.getString(0))
        }
        return out
    }

    fun getFlashcards(deckName: String? = null): List<FlashcardItem> {
        val sql = if (deckName.isNullOrBlank() || deckName == "ALL") {
            "SELECT id, domain_id, deck_name, card_type, front, back, hint, tags FROM flashcards ORDER BY id ASC"
        } else {
            "SELECT id, domain_id, deck_name, card_type, front, back, hint, tags FROM flashcards WHERE deck_name=? ORDER BY id ASC"
        }
        val args = if (deckName.isNullOrBlank() || deckName == "ALL") null else arrayOf(deckName)
        val out = mutableListOf<FlashcardItem>()
        db.rawQuery(sql, args).use { c ->
            while (c.moveToNext()) {
                out.add(
                    FlashcardItem(
                        c.getString(0), c.getString(1), c.getString(2), c.getString(3),
                        c.getString(4), c.getString(5), c.getString(6),
                        c.getString(7).split(',').filter { it.isNotBlank() },
                    ),
                )
            }
        }
        return out
    }

    fun getFsrsState(cardId: String): FsrsCardState {
        db.rawQuery(
            "SELECT stability, difficulty, reps, lapses, due_epoch_ms, last_review_ms FROM user_card_state WHERE card_id=?",
            arrayOf(cardId),
        ).use { c ->
            if (c.moveToFirst()) {
                return FsrsCardState(cardId, c.getDouble(0), c.getDouble(1), c.getInt(2), c.getInt(3), c.getLong(4), c.getLong(5))
            }
        }
        return FsrsCardState(cardId)
    }

    fun saveFsrsState(state: FsrsCardState) {
        val cv = ContentValues().apply {
            put("card_id", state.cardId)
            put("stability", state.stability)
            put("difficulty", state.difficulty)
            put("reps", state.reps)
            put("lapses", state.lapses)
            put("due_epoch_ms", state.dueEpochMs)
            put("last_review_ms", state.lastReviewMs)
        }
        db.insertWithOnConflict("user_card_state", null, cv, SQLiteDatabase.CONFLICT_REPLACE)
    }

    fun getDueFlashcardCount(nowMs: Long = System.currentTimeMillis()): Int {
        return scalarInt(
            "SELECT count(*) FROM flashcards f LEFT JOIN user_card_state s ON s.card_id=f.id WHERE s.card_id IS NULL OR s.due_epoch_ms <= ?",
            arrayOf(nowMs.toString()),
        )
    }

    fun getCramVault(category: String? = null): List<CramItem> {
        val sql = if (category.isNullOrBlank() || category == "ALL") {
            "SELECT id, category, rank_order, title, body_md, mnemonic, is_2026_delta FROM cram_vault ORDER BY rank_order ASC"
        } else {
            "SELECT id, category, rank_order, title, body_md, mnemonic, is_2026_delta FROM cram_vault WHERE category=? ORDER BY rank_order ASC"
        }
        val args = if (category.isNullOrBlank() || category == "ALL") null else arrayOf(category)
        val out = mutableListOf<CramItem>()
        db.rawQuery(sql, args).use { c ->
            while (c.moveToNext()) {
                out.add(CramItem(c.getString(0), c.getString(1), c.getInt(2), c.getString(3), c.getString(4), c.getString(5), c.getInt(6) == 1))
            }
        }
        return out
    }

    fun saveQuestionToCramVault(q: QuestionItem) {
        val cv = ContentValues().apply {
            put("id", "SAVED_${q.id}")
            put("category", "EXAM_TRAP")
            put("rank_order", 0)
            put("title", "Saved Trap: ${q.stem.take(72)}")
            put("body_md", "${q.explanationRight}\n\nProof: ${q.officialCitation}")
            put("mnemonic", q.communityTrapWarning.ifBlank { q.officialCitation })
            put("is_2026_delta", 0)
        }
        db.insertWithOnConflict("cram_vault", null, cv, SQLiteDatabase.CONFLICT_REPLACE)
    }

    fun generateFlashcardFromQuestion(q: QuestionItem) {
        val correctText = q.correctIndices.mapNotNull { q.options.getOrNull(it) }.joinToString(" | ")
        val cv = ContentValues().apply {
            put("id", "GEN_FC_${q.id}")
            put("domain_id", q.domainId)
            put("deck_name", "Forensic Generated Deck")
            put("card_type", "SYMPTOM_CAUSE")
            put("front", q.stem)
            put("back", "$correctText\n\n${q.explanationRight}\n[${q.officialCitation}]")
            put("hint", q.communityTrapWarning.ifBlank { q.officialCitation })
            put("tags", "generated,${q.domainId}")
        }
        db.insertWithOnConflict("flashcards", null, cv, SQLiteDatabase.CONFLICT_REPLACE)
    }

    fun importPayload(payload: ParsedImportPayload): ImportSummary {
        var qAdded = 0
        var fcAdded = 0
        db.beginTransaction()
        try {
            for (q in payload.questions) {
                val cv = ContentValues().apply {
                    put("id", q.id.ifBlank { "USR_${UUID.randomUUID().toString().take(8)}" })
                    put("domain_id", q.domainId)
                    put("track", q.track)
                    put("paper_code", q.paperCode)
                    put("item_type", q.itemType)
                    put("stem", q.stem)
                    put("options_json", JSONArray(q.options).toString())
                    put("correct_indices_json", JSONArray(q.correctIndices).toString())
                    put("explanation_right", q.explanationRight)
                    val dObj = JSONObject()
                    q.distractorAnalysis.forEach { (k, v) -> dObj.put(k.toString(), v) }
                    put("distractor_analysis_json", dObj.toString())
                    put("official_citation", q.officialCitation)
                    put("community_trap_warning", q.communityTrapWarning)
                    put("community_key_corrected", if (q.communityKeyCorrected) 1 else 0)
                    put("provenance", "USER_IMPORTED")
                    put("difficulty", q.difficulty)
                    put("tags", q.tags.joinToString(","))
                }
                if (db.insertWithOnConflict("questions", null, cv, SQLiteDatabase.CONFLICT_REPLACE) > 0) qAdded++
            }
            for (fc in payload.flashcards) {
                val cv = ContentValues().apply {
                    put("id", fc.id.ifBlank { "USR_FC_${UUID.randomUUID().toString().take(8)}" })
                    put("domain_id", fc.domainId)
                    put("deck_name", fc.deckName)
                    put("card_type", fc.cardType)
                    put("front", fc.front)
                    put("back", fc.back)
                    put("hint", fc.hint)
                    put("tags", fc.tags.joinToString(","))
                }
                if (db.insertWithOnConflict("flashcards", null, cv, SQLiteDatabase.CONFLICT_REPLACE) > 0) fcAdded++
            }
            db.setTransactionSuccessful()
        } finally {
            db.endTransaction()
        }
        return ImportSummary(payload.format, qAdded, fcAdded, payload.warnings)
    }

    fun searchAll(query: String): List<SearchResultItem> {
        val clean = query.trim()
        if (clean.length < 2) return emptyList()
        val ftsAttempt = runCatching {
            val out = mutableListOf<SearchResultItem>()
            val token = clean.replace("\"", "").split(Regex("\\s+")).joinToString(" ") { "$it*" }
            db.rawQuery(
                "SELECT entity_type, entity_id, title, substr(body, 1, 140) FROM search_index_fts5 WHERE search_index_fts5 MATCH ? LIMIT 30",
                arrayOf(token),
            ).use { c ->
                while (c.moveToNext()) out.add(SearchResultItem(c.getString(0), c.getString(1), c.getString(2), c.getString(3)))
            }
            out
        }.getOrNull()
        if (!ftsAttempt.isNullOrEmpty()) return ftsAttempt

        // Safe LIKE fallback for Android OEM ROMs without FTS5 module
        val out = mutableListOf<SearchResultItem>()
        val pat = "%$clean%"
        db.rawQuery("SELECT id, title, substr(content_md, 1, 140) FROM lessons WHERE title LIKE ? OR content_md LIKE ? LIMIT 10", arrayOf(pat, pat)).use { c ->
            while (c.moveToNext()) out.add(SearchResultItem("lesson", c.getString(0), c.getString(1), c.getString(2)))
        }
        db.rawQuery("SELECT id, substr(stem, 1, 120), substr(explanation_right, 1, 140) FROM questions WHERE stem LIKE ? OR explanation_right LIKE ? LIMIT 10", arrayOf(pat, pat)).use { c ->
            while (c.moveToNext()) out.add(SearchResultItem("question", c.getString(0), c.getString(1), c.getString(2)))
        }
        db.rawQuery("SELECT id, title, substr(body_md, 1, 140) FROM cram_vault WHERE title LIKE ? OR body_md LIKE ? LIMIT 10", arrayOf(pat, pat)).use { c ->
            while (c.moveToNext()) out.add(SearchResultItem("cram", c.getString(0), c.getString(1), c.getString(2)))
        }
        return out
    }

    private fun scalarInt(sql: String, args: Array<String>? = null): Int {
        db.rawQuery(sql, args).use { c ->
            return if (c.moveToFirst()) c.getInt(0) else 0
        }
    }

    private fun jsonToStringList(raw: String): List<String> = runCatching {
        val arr = JSONArray(raw)
        (0 until arr.length()).map { arr.optString(it) }
    }.getOrDefault(emptyList())

    private fun jsonToIntList(raw: String): List<Int> = runCatching {
        val arr = JSONArray(raw)
        (0 until arr.length()).map { arr.optInt(it) }
    }.getOrDefault(listOf(0))

    private fun jsonToIntStringMap(raw: String): Map<Int, String> = runCatching {
        val obj = JSONObject(raw)
        val map = linkedMapOf<Int, String>()
        val keys = obj.keys()
        while (keys.hasNext()) {
            val k = keys.next()
            k.toIntOrNull()?.let { map[it] = obj.optString(k) }
        }
        map
    }.getOrDefault(emptyMap())

    private fun jsonToMatrix(raw: String): List<List<String>> = runCatching {
        val arr = JSONArray(raw)
        (0 until arr.length()).map { i ->
            val inner = arr.optJSONArray(i)
            if (inner != null) (0 until inner.length()).map { j -> inner.optString(j) } else emptyList()
        }
    }.getOrDefault(emptyList())

    private fun parseLabSteps(raw: String): List<LabStep> = runCatching {
        val arr = JSONArray(raw)
        (0 until arr.length()).mapNotNull { i ->
            val o = arr.optJSONObject(i) ?: return@mapNotNull null
            LabStep(
                instruction = o.optString("instruction"),
                expectedPattern = o.optString("expected_pattern"),
                hint = o.optString("hint"),
                points = o.optInt("points", 25),
            )
        }
    }.getOrDefault(emptyList())
}
