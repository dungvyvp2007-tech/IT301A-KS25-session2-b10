from __future__ import annotations

import timeit
from typing import Any

Player = list[Any]  # [ten: str, diem: int]


def make_players() -> list[Player]:
    """Trả về bản sao 6 người chơi mẫu (có người bằng điểm để kiểm tra thứ tự)."""
    sample: list[Player] = [
        ["ShadowFox", 2350],
        ["KiraVN", 2350],
        ["Tí Nị", 2100],
        ["Bông", 1980],
        ["Zed99", 1980],
        ["MèoMun", 1520],
    ]
    return [row[:] for row in sample]


def make_big_players(n: int) -> list[Player]:
    """Tạo danh sách giả lập n người chơi để đo hiệu năng."""
    if n < 0:
        raise ValueError("n phải >= 0")
    result: list[Player] = []
    for i in range(n):
        # Tạo nhiều điểm trùng nhau để kiểm tra trường hợp bằng điểm
        score = 1000 + ((i * 37) % 120) * 10
        result.append([f"Player_{i}", score])
    return result


# --- HAI HÀM CÓ SẴN: KHÔNG ĐƯỢC SỬA ---
def top_slow(players: list[Player], k: int) -> list[Player]:
    """Bản cũ lấy top k: sắp xếp toàn bộ rồi cắt k phần tử đầu."""
    if k <= 0 or not players:
        return []
    ranked = sorted(players, key=lambda p: -p[1])
    return [row[:] for row in ranked[:k]]


def rank_slow(players: list[Player], name: str) -> tuple[int, int]:
    """Bản cũ tra cứu hạng: dựng lại toàn bộ bảng xếp hạng rồi tìm vị trí."""
    ranked = sorted(players, key=lambda p: -p[1])
    target_lower = name.strip().lower()
    for idx, player in enumerate(ranked):
        if player[0].strip().lower() == target_lower:
            return idx + 1, len(ranked)
    raise ValueError("Lỗi: Không tìm thấy người chơi.")


# --- BẢN MỚI TỐI ƯU ---
def top_fast(players: list[Player], k: int) -> list[Player]:
    """Trả về top k người chơi (điểm cao trước, bằng điểm giữ thứ tự đăng ký)."""
    if k <= 0 or not players:
        return []
    # sorted dùng Timsort ổn định nên bằng điểm giữ đúng thứ tự trong players
    sorted_players = sorted(players, key=lambda p: -p[1])
    return [row[:] for row in sorted_players[:k]]


def rank_fast(players: list[Player], name: str) -> tuple[int, int]:
    """Tra cứu hạng (hạng, tổng_người) trong O(n) không cần sắp xếp lại cả bảng."""
    target_lower = name.strip().lower()
    target_idx: int | None = None
    target_score: int = 0

    for idx, player in enumerate(players):
        if player[0].strip().lower() == target_lower:
            target_idx = idx
            target_score = player[1]
            break

    if target_idx is None:
        raise ValueError("Lỗi: Không tìm thấy người chơi.")

    # Đếm số người xếp trên: điểm cao hơn, hoặc cùng điểm nhưng đăng ký trước
    ahead_count = 0
    for idx, player in enumerate(players):
        score = player[1]
        if score > target_score or (score == target_score and idx < target_idx):
            ahead_count += 1

    return ahead_count + 1, len(players)


def find_player_index(players: list[Player], name: str) -> int:
    """Tìm chỉ số người chơi theo tên (không phân biệt hoa thường), -1 nếu không có."""
    target_lower = name.strip().lower()
    for idx, player in enumerate(players):
        if player[0].strip().lower() == target_lower:
            return idx
    return -1


def parse_match_delta(raw_delta: Any) -> int:
    """Kiểm tra điểm trận là số nguyên trong khoảng [-100, 100]."""
    if isinstance(raw_delta, bool):
        raise ValueError("Lỗi: Điểm trận phải là số nguyên từ -100 đến 100.")
    if isinstance(raw_delta, int):
        delta = raw_delta
    elif isinstance(raw_delta, str):
        text = raw_delta.strip()
        if not text:
            raise ValueError("Lỗi: Điểm trận phải là số nguyên từ -100 đến 100.")
        try:
            delta = int(text)
        except ValueError as exc:
            raise ValueError(
                "Lỗi: Điểm trận phải là số nguyên từ -100 đến 100."
            ) from exc
    else:
        raise ValueError("Lỗi: Điểm trận phải là số nguyên từ -100 đến 100.")

    if delta < -100 or delta > 100:
        raise ValueError("Lỗi: Điểm trận phải là số nguyên từ -100 đến 100.")
    return delta


def update_score(
    players: list[Player], name: str, raw_delta: Any
) -> tuple[str, int, int, int]:
    """Cập nhật điểm sau trận (không dưới 0) và trả về (ten, diem_moi, hang, tong)."""
    idx = find_player_index(players, name)
    if idx == -1:
        raise ValueError("Lỗi: Không tìm thấy người chơi.")

    delta = parse_match_delta(raw_delta)
    current_score = players[idx][1]
    new_score = max(0, current_score + delta)
    players[idx][1] = new_score

    actual_name = players[idx][0]
    rank_pos, total = rank_fast(players, actual_name)
    return actual_name, new_score, rank_pos, total


def benchmark() -> list[tuple[int, float, float]]:
    """Đo so sánh thời gian tra hạng của bản cũ và bản mới bằng timeit."""
    sizes = [500, 1_000, 2_000]
    rows: list[tuple[int, float, float]] = []
    prev_old: float | None = None
    prev_new: float | None = None

    print("n | bản cũ (ms) | bản mới (ms)")
    for n in sizes:
        group = make_big_players(n)
        query_name = group[-1][0]
        loops = 200

        t_old = (
            timeit.timeit(
                lambda g=group, q=query_name: rank_slow(g, q),
                number=loops,
            )
            / loops
        ) * 1000.0

        t_new = (
            timeit.timeit(
                lambda g=group, q=query_name: rank_fast(g, q),
                number=loops,
            )
            / loops
        ) * 1000.0

        if prev_old is None or prev_old == 0:
            col_old = f"{t_old:.1f}"
        else:
            col_old = f"{t_old:.1f} (x{t_old / prev_old:.1f})"

        if prev_new is None or prev_new == 0:
            col_new = f"{t_new:.2f}"
        else:
            col_new = f"{t_new:.2f} (x{t_new / prev_new:.1f})"

        print(f"{n} | {col_old} | {col_new}")
        rows.append((n, t_old, t_new))
        prev_old = t_old
        prev_new = t_new

    return rows