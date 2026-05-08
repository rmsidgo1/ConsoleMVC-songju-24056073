# ConsoleMVC-songju-24056073

> **PoC Phase 1 — MVC 구조 및 콘솔 입력 흐름 검증**

---

## 개발 이력 (Development Trace)

이 레포지토리는 통합 Phase 기반 개발 레포지토리에서 분리된 PoC 제출물입니다.  
실제 TDD 개발 과정(실패 테스트 커밋 → 구현 커밋)은 아래 링크에서 확인할 수 있습니다.

| 항목 | 내용 |
|---|---|
| **통합 레포** | [SampleOrderSystem-songju-24056073](https://github.com/rmsidgo1/SampleOrderSystem-songju-24056073) |
| **PLAN Phase** | [Phase 1 — ConsoleMVC PoC](https://github.com/rmsidgo1/SampleOrderSystem-songju-24056073/blob/master/PLAN.md#phase-1-consolemvc-poc) |
| **설계 문서** | [docs/design/phase-1-console-mvc.md](https://github.com/rmsidgo1/SampleOrderSystem-songju-24056073/blob/master/docs/design/phase-1-console-mvc.md) |

### 관련 커밋

| 커밋 | 메시지 |
|---|---|
| [`5ed458a`](https://github.com/rmsidgo1/SampleOrderSystem-songju-24056073/commit/5ed458a) | `test: add failing MVC flow tests for ConsoleMVC PoC` |
| [`c781e35`](https://github.com/rmsidgo1/SampleOrderSystem-songju-24056073/commit/c781e35) | `feat: implement MVC skeleton for ConsoleMVC PoC` |
| [`987abc5`](https://github.com/rmsidgo1/SampleOrderSystem-songju-24056073/commit/987abc5) | `docs: mark phase 1 complete` |

> 테스트 실패 상태 커밋(`test:`) → 구현 커밋(`feat:`) 순서로 TDD 절차가 기록되어 있습니다.

---

## 목적

MVC 패턴 구조 및 콘솔 입력 흐름 검증 PoC.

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
    └── test_mvc_flow.py        # MVC 흐름 단위 테스트 (8개)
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
