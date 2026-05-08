from model.item import Item


class ItemView:
    def show_menu(self) -> None:
        print("=" * 40)
        print("ConsoleMVC PoC")
        print("=" * 40)
        print("[1] 아이템 목록 조회")
        print("[2] 아이템 등록")
        print("[0] 종료")
        print("=" * 40)

    def show_items(self, items: list[Item]) -> None:
        if not items:
            print("등록된 아이템이 없습니다.")
            return
        for item in items:
            print(f"  {item.item_id}: {item.name}")

    def show_error(self, message: str) -> None:
        print(f"오류: {message}")

    def show_success(self, message: str) -> None:
        print(f"완료: {message}")

    def input_menu_choice(self) -> str:
        return input("선택 > ").strip()

    def input_item_name(self) -> str:
        return input("아이템 이름 > ").strip()
