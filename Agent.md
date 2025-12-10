# Agent.md

## 1. 프로젝트 개요
이 프로젝트는 **승무원(Flight Attendants)**을 대상으로 한 인스타그램 콘텐츠(카드뉴스, 릴스 등)의 콘티를 자동으로 생성하는 파이프라인을 구축하는 것을 목표로 합니다.
Agent는 매일 Reddit의 r/flightattendants 커뮤니티에서 인기 있는 주제를 분석하고, 이를 흥미로운 시각적 콘텐츠 포맷으로 변환하여 Slack으로 보고합니다.

## 2. 기술 스택
- **Language**: Python 3.x
- **Version Control**: Git

## 3. 핵심 원칙 (Core Principles)

### 3.1. Test-Driven Development (TDD)
- 모든 기능 구현은 **테스트 코드 작성**에서 시작합니다.
- 'Red-Green-Refactor' 사이클을 엄격히 준수합니다.
- 테스트 커버리지와 신뢰성을 1순위로 둡니다.

### 3.2. Functional Programming (FP)
- **순수 함수(Pure Functions)**: 사이드 이펙트(Side Effect)를 배제하고, 입력값에 대해 항상 동일한 출력값을 반환하는 함수 작성을 지향합니다.
- **불변성(Immutability)**: 데이터의 상태 변경을 최소화하고, 새로운 데이터를 생성하여 반환하는 방식을 선호합니다.
- **단방향 데이터 흐름**: 데이터는 파이프라인을 통해 한 방향으로 흐르도록 설계합니다.

### 3.3. SOLID Principles
- **SRP (Single Responsibility Principle)**: 각 모듈과 함수는 하나의 책임만 가집니다.
- **OCP (Open/Closed Principle)**: 확장에는 열려 있고, 수정에는 닫혀 있어야 합니다.
- **LSP (Liskov Substitution Principle)**: 서브 타입은 언제나 기반 타입으로 교체할 수 있어야 합니다.
- **ISP (Interface Segregation Principle)**: 클라리언트는 사용하지 않는 인터페이스에 의존하지 않아야 합니다.
- **DIP (Dependency Inversion Principle)**: 구체화가 아닌 추상화에 의존합니다.

### 3.4. Modularity & Reusability
- 중복 코드를 최소화(DRY - Don't Repeat Yourself)합니다.
- 재사용 가능한 로직은 독립적인 모듈로 분리합니다.

## 4. 데이터 파이프라인 아키텍처
1.  **Data Collection**: Reddit API (PRAW)를 통해 데이터 수집
2.  **Data Filtering & Analysis**: 인기 주제 필터링 및 요약
3.  **Content Generation**: LLM을 활용한 포맷별(카드뉴스, 릴스 등) 콘티 생성
4.  **Notification**: Slack으로 결과 전송

## 5. 작업 방식
- 각 작업은 GitHub Issue 기반으로 진행됩니다.
- 구현 후에는 반드시 Pull Request(PR)를 통해 리뷰를 진행합니다.
