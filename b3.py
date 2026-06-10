import logging

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]


def display_matches(match_list):
    """Hiển thị danh sách trận đấu"""
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")

    for match in match_list:
        try:
            print(
                f"{match['match_id']} | "
                f"{match['team_a']} | "
                f"{match['team_b']} | "
                f"{match['score_a']}-{match['score_b']} | "
                f"{match['status']}"
            )
        except KeyError:
            print("Dữ liệu trận đấu không hợp lệ.")

    logging.info("User viewed the match list.")


def add_match(match_list):
    """Thêm trận đấu mới"""

    match_id = input("Nhập mã trận đấu: ").strip()

    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning(
            "User tried to add a match with empty match ID."
        )
        return

    for match in match_list:
        if match["match_id"] == match_id:
            print("Mã trận đấu đã tồn tại.")
            logging.warning(
                f"Match ID {match_id} already exists."
            )
            return

    team_a = input("Nhập tên đội A: ").strip()
    team_b = input("Nhập tên đội B: ").strip()

    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logging.warning(
            "User tried to add a match with empty team name."
        )
        return

    match_list.append({
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    })

    print("Thêm trận đấu thành công.")
    logging.info(f"Match {match_id} added successfully")


def update_score(match_list):
    """Cập nhật tỷ số trận đấu"""

    match_id = input("Nhập mã trận đấu: ")

    for match in match_list:

        if match["match_id"] == match_id:

            while True:
                try:
                    score_a = int(input("Nhập điểm đội A: "))

                    if score_a < 0:
                        print("Điểm phải >= 0")
                        logging.error(
                            f"Negative score input detected: {score_a}"
                        )
                        continue
                    break

                except ValueError as error:
                    print("Điểm số phải là số nguyên.")
                    logging.error(
                        f"Invalid score input. Error: {error}"
                    )

            while True:
                try:
                    score_b = int(input("Nhập điểm đội B: "))

                    if score_b < 0:
                        print("Điểm phải >= 0")
                        logging.error(
                            f"Negative score input detected: {score_b}"
                        )
                        continue
                    break

                except ValueError as error:
                    print("Điểm số phải là số nguyên.")
                    logging.error(
                        f"Invalid score input. Error: {error}"
                    )

            match["score_a"] = score_a
            match["score_b"] = score_b

            if score_a == 0 and score_b == 0:
                confirm = input(
                    "Xác nhận hoàn thành? (y/n): "
                )

                if confirm.lower() == "y":
                    match["status"] = "Completed"
                else:
                    match["status"] = "Pending"
            else:
                match["status"] = "Completed"

            print("Cập nhật thành công.")
            logging.info(
                f"Match {match_id} score updated successfully"
            )
            return

    print("Không tìm thấy trận đấu.")
    logging.warning(
        f"User tried to update non-existing match {match_id}"
    )


def determine_winner(match):
    """Trả về đội thắng"""

    if match["status"] == "Pending":
        return "Not Started"

    if match["score_a"] > match["score_b"]:
        return match["team_a"]

    if match["score_b"] > match["score_a"]:
        return match["team_b"]

    return "Draw"


def generate_report(match_list):
    """Báo cáo thống kê"""

    print("\n--- BÁO CÁO THỐNG KÊ ---")

    total = 0

    for match in match_list:

        if match["status"] == "Completed":

            winner = determine_winner(match)

            print(
                f"{match['match_id']}: "
                f"{match['team_a']} "
                f"{match['score_a']}-"
                f"{match['score_b']} "
                f"{match['team_b']} | "
                f"Kết quả: {winner}"
            )

            total += 1

    print(f"\nTổng số trận đã hoàn thành: {total}")

    logging.info(
        "User generated tournament report."
    )


while True:

    print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU =====")
    print("1. Hiển thị lịch thi đấu")
    print("2. Thêm trận đấu")
    print("3. Cập nhật tỷ số")
    print("4. Báo cáo")
    print("5. Thoát")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        display_matches(matches)

    elif choice == "2":
        add_match(matches)

    elif choice == "3":
        update_score(matches)

    elif choice == "4":
        generate_report(matches)

    elif choice == "5":
        logging.info("System closed.")
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ.")
        logging.warning(
            "Invalid menu choice selected"
        )