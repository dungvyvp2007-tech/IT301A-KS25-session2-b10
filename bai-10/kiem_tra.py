"""Script kiểm thử tự động 8 mục cho bảng xếp hạng Liên Quân Mobile."""

from __future__ import annotations

import random
import subprocess
import sys
import time

from xep_hang import (
    benchmark,
    make_big_players,
    make_players,
    rank_fast,
    rank_slow,
    top_fast,
    top_slow,
    update_score,
)


def test_1_sample_tie_order() -> None:
    players = make_players()
    top6 = top_fast(players, 6)
    assert [p[0] for p in top6] == [
        "ShadowFox",
        "KiraVN",
        "Tí Nị",
        "Bông",
        "Zed99",
        "MèoMun",
    ]
    assert rank_fast(players, "kiravn") == (2, 6)


def test_2_match_slow_on_200_random_lists() -> None:
    rng = random.Random(2026)
    for _ in range(200):
        n = rng.randint(0, 60)
        # Tạo nhiều điểm trùng lặp để kiểm tra bẫy bằng điểm
        sample_list = [
            [f"P_{i}", rng.choice([1000, 1200, 1500, 1500, 1800])]
            for i in range(n)
        ]
        snapshot = [row[:] for row in sample_list]
        k = rng.randint(0, 80)

        assert top_fast(sample_list, k) == top_slow(sample_list, k)
        for p_name, _ in sample_list:
            assert rank_fast(sample_list, p_name) == rank_slow(sample_list, p_name)
        assert sample_list == snapshot


def test_3_edge_k_large_and_empty() -> None:
    players = make_players()
    assert len(top_fast(players, 999)) == 6
    assert top_fast([], 5) == []
    assert top_fast(players, 0) == []


def test_4_score_floor_at_zero() -> None:
    players = [["TestPro", 30]]
    name, new_score, rank_pos, total = update_score(players, "testpro", "-100")
    assert (name, new_score, rank_pos, total) == ("TestPro", 0, 1, 1)


def test_5_invalid_inputs_and_not_found() -> None:
    players = make_players()
    snapshot = [row[:] for row in players]

    for bad_name in ["GhostUser", ""]:
        try:
            rank_fast(players, bad_name)
            assert False, "Phải báo lỗi không tìm thấy người chơi"
        except ValueError as exc:
            assert str(exc) == "Lỗi: Không tìm thấy người chơi."

    for bad_delta in [-101, 101, "abc", 1.5, True]:
        try:
            update_score(players, "Zed99", bad_delta)
            assert False, "Phải báo lỗi điểm trận"
        except ValueError as exc:
            assert str(exc) == "Lỗi: Điểm trận phải là số nguyên từ -100 đến 100."

    assert players == snapshot


def test_6_does_not_mutate_registration_order() -> None:
    players = make_players()
    before = [row[:] for row in players]
    _ = top_fast(players, 3)
    _ = rank_fast(players, "MèoMun")
    assert players == before


def test_7_200k_players_under_2_seconds() -> None:
    big_200k = make_big_players(200_000)
    start = time.perf_counter()
    res = rank_fast(big_200k, "Player_199999")
    elapsed = time.perf_counter() - start
    assert res[1] == 200_000
    assert elapsed < 2.0, f"Tra hạng 200k quá lâu: {elapsed:.3f}s"

    bench_data = benchmark()
    assert [row[0] for row in bench_data] == [500, 1_000, 2_000]


def test_8_cli_end_to_end() -> None:
    scripted_input = (
        "\n".join(
            [
                "7",          # Menu chính sai
                "1",          # Xem top k
                "0",          # k sai
                "1",          # Xem top k
                "6",          # Top 6
                "3",          # Tra cứu hạng
                "kiravn",     # KiraVN
                "3",          # Tra cứu hạng
                "khong_co",   # Tên sai
                "2",          # Cập nhật điểm
                "zed99",      # Zed99
                "+25",        # +25 -> 2005 điểm
                "2",          # Cập nhật điểm
                "zed99",      # Zed99
                "+500",       # Ngoài -100..100
                "5",          # Thoát
            ]
        )
        + "\n"
    )

    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=scripted_input,
        text=True,
        capture_output=True,
        check=True,
    )
    out = proc.stdout
    assert "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." in out
    assert "Lỗi: Số người phải là số nguyên dương" in out
    assert "Hạng của KiraVN: 2/6 (2350 điểm)." in out
    assert "Lỗi: Không tìm thấy người chơi." in out
    assert "Zed99 có 2005 điểm, hạng 4/6." in out
    assert "Lỗi: Điểm trận phải là số nguyên từ -100 đến 100." in out
    assert "Đã khóa bảng xếp hạng. GG!" in out


def main() -> None:
    test_1_sample_tie_order()
    test_2_match_slow_on_200_random_lists()
    test_3_edge_k_large_and_empty()
    test_4_score_floor_at_zero()
    test_5_invalid_inputs_and_not_found()
    test_6_does_not_mutate_registration_order()
    test_7_200k_players_under_2_seconds()
    test_8_cli_end_to_end()
    print("Tất cả 8 mục kiểm thử đều đạt!")


if __name__ == "__main__":
    main()