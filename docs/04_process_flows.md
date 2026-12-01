# 04 · Process Flows

Diagrams use Mermaid, which GitHub renders directly. Swimlanes follow BPMN conventions (start/end events, tasks, gateways).

## As-is: manual triage

```mermaid
flowchart LR
  subgraph Customer
    A([Problem at home]) --> B{Channel?}
  end
  subgraph Dispatch
    B -->|Phone| C[Agent writes note]
    B -->|Email| D[Waits in shared inbox]
    B -->|Web| E[Free-text note in queue]
    C --> F[Dispatcher reads note,<br/>guesses trade and priority]
    D --> F
    E --> F
    F --> G[Assign regional team by hand]
  end
  subgraph Regional_Team[Regional team]
    G --> H{Right trade?}
    H -->|No, ~12%| I[Phone dispatch,<br/>re-assign: +3-12h]
    I --> G
    H -->|Yes| J[Call customer]
    J --> K([First response])
  end
```

**Pain points:** email wait (median as-is first response 12.5h for email vs 6.0h for phone), guesswork on trade (12% misrouted), priority taken from the customer (under-stated emergencies wait in queue).

## To-be: rules-based intake

```mermaid
flowchart LR
  subgraph Customer_or_Agent[Customer or agent]
    A([Problem at home]) --> B[Fill structured intake form]
  end
  subgraph Intake_Rules[Intake rules]
    B --> C{Required fields<br/>complete? BR-04}
    C -->|No| D[Show missing fields] --> B
    C -->|Yes| E[Hazard keyword check<br/>BR-02]
    E --> F[Route by trade + region<br/>BR-01]
    F --> G[Stamp SLA due time<br/>BR-03]
  end
  subgraph Regional_Team[Regional team]
    G --> H{Right trade?}
    H -->|No, ~6%| I[One-step reassign<br/>with reason code] --> F
    H -->|Yes| J[Call customer]
    J --> K([First response])
  end
```

**What changes:** no manual triage, one form for every channel, hazards set Emergency automatically, misroutes fixed in one step and reported weekly.
