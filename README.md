# ConsoleMVC-songju-24056073

## 목적

MVC 패턴 구조 및 콘솔 입력 흐름 검증 PoC (Phase 1).

- Model / View / Controller 패키지 구조
- 콘솔 입력 → Controller → Service → View 출력 흐름 검증
- View는 비즈니스 로직을 포함하지 않음

## 파일 구성

```
ConsoleMVC-songju-24056073/
├── main.py                     # 진입점
├── model/
│   └── item.py                 # 더미 Item 모델
├── service/
│   └── item_service.py         # 아이템 서비스
├── view/
│   └── item_view.py            # 콘솔 출력/입력 (비즈니스 로직 없음)
├── controller/
│   └── item_controller.py      # 메뉴 처리 및 Service 호출
└── tests/
    └── test_mvc_flow.py        # MVC 흐름 단위 테스트
```

## 실행 방법

```bash
python main.py
```

## 테스트 방법

```bash
pytest tests/ -v
# 결과: 8 passed
```

---

## Development Trace

This PoC was separated from the integrated phase-based development repository.

The related development history can be verified in:

- **Repository**: `SampleOrderSystem-songju-24056073`
- **PLAN phase**: Phase 1 — ConsoleMVC PoC
- **Design document**: `docs/design/phase-1-console-mvc.md`
- **Related commits** (in `SampleOrderSystem-songju-24056073`):
  - `5ed458a` `test: add failing MVC flow tests for ConsoleMVC PoC`
  - `c781e35` `feat: implement MVC skeleton for ConsoleMVC PoC`
  - `987abc5` `docs: mark phase 1 complete`

The TDD process (failing tests committed first → implementation → passing tests) is recorded in the commit history of the integrated repository above.

This separated PoC repository is submitted as an independent deliverable, while the detailed phase-based TDD development trace is preserved in the final integrated repository (`SampleOrderSystem-songju-24056073`).
