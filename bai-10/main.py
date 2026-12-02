"""Chương trình CLI bảng xếp hạng giải đấu Liên Quân Mobile."""

from __future__ import annotations

from xep_hang import (
    benchmark,
    find_player_index,
    make_players,
    rank_fast,
    top_fast,
    update_score,
)

MAIN_MENU = (
    "===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====\n"
    "1. Xem top k\n"
    "2. Cập nhật điểm sau trận\n"
    "3. Tra cứu hạng\n"
    "4. Đo so sánh bản cũ và bản mới\n"
    "5. Thoát"
)


def _handle_top_k(players: list[list]) -> None:
    """Xử lý chức năng 1: Xem top k."""
    raw_k = input("Số người: ").strip()
    try:
        k = int(raw_k)
        if k <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Số người phải là số nguyên dương")
        return

    top_list = top_fast(players, k)
    for rank_num, (name, score) in enumerate(top_list, start=1):
        print(f"{rank_num}. {name} - {score} điểm")


def _handle_update_score(players: list[list]) -> None:
    """Xử lý chức năng 2: Cập nhật điểm sau trận."""
    name_input = input("Tên người chơi: ")
    delta_input = input("Điểm trận (+/-): ")
    try:
        actual_name, new_score, rank_pos, total = update_score(
            players, name_input, delta_input
        )
    except ValueError as exc:
        print(str(exc))
        return

    print(f"{actual_name} có {new_score} điểm, hạng {rank_pos}/{total}.")


def _handle_rank_lookup(players: list[list]) -> None:
    """Xử lý chức năng 3: Tra cứu hạng."""
    name_input = input("Tên người chơi: ")
    idx = find_player_index(players, name_input)
    if idx == -1:
        print("Lỗi: Không tìm thấy người chơi.")
        return

    actual_name = players[idx][0]
    score = players[idx][1]
    rank_pos, total = rank_fast(players, actual_name)
    print(f"Hạng của {actual_name}: {rank_pos}/{total} ({score} điểm).")


def run() -> None:
    """Chạy vòng lặp menu chính."""
    players = make_players()

    while True:
        print(MAIN_MENU)
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            _handle_top_k(players)
        elif choice == "2":
            _handle_update_score(players)
        elif choice == "3":
            _handle_rank_lookup(players)
        elif choice == "4":
            benchmark()
        elif choice == "5":
            print("Đã khóa bảng xếp hạng. GG!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    run()