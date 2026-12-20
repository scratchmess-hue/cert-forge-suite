package com.certforge.hcip5gcore.engine

import com.certforge.hcip5gcore.model.FsrsCardState
import kotlin.math.exp
import kotlin.math.max
import kotlin.math.min
import kotlin.math.pow
import kotlin.math.roundToLong

enum class FsrsRating(val grade: Int, val label: String) {
    AGAIN(1, "Again"),
    HARD(2, "Hard"),
    GOOD(3, "Good"),
    EASY(4, "Easy"),
}

/**
 * Deterministic Free Spaced Repetition Scheduler (FSRS-4.5 simplified default weights).
 */
class FsrsEngine {
    private val w = doubleArrayOf(
        0.4072, 1.1829, 3.1262, 15.4722, // initial stability S0(1..4)
        7.2102, 0.5316, 1.0651, 0.0234,
        1.616, 0.1544, 1.0824, 1.9813,
        0.0953, 0.2975, 2.2042, 0.2407,
        2.9466, 0.5034, 0.6567,
    )
    private val targetRetention = 0.90

    fun retrievability(elapsedDays: Double, stability: Double): Double {
        if (stability <= 0.0) return 0.0
        val factor = 19.0 / 81.0
        return (1.0 + factor * (elapsedDays / stability)).pow(-0.5)
    }

    fun nextIntervalDays(stability: Double): Double {
        val factor = 19.0 / 81.0
        val interval = (stability / factor) * (targetRetention.pow(-2.0) - 1.0)
        return max(1.0, min(3650.0, interval))
    }

    fun previewIntervalLabel(state: FsrsCardState, rating: FsrsRating, nowMs: Long): String {
        val next = schedule(state, rating, nowMs)
        val diffMin = max(1L, (next.dueEpochMs - nowMs) / 60_000L)
        return when {
            diffMin < 60 -> "${diffMin}m"
            diffMin < 1440 -> "${diffMin / 60}h"
            else -> "${(diffMin / 1440.0).roundToLong()}d"
        }
    }

    fun schedule(state: FsrsCardState, rating: FsrsRating, nowMs: Long): FsrsCardState {
        val g = rating.grade
        if (state.reps == 0) {
            val s0 = w[g - 1]
            val d0 = clampDifficulty(w[4] - exp(w[5] * (g - 1)) + 1.0)
            val delayMs = if (rating == FsrsRating.AGAIN) {
                10 * 60_000L
            } else {
                (nextIntervalDays(s0) * 86_400_000.0).roundToLong()
            }
            return state.copy(
                stability = s0,
                difficulty = d0,
                reps = 1,
                lapses = if (rating == FsrsRating.AGAIN) state.lapses + 1 else state.lapses,
                dueEpochMs = nowMs + delayMs,
                lastReviewMs = nowMs,
            )
        }

        val elapsedDays = max(0.0, (nowMs - state.lastReviewMs) / 86_400_000.0)
        val r = retrievability(elapsedDays, state.stability)
        val nextD = clampDifficulty(state.difficulty - w[6] * (g - 3.0))

        val nextS: Double
        val delayMs: Long
        if (rating == FsrsRating.AGAIN) {
            nextS = max(
                0.2,
                w[11] * nextD.pow(-w[12]) * ((state.stability + 1.0).pow(w[13]) - 1.0) * exp(w[14] * (1.0 - r)),
            )
            delayMs = 10 * 60_000L
        } else {
            val hardPenalty = if (rating == FsrsRating.HARD) w[15] else 1.0
            val easyBonus = if (rating == FsrsRating.EASY) w[16] else 1.0
            val gain = exp(w[8]) * (11.0 - nextD) * state.stability.pow(-w[9]) *
                (exp(w[10] * (1.0 - r)) - 1.0) * hardPenalty * easyBonus
            nextS = max(0.5, state.stability * (1.0 + gain))
            delayMs = (nextIntervalDays(nextS) * 86_400_000.0).roundToLong()
        }

        return state.copy(
            stability = nextS,
            difficulty = nextD,
            reps = state.reps + 1,
            lapses = if (rating == FsrsRating.AGAIN) state.lapses + 1 else state.lapses,
            dueEpochMs = nowMs + delayMs,
            lastReviewMs = nowMs,
        )
    }

    private fun clampDifficulty(d: Double): Double = max(1.0, min(10.0, d))
}
