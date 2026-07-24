# Test Fixtures

Sample inputs and expected outputs for testing the Requirements Intelligence pipeline.

## Directory Structure

```text
fixtures/
├── requests/          # Raw user request strings (input to Interview Agent)
├── specifications/    # Expected RequirementsSpecification outputs
├── research/          # Expected ResearchReport outputs
└── work_orders/       # Expected WorkOrder outputs
```

## Fixture Scenarios

| ID | Request Summary | Complexity |
|:--|:--|:--:|
| `sc-001` | 이상형 월드컵 웹 서비스 | medium |
| `sc-002` | 영화 리뷰 PPT 생성 | low |

> Add new fixture scenarios here as integration tests are written.
