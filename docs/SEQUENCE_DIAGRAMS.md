# Sequence Diagrams

## LinkedIn OAuth Flow

```
User                Frontend              Backend              LinkedIn
  │                    │                    │                    │
  │  1. Click Connect  │                    │                    │
  ├───────────────────>│                    │                    │
  │                    │  2. Get Auth URL   │                    │
  │                    ├───────────────────>│                    │
  │                    │<───────────────────┤                    │
  │                    │  3. Redirect to    │                    │
  │                    │  LinkedIn OAuth    │                    │
  │                    ├──────────────────────────────────────────>│
  │                    │                    │                    │
  │                    │                    │  4. User Authorizes│
  │                    │                    │<────────────────────┤
  │                    │                    │                    │
  │                    │  5. Callback with  │                    │
  │                    │     code & state   │                    │
  │                    │<──────────────────────────────────────────┤
  │                    │                    │                    │
  │                    │  6. Exchange code  │                    │
  │                    │     for token      │                    │
  │                    ├───────────────────>│                    │
  │                    │                    │  7. Request token  │
  │                    │                    ├──────────────────────>│
  │                    │                    │  8. Access Token   │
  │                    │                    │<──────────────────────┤
  │                    │                    │                    │
  │                    │  9. Store encrypted│                    │
  │                    │     token in DB    │                    │
  │                    │  10. Generate JWT  │                    │
  │                    │  11. Return JWT    │                    │
  │                    │<───────────────────┤                    │
  │  12. Store JWT     │                    │                    │
  │<───────────────────┤                    │                    │
  │                    │                    │                    │
  │ 13. Redirect to    │                    │                    │
  │     Dashboard      │                    │                    │
  │                    │                    │                    │
```

## Content Generation Flow

```
User                Frontend              Backend              LangGraph            OpenAI
  │                    │                    │                    │                    │
  │  1. Create Post    │                    │                    │                    │
  │  Request           │                    │                    │                    │
  ├───────────────────>│                    │                    │                    │
  │                    │  2. POST /api/     │                    │                    │
  │                    │  content/generate  │                    │                    │
  │                    ├───────────────────>│                    │                    │
  │                    │                    │  3. Fetch user     │                    │
  │                    │                    │     profile        │                    │
  │                    │                    │                    │                    │
  │                    │                    │  4. Get memory &   │                    │
  │                    │                    │     preferences    │                    │
  │                    │                    │                    │                    │
  │                    │                    │  5. Invoke         │                    │
  │                    │                    │  ContentAgent      │                    │
  │                    │                    ├───────────────────>│                    │
  │                    │                    │                    │  6. LLM Call       │
  │                    │                    │                    │     Generate       │
  │                    │                    │                    ├───────────────────>│
  │                    │                    │                    │  7. Generated      │
  │                    │                    │                    │     Content        │
  │                    │                    │                    │<───────────────────┤
  │                    │                    │  8. Add hashtags   │                    │
  │                    │                    │     via LLM        │                    │
  │                    │                    │                    ├───────────────────>│
  │                    │                    │  9. Store in DB    │                    │
  │                    │                    │     as Draft       │                    │
  │                    │  10. Return        │                    │                    │
  │                    │  Generated Content │                    │                    │
  │<───────────────────┤<───────────────────┤                    │                    │
  │  11. Display Draft │                    │                    │                    │
  │  in Editor         │                    │                    │                    │
  │                    │                    │                    │                    │
```

## Post Publishing & Analytics Update Flow

```
User              Frontend         Backend         LinkedIn API     Analytics
  │                  │                │                  │              │
  │  1. Publish      │                │                  │              │
  │     Post         │                │                  │              │
  ├────────────────>│                │                  │              │
  │                  │  2. POST to    │                  │              │
  │                  │  publish       │                  │              │
  │                  ├───────────────>│                  │              │
  │                  │                │  3. LinkedIn    │              │
  │                  │                │     API Call    │              │
  │                  │                ├────────────────>│              │
  │                  │                │  4. Post ID     │              │
  │                  │                │<────────────────┤              │
  │                  │                │                  │              │
  │                  │                │  5. Store in    │              │
  │                  │                │     Database    │              │
  │                  │                │  (published)    │              │
  │                  │                │                  │              │
  │                  │  6. Success    │                  │              │
  │                  │     Response   │                  │              │
  │<────────────────┤<───────────────┤                  │              │
  │                  │                │                  │              │
  │                  │                │  7. Background  │              │
  │                  │                │     Job: Fetch  │              │
  │                  │                │     Analytics   │              │
  │                  │                ├────────────────────────────────>│
  │                  │                │                  │  8. Update  │
  │                  │                │                  │     Database│
  │                  │                │                  │  (scheduled)│
  │                  │                │                  │<─────────────┤
  │                  │                │                  │              │
```

