from service.item_service import ItemService
from view.item_view import ItemView
from controller.item_controller import ItemController


def main():
    service = ItemService()
    view = ItemView()
    controller = ItemController(service=service, view=view)
    controller.run()


if __name__ == "__main__":
    main()
