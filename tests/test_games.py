"""Tests für die Spiellogik (game_engine.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from app.game_engine import (
    SCENARIOS,
    gd_ai_move,
    gd_final_result,
    gd_play_round,
    trust_ai_return,
    trust_final_result,
    ultimatum_ai_response,
    ultimatum_score,
    verhandlung_ai_offer,
    verhandlung_score,
)


# ---------------------------------------------------------------------------
# Gefangenendilemma
# ---------------------------------------------------------------------------

class TestGefangenendilemma:
    def test_tit_for_tat_first_move_cooperates(self):
        assert gd_ai_move("tit_for_tat", []) == "C"

    def test_tit_for_tat_mirrors_last_move(self):
        history = [{"player": "D", "ai": "C", "player_score": 5, "ai_score": 0, "round": 1,
                    "player_label": "V", "ai_label": "K"}]
        assert gd_ai_move("tit_for_tat", history) == "D"

    def test_always_cooperate(self):
        assert gd_ai_move("always_cooperate", [{"player": "D"}]) == "C"

    def test_always_defect(self):
        assert gd_ai_move("always_defect", []) == "D"

    def test_grim_trigger_triggers_on_defect(self):
        history = [{"player": "D"}]
        assert gd_ai_move("grim_trigger", history) == "D"

    def test_grim_trigger_cooperates_without_defect(self):
        history = [{"player": "C"}]
        assert gd_ai_move("grim_trigger", history) == "C"

    def test_play_round_payoff_cc(self):
        result = gd_play_round("C", "always_cooperate", [])
        assert result["player_score"] == 3
        assert result["ai_score"] == 3

    def test_play_round_payoff_cd(self):
        result = gd_play_round("C", "always_defect", [])
        assert result["player_score"] == 0
        assert result["ai_score"] == 5

    def test_play_round_payoff_dc(self):
        result = gd_play_round("D", "always_cooperate", [])
        assert result["player_score"] == 5
        assert result["ai_score"] == 0

    def test_play_round_payoff_dd(self):
        result = gd_play_round("D", "always_defect", [])
        assert result["player_score"] == 1
        assert result["ai_score"] == 1

    def test_final_result_win(self):
        history = [{"player_score": 5, "ai_score": 0, "player": "D"} for _ in range(10)]
        result = gd_final_result(history)
        assert result["result"] == "win"
        assert result["player_total"] == 50
        assert result["cooperation_rate"] == 0

    def test_final_result_draw(self):
        history = [{"player_score": 3, "ai_score": 3, "player": "C"} for _ in range(10)]
        result = gd_final_result(history)
        assert result["result"] == "draw"
        assert result["cooperation_rate"] == 100


# ---------------------------------------------------------------------------
# Ultimatumspiel
# ---------------------------------------------------------------------------

class TestUltimatumspiel:
    def test_fair_ai_accepts_above_40(self):
        result = ultimatum_ai_response(45, "fair", 0)
        assert result["accepts"] is True

    def test_fair_ai_rejects_below_40(self):
        result = ultimatum_ai_response(35, "fair", 0)
        assert result["accepts"] is False

    def test_strict_ai_rejects_below_50(self):
        result = ultimatum_ai_response(45, "strict", 0)
        assert result["accepts"] is False

    def test_strict_ai_accepts_50(self):
        result = ultimatum_ai_response(50, "strict", 0)
        assert result["accepts"] is True

    def test_score_proposer_accepted(self):
        p, ai = ultimatum_score(40, True, is_proposer=True)
        assert p == 60
        assert ai == 40

    def test_score_rejected(self):
        p, ai = ultimatum_score(40, False, is_proposer=True)
        assert p == 0
        assert ai == 0

    def test_ai_response_has_reason(self):
        result = ultimatum_ai_response(50, "fair", 0)
        assert isinstance(result["reason"], str)
        assert len(result["reason"]) > 0


# ---------------------------------------------------------------------------
# Vertrauensspiel
# ---------------------------------------------------------------------------

class TestVertrauensspiel:
    def test_reciprocal_returns_positive(self):
        result = trust_ai_return(5, "reciprocal")
        assert result["returned"] > 0
        assert result["pot"] == 15

    def test_selfish_returns_little(self):
        result = trust_ai_return(10, "selfish")
        # Egoistisch: gibt max 20% zurück
        assert result["returned"] <= result["pot"] * 0.25

    def test_cooperative_returns_over_half(self):
        result = trust_ai_return(10, "cooperative")
        assert result["returned"] >= result["pot"] * 0.5

    def test_zero_investment(self):
        result = trust_ai_return(0, "reciprocal")
        assert result["pot"] == 0
        assert result["returned"] == 0

    def test_final_result_structure(self):
        history = [trust_ai_return(5, "reciprocal") for _ in range(8)]
        final = trust_final_result(history)
        assert "trust_rate" in final
        assert "result" in final
        assert final["trust_rate"] >= 0


# ---------------------------------------------------------------------------
# Verhandlungssimulation
# ---------------------------------------------------------------------------

class TestVerhandlungssimulation:
    def test_scenarios_exist(self):
        assert "gehalt" in SCENARIOS
        assert "auto" in SCENARIOS
        assert "projekt" in SCENARIOS

    def test_ai_offer_within_range(self):
        sc = SCENARIOS["gehalt"]
        result = verhandlung_ai_offer(sc, 0, None)
        assert sc["min_value"] <= result["offer"] <= sc["max_value"]

    def test_score_above_batna(self):
        sc = SCENARIOS["gehalt"]
        final_price = sc["player_batna"] + 5000
        result = verhandlung_score(sc, final_price, 1)
        assert result["score"] > 0
        assert result["grade"] in ("A", "B", "C", "D")

    def test_score_at_batna_is_zero(self):
        sc = SCENARIOS["gehalt"]
        result = verhandlung_score(sc, sc["player_batna"], 1)
        assert result["score"] == 0

    def test_deal_detection_on_close_offers(self):
        sc = SCENARIOS["gehalt"]
        # Wenn der Spieler sehr nah am KI-Angebot ist, soll Deal ausgelöst werden
        result = verhandlung_ai_offer(sc, 2, sc["player_batna"] + 2000)
        # Kein Crash, Ergebnis hat korrekte Struktur
        assert "offer" in result
        assert "deal" in result


# ---------------------------------------------------------------------------
# Nim (Sprague-Grundy)
# ---------------------------------------------------------------------------

from app.game_engine import (
    nim_optimal_move,
    nim_ai_move,
    nim_apply_move,
    nim_is_game_over,
    nim_process_turn,
    nim_final_result,
)


class TestNim:
    def test_optimal_move_zeroes_nim_sum(self):
        """Nach einem optimalen Zug muss die XOR-Summe 0 sein."""
        piles = [3, 4, 5]  # 3 ⊕ 4 ⊕ 5 = 2 → Gewinnposition
        idx, amount = nim_optimal_move(piles)
        new = nim_apply_move(piles, idx, amount)
        nim_sum = 0
        for p in new:
            nim_sum ^= p
        assert nim_sum == 0

    def test_optimal_move_losing_position_does_something(self):
        """Aus einer Verlustposition heraus macht optimal irgendeinen Zug."""
        piles = [2, 2, 0]  # XOR = 0 → Verlustposition
        idx, amount = nim_optimal_move(piles)
        assert amount >= 1
        assert piles[idx] >= amount

    def test_apply_move_reduces_pile(self):
        new = nim_apply_move([3, 4, 5], 1, 2)
        assert new == [3, 2, 5]

    def test_apply_move_cannot_go_negative(self):
        new = nim_apply_move([1, 2, 3], 2, 10)
        assert new == [1, 2, 0]

    def test_is_game_over(self):
        assert nim_is_game_over([0, 0, 0])
        assert not nim_is_game_over([0, 1, 0])

    def test_process_turn_player_takes_last_stone(self):
        """Wenn der Spieler den letzten Stein nimmt, gewinnt er sofort."""
        res = nim_process_turn([0, 0, 1], 2, 1, "random", [], "player")
        assert res["game_over"] is True
        assert res["winner"] == "player"

    def test_process_turn_invalid_amount(self):
        res = nim_process_turn([3, 4, 5], 0, 10, "random", [], "player")
        assert "error" in res

    def test_process_turn_invalid_pile(self):
        res = nim_process_turn([3, 4, 5], 7, 1, "random", [], "player")
        assert "error" in res

    def test_ai_perfect_from_winning_position(self):
        """Perfekte KI macht aus Gewinnposition immer Nim-Summe = 0."""
        piles = [3, 4, 5]
        idx, amount = nim_ai_move("perfect", piles)
        new = nim_apply_move(piles, idx, amount)
        xor = 0
        for p in new:
            xor ^= p
        assert xor == 0

    def test_greedy_ai_clears_largest_pile(self):
        idx, amount = nim_ai_move("greedy", [2, 7, 3])
        assert idx == 1 and amount == 7

    def test_cautious_ai_takes_one(self):
        idx, amount = nim_ai_move("cautious", [2, 7, 3])
        assert amount == 1

    def test_final_result_counts_wins(self):
        history = [
            {"winner": "player", "moves": []},
            {"winner": "player", "moves": []},
            {"winner": "ai", "moves": []},
            {"winner": "player", "moves": []},
            {"winner": "ai", "moves": []},
        ]
        result = nim_final_result(history)
        assert result["player_wins"] == 3
        assert result["ai_wins"] == 2
        assert result["result"] == "win"

    def test_final_result_loss(self):
        history = [{"winner": "ai", "moves": []} for _ in range(5)]
        result = nim_final_result(history)
        assert result["result"] == "loss"