## Comment Generation & Posting Flow

```
User              Frontend         Backend         LangGraph        LinkedIn API
  │                  │                │                │                  │
  │  1. View Post    │                │                │                  │
  │  Read Comment    │                │                │                  │
  │  UI              │                │                │                  │
  │                  │                │                │                  │
  │  2. Request      │                │                │                  │
  │  Comment Gen     │                │                │                  │
  ├────────────────>│                │                │                  │
  │                  │  3. Generate   │                │                  │
  │                  │  Comment       │                │                  │
  │                  ├───────────────>│                │                  │
  │                  │                │  4. Analyze   │                  │
  │                  │                │  Post Context │                  │
  │                  │                │                │                  │
  │                  │                │  5. Generate  │                  │
  │                  │                │  Comment      │                  │
  │                  │                ├───────────────>│                  │
  │                  │                │  6. LLM Call  │                  │
  │                  │                │  (Generate)   │                  │
  │                  │                │<───────────────┤                  │
  │                  │  7. Display    │                │                  │
  │                  │  Draft Comment │                │                  │
  │<────────────────┤<───────────────┤                │                  │
  │                  │                │                │                  │
  │  8. Review &     │                │                │                  │
  │  Approve        │                │                │                  │
  ├────────────────>│                │                │                  │
  │                  │  9. Post       │                │                  │
  │                  │  Comment       │                │                  │
  │                  ├───────────────>│                │                  │
  │                  │                │  10. Post to  │                  │
  │                  │                │  LinkedIn     │                  │
  │                  │                ├──────────────────────────────────>│
  │                  │                │                │  11. Comment ID │
  │                  │                │                │<──────────────────┤
  │                  │  12. Success   │                │                  │
  │                  │     Response   │                │                  │
  │<────────────────┤<───────────────┤                │                  │
  │                  │                │                │                  │
```

## Message Generation & Personalization Flow

```
User            Frontend         Backend         LangGraph        Recipient Profile
  │                  │                │                │                  │
  │  1. Compose      │                │                │                  │
  │  Message         │                │                │                  │
  ├────────────────>│                │                │                  │
  │                  │  2. Generate  │                │                  │
  │                  │  Personalized │                │                  │
  │                  │  Message      │                │                  │
  │                  ├───────────────>│                │                  │
  │                  │                │  3. Fetch      │                  │
  │                  │                │  Recipient     │                  │
  │                  │                │  Profile       │                  │
  │                  │                ├───────────────────────────────────>│
  │                  │                │                │  4. Profile Data │
  │                  │                │<───────────────────────────────────┤
  │                  │                │                │                  │
  │                  │                │  5. Match      │                  │
  │                  │                │  Profiles      │                  │
  │                  │                ├───────────────>│                  │
  │                  │                │  6. Generate   │                  │
  │                  │                │  Personalized  │                  │
  │                  │                │  Message       │                  │
  │                  │                │<───────────────┤                  │
  │                  │  7. Display    │                │                  │
  │                  │  Draft         │                │                  │
  │<────────────────┤<───────────────┤                │                  │
  │                  │                │                │                  │
  │  8. Review &     │                │                │                  │
  │  Send            │                │                │                  │
  ├────────────────>│                │                │                  │
  │                  │  9. Send via   │                │                  │
  │                  │  LinkedIn      │                │                  │
  │                  ├───────────────>│                │                  │
  │                  │  10. Success   │                │                  │
  │                  │     Response   │                │                  │
  │<────────────────┤<───────────────┤                │                  │
  │                  │                │                │                  │
```

## Scheduler: Queue to Publish Flow

