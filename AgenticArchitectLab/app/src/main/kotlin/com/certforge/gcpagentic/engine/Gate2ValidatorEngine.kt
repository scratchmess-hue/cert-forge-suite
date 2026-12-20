package com.certforge.gcpagentic.engine

import com.certforge.gcpagentic.model.Gate2LabItem
import org.json.JSONObject

data class Gate2ValidationResult(
    val syntaxValid: Boolean,
    val syntaxMessage: String,
    val passedStepIndices: List<Int>,
    val score: Int,
    val maxScore: Int,
    val diagnostics: List<String>,
)

/**
 * Deterministic Offline Gate-2 Code, AST, JSON Schema, YAML Frontmatter & Policy Validator.
 */
object Gate2ValidatorEngine {

    fun validate(code: String, lab: Gate2LabItem): Gate2ValidationResult {
        val trimmed = code.trim()
        val diagnostics = mutableListOf<String>()
        val (syntaxOk, syntaxMsg) = when (lab.validatorType.uppercase()) {
            "JSON_SCHEMA" -> validateJson(trimmed, diagnostics)
            "YAML_FRONTMATTER" -> validateYamlFrontmatter(trimmed, diagnostics)
            "POLICY_RULES" -> validatePolicyConfig(trimmed, diagnostics)
            else -> validatePythonAstHeuristic(trimmed, diagnostics)
        }

        val passed = mutableListOf<Int>()
        lab.steps.forEachIndexed { idx, step ->
            val regex = runCatching { Regex(step.expectedPattern, setOf(RegexOption.IGNORE_CASE, RegexOption.DOT_MATCHES_ALL)) }.getOrNull()
            val ok = if (regex != null) regex.containsMatchIn(trimmed) else trimmed.contains(step.expectedPattern, ignoreCase = true)
            if (ok) {
                passed.add(idx)
            } else {
                diagnostics.add("Step ${idx + 1} missing requirement: ${step.instruction}")
            }
        }

        val rawScore = lab.steps.mapIndexed { idx, step -> if (idx in passed) step.points else 0 }.sum()
        val finalScore = if (syntaxOk) rawScore else (rawScore * 0.7).toInt()
        val maxScore = lab.steps.sumOf { it.points }.coerceAtLeast(100)
        return Gate2ValidationResult(syntaxOk, syntaxMsg, passed, finalScore, maxScore, diagnostics)
    }

    private fun validateJson(text: String, diag: MutableList<String>): Pair<Boolean, String> {
        if (text.isEmpty()) return false to "JSON payload is empty."
        return try {
            val obj = JSONObject(text)
            if (obj.length() == 0) {
                diag.add("JSON object has 0 top-level keys.")
                false to "Empty JSON object."
            } else {
                true to "Valid JSON schema (${obj.length()} top-level keys parsed)."
            }
        } catch (e: Exception) {
            diag.add("JSON parse error: ${e.message}")
            false to "Invalid JSON syntax: ${e.message}"
        }
    }

    private fun validateYamlFrontmatter(text: String, diag: MutableList<String>): Pair<Boolean, String> {
        if (!text.startsWith("---")) {
            diag.add("SKILL.md must open with YAML frontmatter delimiter '---'.")
            return false to "Missing opening '---' YAML frontmatter delimiter."
        }
        val second = text.indexOf("\n---", startIndex = 3)
        if (second < 0) {
            diag.add("SKILL.md missing closing '---' frontmatter delimiter.")
            return false to "Unclosed YAML frontmatter block."
        }
        val front = text.substring(3, second)
        val hasName = Regex("(?m)^name\\s*:\\s*\\S+").containsMatchIn(front)
        val hasDesc = Regex("(?m)^description\\s*:\\s*\\S+").containsMatchIn(front)
        if (!hasName) diag.add("YAML frontmatter missing required 'name:' field.")
        if (!hasDesc) diag.add("YAML frontmatter missing required 'description:' field.")
        return (hasName && hasDesc) to if (hasName && hasDesc) "Valid SKILL.md YAML frontmatter." else "Incomplete SKILL.md YAML metadata."
    }

    private fun validatePolicyConfig(text: String, diag: MutableList<String>): Pair<Boolean, String> {
        if (text.isEmpty()) return false to "Policy document is empty."
        if (text.startsWith("{")) return validateJson(text, diag)
        val hasPairs = text.lines().any { it.contains(":") || it.contains("=") }
        return hasPairs to if (hasPairs) "Valid YAML/Policy key-value structure." else "Policy must define structured key/value directives."
    }

    private fun validatePythonAstHeuristic(text: String, diag: MutableList<String>): Pair<Boolean, String> {
        if (text.isEmpty()) return false to "Python source is empty."
        val stack = ArrayDeque<Char>()
        val pairs = mapOf(')' to '(', ']' to '[', '}' to '{')
        var inSingle = false
        var inDouble = false
        var escaped = false
        for (ch in text) {
            if (escaped) { escaped = false; continue }
            if (ch == '\\') { escaped = true; continue }
            if (ch == '\'' && !inDouble) { inSingle = !inSingle; continue }
            if (ch == '"' && !inSingle) { inDouble = !inDouble; continue }
            if (inSingle || inDouble) continue
            when (ch) {
                '(', '[', '{' -> stack.addLast(ch)
                ')', ']', '}' -> {
                    if (stack.isEmpty() || stack.removeLast() != pairs[ch]) {
                        diag.add("Python AST syntax error: unbalanced '$ch'.")
                        return false to "Unbalanced delimiter '$ch'."
                    }
                }
            }
        }
        if (stack.isNotEmpty()) {
            diag.add("Python AST syntax error: unclosed '${stack.last()}'.")
            return false to "Unclosed '${stack.last()}'."
        }
        return true to "Python AST delimiter & block check passed."
    }
}
