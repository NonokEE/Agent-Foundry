<div align="center">

# ⚒️ Agent Foundry

### From vague intent to executable agent teams.

사용자의 자연어 요청을 분석하고,  
그 요청을 수행할 **Agent Team의 설계도와 작업지시서**로 변환하는 Agent Engineering 프로젝트.

[![Project](https://img.shields.io/badge/Project-Agent%20Foundry-111827?style=flat-square&logo=langchain&logoColor=white)](#agent-foundry)
[![Current Phase](https://img.shields.io/badge/Current%20Phase-01%20Requirements%20Intelligence-7C3AED?style=flat-square)](#phase-roadmap)
[![Status](https://img.shields.io/badge/Status-Actively%20Building-22C55E?style=flat-square)](#development-board)
[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=flat-square&logo=python&logoColor=white)](#tech-stack)
[![LangGraph](https://img.shields.io/badge/Orchestration-LangGraph-1C3C3C?style=flat-square)](#tech-stack)
[![License](https://img.shields.io/badge/License-TBD-64748B?style=flat-square)](#license)

</div>

<br />

> [!IMPORTANT]
> **Agent Foundry는 결과물을 직접 만드는 단일 Agent가 아니다.**  
> 사용자의 의도를 파악하고, 필요한 작업 Agent Team을 설계하며, 실행 가능한 작업지시서로 연결하는 **Agent 생성 시스템**을 목표로 한다.

---

## Development Board

> 현재 **Phase 01 — Requirements Intelligence**를 설계·구현 중입니다.

| Track | Current Focus | Status |
|:--|:--|:--:|
| **Architecture** | Pipeline, Agent 역할, 산출물 경계 정의 | `Done` |
| **Contracts** | `WorkOrder` 중심 Pydantic 스키마 설계 | `In Progress` |
| **Interview** | Human-in-the-Loop 인터뷰 루프 설계 | `Queued` |
| **Research** | Tavily 기반 기술·도메인 병렬 조사 설계 | `Queued` |
| **Planning** | 구조화된 작업지시서 생성 전략 설계 | `Queued` |
| **Evaluation** | 품질·비용·지연 시간 평가 기준 정의 | `Queued` |

```text
[████████████░░░░░░░░]  Phase 01 — Foundation & Contracts
```

### This Sprint

- [x] 전체 프로젝트 비전 및 단계별 경계 정의
- [x] Phase 01 Agent Team의 기본 파이프라인 설계
- [x] CLI 우선, API 인터페이스 확장 전략 결정
- [x] 모델 프로필을 통한 Agent별 모델 교체 정책 결정
- [x] Tavily 기반 외부 조사 도구 방향 결정
- [ ] `WorkOrder` 상세 Pydantic 계약 확정
- [ ] 공유 `RequirementsState` 설계 및 구현
- [ ] `Interview Agent`의 질문·종료 판정 루프 구현
- [ ] 최소 실행 가능한 CLI 파이프라인 구성

---

## What We Are Building

```mermaid
flowchart LR
    U["👤 User Request"] --> I["🗣️ Interview Agent"]
    I --> R["📋 Requirements Specification"]

    R --> TR["🔎 Tech Research"]
    R --> DR["🌐 Domain Research"]

    TR --> RR["📚 Research Report"]
    DR --> RR

    RR --> P["🧠 Planning Agent"]
    R --> P

    P --> WO["🧾 WorkOrder"]
    WO --> AB["🏗️ Future: Agent Builder"]
    AB --> ET["🤖 Future: Execution Team"]
```

사용자는 "이상형 월드컵 같은 웹 서비스를 만들고 싶어" 또는 "영화의 메타포를 분석하는 리뷰 PPT를 만들고 싶어"처럼 자연어로 목표를 제시한다.

Phase 01은 이를 곧바로 구현하지 않는다. 대신 사용자의 의도와 제약을 인터뷰로 구체화하고, 필요한 기술 및 도메인 지식을 조사한 뒤, 후속 Agent Builder가 해석할 수 있는 **구조화된 `WorkOrder`** 를 생성한다.

---

## Core Principles

| Principle | Meaning |
|:--|:--|
| **Contract First** | Agent 간 전달물은 자유 텍스트가 아닌 검증 가능한 Pydantic 스키마로 관리한다 |
| **Human Clarification** | 불명확한 요구사항은 추정으로 덮지 않고 사용자 인터뷰로 해소한다 |
| **Research Before Planning** | 기술·도메인 조사 결과를 근거로 실행 계획을 수립한다 |
| **Model Agnostic** | 역할, 비용, 품질, 지연 시간에 따라 Agent별 모델을 언제든 교체할 수 있어야 한다 |
| **Traceable Decisions** | 질문, 가정, 조사 근거, 설계 판단을 추적 가능한 산출물로 남긴다 |
| **Build for Handoff** | 모든 결과물은 미래의 Agent Builder와 Execution Team이 바로 사용할 수 있어야 한다 |

---

## Phase Roadmap

<details open>
<summary><strong>Phase 01 — Requirements Intelligence</strong> · <code>In Progress</code></summary>

<br />

**Mission**  
사용자의 모호한 자연어 요청을 인터뷰, 조사, 기획 과정을 거쳐 구조화된 작업지시서인 `WorkOrder`로 변환한다.

**Input**

```text
"이상형 월드컵 같은 웹 서비스를 만들고 싶어."
```

**Output**

```text
WorkOrder
├── Project context
├── Goals / non-goals
├── Functional requirements
├── Non-functional requirements
├── Constraints / assumptions / open questions
├── Research-backed technical recommendations
├── Deliverables and acceptance criteria
└── Agent team blueprint
```

### Agent Team

| Agent | Responsibility | Primary Output |
|:--|:--|:--|
| `Interview Agent` | 사용자와 대화하며 목적, 범위, 제약, 완료 기준을 구체화 | `RequirementsSpecification` |
| `Tech Research Agent` | 구현 방식, 프레임워크, API, 라이브러리 및 기술 리스크 조사 | `TechResearchReport` |
| `Domain Research Agent` | 서비스·콘텐츠 주제에 필요한 도메인 맥락과 사례 조사 | `DomainResearchReport` |
| `Planning Agent` | 명세 및 조사 결과를 종합해 실행 가능한 지시서 생성 | `WorkOrder` |

### Pipeline

```text
User Request
  └── Interview Agent
        └── RequirementsSpecification
              ├── Tech Research Agent ───┐
              └── Domain Research Agent ─┼── ResearchReport
                                         └── Planning Agent
                                               └── WorkOrder
```

### Key Decisions

| Decision | Current Choice | Why |
|:--|:--|:--|
| Orchestration | LangGraph `StateGraph` | 상태 기반 순차·병렬 워크플로를 명시적으로 관리 |
| Interview UI | CLI first | 가장 짧은 피드백 루프로 인터뷰 로직부터 검증 |
| Future UI | FastAPI + SSE | 중단·재개 가능한 대화형 웹 인터페이스로 확장 |
| User interaction | Human-in-the-Loop | `interrupt()` 기반의 질문·응답 및 세션 재개 |
| Research | Tavily | 외부 검색 결과를 Agent 도구로 구조화해 활용 |
| Data contracts | Pydantic v2 | Agent 간 입력·출력 검증 및 downstream 호환성 확보 |
| Research execution | Parallel | 기술 조사와 도메인 조사를 독립적으로 병렬 수행 |
| Persistence | LangGraph Checkpointer | 인터뷰 세션의 상태 보존과 재개 지원 |
| Model policy | Configurable profiles | 구현 코드 수정 없이 Agent별 모델 실험·교체 |

### Definition of Done

- [ ] CLI에서 사용자 요청을 입력할 수 있다
- [ ] Interview Agent가 부족한 정보를 질문하고 세션을 재개할 수 있다
- [ ] 인터뷰 결과가 `RequirementsSpecification`으로 검증된다
- [ ] 기술·도메인 조사가 병렬로 수행된다
- [ ] Planning Agent가 유효한 `WorkOrder`를 반환한다
- [ ] 대표 시나리오에 대한 통합 테스트가 통과한다
- [ ] 모델 프로필별 품질·비용·지연 시간 비교가 가능하다

</details>

<details>
<summary><strong>Phase 02 — Agent Builder</strong> · <code>Planned</code></summary>

<br />

**Mission**  
`WorkOrder`를 해석하여, 실제 작업을 수행할 Agent Team의 역할·도구·모델·실행 순서를 설계하고 생성한다.

### Expected Capabilities

- `WorkOrder` 기반 작업 분해 및 의존성 분석
- 작업별 전문 Agent 역할 정의
- Agent별 모델, 도구, 프롬프트 및 권한 할당
- LangGraph 실행 그래프 생성
- 생성된 Agent Team의 사전 검증 및 비용 추정
- Agent Team Blueprint 및 실행 패키지 출력

### Expected Output

```text
AgentTeamBlueprint
├── Team topology
├── Agent roles
├── Model assignments
├── Tool permissions
├── Prompts and contracts
├── Execution graph
├── Budget / latency estimate
└── Validation plan
```

> 상세 설계는 Phase 01의 `WorkOrder` 계약이 안정화된 뒤 시작한다.

</details>

<details>
<summary><strong>Phase 03 — Execution & Evaluation</strong> · <code>Planned</code></summary>

<br />

**Mission**  
Agent Builder가 생성한 팀을 실행하고, 실제 결과물 품질과 실행 과정을 평가·개선한다.

### Expected Capabilities

- 생성된 Agent Team 실행 환경 제공
- 장기 실행 작업의 상태 추적 및 복구
- Human approval 및 오류 복구 루프
- 결과물 검증 Agent 운영
- 비용·시간·품질 기반 평가 및 재시도 전략
- 실행 결과를 다음 설계 개선에 피드백

</details>

---

## System Contracts

각 단계의 결과물은 다음 단계가 신뢰하고 사용할 수 있는 **명시적 계약**이다.

```text
User Conversation
       │
       ▼
RequirementsSpecification
       │
       ├───────────────┐
       ▼               ▼
TechResearchReport  DomainResearchReport
       │               │
       └───────┬───────┘
               ▼
         ResearchReport
               │
               ▼
           WorkOrder
               │
               ▼
     Agent Builder Input
```

### `WorkOrder` Preview

```python
class WorkOrder(BaseModel):
    project_summary: str
    problem_statement: str

    goals: list[str]
    non_goals: list[str]
    target_users: list[str]

    deliverables: list[str]
    acceptance_criteria: list[str]

    functional_requirements: list[FunctionalRequirement]
    non_functional_requirements: list[NonFunctionalRequirement]

    constraints: list[str]
    assumptions: list[str]
    open_questions: list[str]
    risks: list[Risk]

    recommended_tech_stack: list[TechRecommendation]
    domain_context: list[str]

    agent_team_blueprint: AgentTeamBlueprint
    execution_plan: list[ExecutionStep]

    complexity: Literal["low", "medium", "high"]
    confidence: float
```

> [!NOTE]
> `WorkOrder`는 최종 결과물이 아니다.  
> 이는 **Agent Builder가 작업 Agent Team을 만들기 위해 읽는 실행 계약서**다.

---

## Tech Stack

| Layer | Choice | Responsibility |
|:--|:--|:--|
| Language | Python 3.12+ | Application runtime |
| Orchestration | LangGraph | Stateful multi-agent workflow |
| Agent / Tool abstraction | LangChain | LLM 및 도구 통합 |
| Validation | Pydantic v2 | State 및 산출물 계약 검증 |
| Search | Tavily | 기술·도메인 외부 조사 |
| Persistence | LangGraph Checkpointer | 세션 상태 저장 및 재개 |
| Initial interface | CLI | 빠른 프로토타이핑 및 테스트 |
| Future interface | FastAPI + SSE | 웹 기반 실시간 상호작용 |
| Observability | LangSmith or OpenTelemetry | 실행 추적, 평가, 디버깅 |
| Package manager | uv | Python 환경 및 의존성 관리 |

### Model Profiles

모델은 Agent의 역할에 고정되지 않는다. 실험 결과에 따라 공급자·모델·온도·비용 한도를 설정 파일에서 교체한다.

```yaml
# config/model_profiles.yaml

interview:
  provider: openai
  model: gpt-4o
  temperature: 0.4

research:
  provider: local
  model: qwen2.5-72b
  temperature: 0.2

planning:
  provider: anthropic
  model: claude-sonnet
  temperature: 0.3
```

---

## Repository Layout

```text
agent-foundry/
├── README.md
├── pyproject.toml
├── .env.example
│
├── config/
│   ├── model_profiles.yaml
│   └── settings.yaml
│
├── docs/
│   ├── architecture/
│   ├── contracts/
│   └── decisions/
│
├── src/
│   └── requirements_team/
│       ├── graph.py
│       ├── state.py
│       ├── agents/
│       │   ├── interview.py
│       │   ├── tech_research.py
│       │   ├── domain_research.py
│       │   └── planning.py
│       ├── schemas/
│       ├── prompts/
│       ├── tools/
│       └── models/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── fixtures/
│
└── scripts/
    └── run_cli.py
```

---

## Quick Start

> 초기 구현 후 활성화할 실행 흐름입니다.

```bash
git clone https://github.com/NonokEE/agent-foundry.git
cd agent-foundry

uv sync
cp .env.example .env
```

`.env`에 모델 공급자 API 키와 Tavily API 키를 설정한다.

```bash
uv run python scripts/run_cli.py
```

```text
$ 요청을 입력하세요
> 영화 <기생충>에 담긴 메타포를 분석하는 리뷰 PPT를 만들고 싶어.

[Interview Agent]
분석 대상과 발표 청중은 누구인가요?

[Research Team]
기술 및 도메인 정보를 조사하고 있습니다.

[Planning Agent]
작업지시서를 생성하고 있습니다.

✓ outputs/work_order.json 생성 완료
```

---

## Near-Term Milestones

| Milestone | Target | Status |
|:--|:--|:--:|
| `M0` | Repository bootstrap, `uv`, lint/test baseline | `Next` |
| `M1` | `RequirementsState` 및 산출물 Pydantic 계약 | `Next` |
| `M2` | CLI + Interview Agent + Checkpointer | `Planned` |
| `M3` | Tavily 기반 병렬 Research Team | `Planned` |
| `M4` | Planning Agent + `WorkOrder` 생성 | `Planned` |
| `M5` | 통합 테스트 및 모델 프로필 평가 | `Planned` |

---

## Working Agreement

- 모든 핵심 변경은 **계약(Pydantic schema) → Agent → Graph → Test** 순서로 진행한다.
- Agent의 책임 범위를 넘는 판단은 다음 Agent에 떠넘기지 않고, `assumptions`, `open_questions`, `risks`에 명시한다.
- 모델 성능은 인상비평이 아니라 대표 시나리오 기반의 품질·비용·지연 시간으로 비교한다.
- 프롬프트, 스키마, 그래프의 의미 있는 변경은 `docs/decisions/`에 ADR로 기록한다.
- Phase의 완료 기준을 충족하기 전에는 다음 Phase의 구현 범위를 확장하지 않는다.

---

## License

License is currently under consideration.