```
User            Frontend         Backend         Redis Queue      Background Worker
  │                  │                │                │                  │
  │  1. Schedule     │                │                │                  │
  │  Posts           │                │                │                  │
  ├────────────────>│                │                │                  │
  │                  │  2. POST /api/ │                │                  │
  │                  │  scheduler/    │                │                  │
  │                  │  queue         │                │                  │
  │                  ├───────────────>│                │                  │
  │                  │                │  3. Add to    │                  │
  │                  │                │  Queue        │                  │
  │                  │                ├───────────────>│                  │
  │                  │  4. Queue Ack  │<───────────────┤                  │
  │                  │<───────────────┤                │                  │
  │  5. Display      │                │                │                  │
  │  Schedule UI     │<────────────────┤                │                  │
  │                  │                │                │                  │
  │                  │                │  6. Poll Queue │                  │
  │                  │                │                ├─────────────────>│
  │                  │                │                │                  │
  │                  │                │  7. When time  │                  │
  │                  │                │  reached:      │                  │
  │                  │                │  Fetch post    │                  │
  │                  │                │                │                  │
  │                  │                │  8. Publish to │                  │
  │                  │                │  LinkedIn      │                  │
  │                  │                │                ├─────────────────>│
  │                  │                │  9. Update     │                  │
  │                  │                │  status        │                  │
  │                  │                │  (published)   │                  │
  │                  │                │                │                  │
  │                  │  10. Analytics │                │                  │
  │                  │      Update    │                │                  │
  │                  │<───────────────┤                │                  │
  │                  │                │                │                  │
```

## Analytics Sync & Reporting Flow

```
Scheduler          Backend         LinkedIn API      Database        User
    │                  │                  │               │             │
    │  1. Hourly      │                  │               │             │
    │  Trigger        │                  │               │             │
    ├─────────────────>│                  │               │             │
    │                  │  2. Request      │               │             │
    │                  │  Analytics       │               │             │
    │                  ├────────────────>│               │             │
    │                  │                  │  3. Latest   │             │
    │                  │                  │  Metrics     │             │
    │                  │<────────────────┤               │             │
    │                  │  4. Store in DB │               │             │
    │                  │                  ├──────────────>│             │
    │                  │  5. Aggregate   │               │             │
    │                  │  & Calculate    │               │             │
    │                  │  Metrics        │               │             │
    │                  │                  │               │             │
    │                  │  6. Update      │               │             │
    │                  │  Analytics      │               │             │
    │                  │  Summary        │               ├────────────>│
    │                  │                  │               │  7. User   │
    │                  │                  │               │     Views  │
    │                  │                  │               │  Dashboard │
    │                  │                  │               │             │
```

## Memory Learning & Personalization Flow

```
Post Published         Backend         LLM Analysis      Memory Store    Future Content
      │                    │                 │                 │              │
      │  1. Analyze       │                 │                 │              │
      │  Post Success     │                 │                 │              │
      │                   │                 │                 │              │
      │                   │  2. Extract    │                 │              │
      │                   │  Writing Style │                 │              │
      │                   ├────────────────>│                 │              │
      │                   │  3. Patterns   │                 │              │
      │                   │<────────────────┤                 │              │
      │                   │  4. Store      │                 │              │
      │                   │  Pattern       │                 │              │
      │                   ├────────────────────────────────>│              │
      │                   │                 │                 │              │
      │                   │  5. Calculate   │                 │              │
      │                   │  Effectiveness  │                 │              │
      │                   │  Score          │                 │              │
      │                   │                 │  6. Update     │              │
      │                   │                 │  Memory        │              │
      │                   │                 │  Frequency     │              │
      │                   │                 ├────────────────>│              │
      │                   │                 │                 │              │
      │                   │  7. Next       │                 │  8. Use in  │
      │                   │  Content Gen   │                 │  New Posts │
      │                   │  uses learned  │                 │<────────────┤
      │                   │  patterns      │                 │             │
      │                   │                 │                 │             │
```

---

These sequence diagrams illustrate the key flows in LinkedMind AI system and help understand:
- How data moves between components
- When external APIs are called
- How background jobs are handled
- How machine learning/AI agents are invoked
- Error points and recovery
