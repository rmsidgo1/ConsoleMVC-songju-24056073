"""
Phase 1: ConsoleMVC PoC - MVC 흐름 테스트
TRD §3 기준: Controller는 상태 전이를 직접 하지 않고 Service를 호출한다.
View는 비즈니스 로직을 포함하지 않는다.
"""
import sys
import os
from io import StringIO
from unittest.mock import MagicMock, patch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from controller.item_controller import ItemController
from view.item_view import ItemView
from service.item_service import ItemService


class TestControllerCallsService:
    """Controller가 메뉴 입력에 따라 올바른 Service 메서드를 호출한다."""

    def test_controller_calls_service_on_menu_1(self):
        """메뉴 1 선택 시 ItemService.list_items()가 호출된다."""
        mock_service = MagicMock(spec=ItemService)
        mock_service.list_items.return_value = []
        mock_view = MagicMock(spec=ItemView)

        controller = ItemController(service=mock_service, view=mock_view)
        controller.handle_menu("1")

        mock_service.list_items.assert_called_once()

    def test_controller_calls_service_create_on_menu_2(self):
        """메뉴 2 선택 시 ItemService.create_item()이 호출된다."""
        mock_service = MagicMock(spec=ItemService)
        mock_view = MagicMock(spec=ItemView)
        mock_view.input_item_name.return_value = "Test Item"

        controller = ItemController(service=mock_service, view=mock_view)
        controller.handle_menu("2")

        mock_service.create_item.assert_called_once_with("Test Item")


class TestViewErrorDisplay:
    """View는 오류 메시지를 출력하고 비즈니스 로직을 포함하지 않는다."""

    def test_view_displays_error_on_invalid_input(self):
        """View.show_error()는 오류 메시지를 stdout에 출력한다."""
        view = ItemView()
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            view.show_error("잘못된 입력입니다.")
            output = mock_stdout.getvalue()
        assert "오류" in output or "잘못된 입력" in output

    def test_view_shows_menu(self):
        """View.show_menu()는 메뉴 항목을 출력한다."""
        view = ItemView()
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            view.show_menu()
            output = mock_stdout.getvalue()
        assert "1" in output
        assert "0" in output

    def test_view_shows_item_list(self):
        """View.show_items()는 아이템 목록을 출력한다."""
        from model.item import Item
        view = ItemView()
        items = [Item(item_id="I-001", name="반도체 A")]
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            view.show_items(items)
            output = mock_stdout.getvalue()
        assert "I-001" in output or "반도체 A" in output


class TestMenuExit:
    """메뉴 0 선택 시 종료 처리가 된다."""

    def test_menu_exits_on_0(self):
        """handle_menu('0')은 True(종료 신호)를 반환한다."""
        mock_service = MagicMock(spec=ItemService)
        mock_view = MagicMock(spec=ItemView)
        controller = ItemController(service=mock_service, view=mock_view)

        result = controller.handle_menu("0")

        assert result is True  # 종료 신호

    def test_menu_continues_on_valid_choice(self):
        """유효한 메뉴 선택 시 None 또는 False를 반환한다 (계속 실행)."""
        mock_service = MagicMock(spec=ItemService)
        mock_service.list_items.return_value = []
        mock_view = MagicMock(spec=ItemView)
        controller = ItemController(service=mock_service, view=mock_view)

        result = controller.handle_menu("1")

        assert result is not True

    def test_menu_shows_error_on_invalid_choice(self):
        """잘못된 메뉴 번호 선택 시 오류 메시지를 출력한다."""
        mock_service = MagicMock(spec=ItemService)
        mock_view = MagicMock(spec=ItemView)
        controller = ItemController(service=mock_service, view=mock_view)

        controller.handle_menu("99")

        mock_view.show_error.assert_called_once()
