## 1. 🤖 What is Generative AI?
**Generative AI** refers to a class of Artificial Intelligence models that can create new content — such as text, images, audio, code, or video — that resembles human-created data.

## 🧠 Key Points

- Generative AI can create new content instead of simply analysing existing data.
- It learns patterns from large amounts of existing data.
- It uses the learned patterns to generate new content based on user instructions or prompts.
- It can generate different types of content, including:
  - 📝 Text
  - 🖼️ Images
  - 🎵 Audio
  - 💻 Code
  - 🎬 Videos

## 🔄 How Generative AI Works

1. **Training Data** – The model receives large amounts of existing data.
2. **Learning Patterns** – It learns patterns, relationships, and structures from the data.
3. **User Prompt** – The user provides an instruction or input.
4. **Content Generation** – The model generates new content based on the learned patterns.
5. **Output** – It produces text, images, audio, code, or videos.

### Flowchart

```mermaid
flowchart TD
    A[Training Data] --> B[AI Model Learns Patterns]
    B --> C[User Prompt]
    C --> D[Generative AI Model]
    D --> E[New Content]
    E --> F[Text / Images / Audio / Code / Video]
```

-------------------------------------------------------------------------------------------

## 2. Applications of __Generative AI__ ?

- Creative and Business Writing
- Software development
- Customer Support
- Education
- Designing

--------------------------------------------------------------------------------------------------

## 3. 🤖 What is Agentic AI?

**Agentic AI** is a type of AI that can take up a task or goal from a user and then work toward completing it on its own, with minimal human guidance.

It plans, takes action, adapts to changes, and seeks help only when necessary.

## 🧠 Key Characteristics of Agentic AI

1. **Autonomous** – Can make decisions and take actions independently.
2. **Goal-Oriented** – Works continuously toward achieving a specific objective.
3. **Planning** – Breaks down a high-level goal into smaller tasks.
4. **Reasoning** – Analyses information and makes decisions.
5. **Adaptability** – Modifies plans and actions based on unexpected situations.
6. **Context Awareness** – Understands and uses relevant information from previous interactions and the current environment.

### 🔄 Characteristics Flowchart

```mermaid
flowchart TD
    A[Agentic AI] --> B[Autonomous]
    A --> C[Goal-Oriented]
    A --> D[Planning]
    A --> E[Reasoning]
    A --> F[Adaptability]
    A --> G[Context Awareness]
```

---

# 1. 🔋 Autonomy

**Autonomy** refers to the AI system's ability to make decisions and take actions on its own to achieve a given goal, without needing step-by-step human instructions.

### Key Points

1. Our AI recruiter is autonomous.
2. It is proactive.
3. Autonomy in multiple facets:
   - **Execution**
   - **Decision Making**
   - **Tool Usage**

### 🎛️ Autonomy Can Be Controlled

Autonomy can be controlled using the following mechanisms:

**a. Permission Scope**
- Limits what tools or actions the agent can perform independently.
- Example: The agent can screen candidates but needs approval before rejecting anyone.

**b. Human-in-the-Loop (HITL)**
- Inserts checkpoints where human approval is required before continuing.
- Example: The agent can post a job description only after human approval.

**c. Override Controls**
- Allows users to stop, pause, or change the agent's behaviour at any time.
- Example: Pause the screening command to halt resume processing.

**d. Guardrails / Policies**
- Defines hard rules or ethical boundaries the agent must follow.
- Example: Never schedule interviews on weekends.

### ⚠️ Autonomy Can Be Dangerous

1. The application autonomously sends out job offers with incorrect salaries or terms.
2. The application shortlists candidates by age or nationality, violating anti-discrimination laws.
3. The application spends extra on LinkedIn ads.

### 🔄 Autonomy Control Flowchart

```mermaid
flowchart TD
    A[AI Agent Receives Goal] --> B[Make Independent Decision]
    B --> C{Permission Required?}
    C -->|No| D[Execute Action]
    C -->|Yes| E[Request Human Approval]
    E --> F{Approved?}
    F -->|Yes| D
    F -->|No| G[Stop or Modify Action]
    D --> H[Check Guardrails and Policies]
    H --> I[Continue Toward Goal]
```

---

# 2. 🎯 Goal-Oriented

Being **goal-oriented** means that the AI system operates with a persistent objective in mind and continuously directs its actions to achieve that objective, rather than just responding to isolated prompts.

### Key Points

1. **Goals act as a compass for Autonomy**
   - Goals guide the agent's independent decisions and actions.

2. **Goals can come with constraints**
   - The agent must achieve the goal while following specified conditions.

3. **Goals are stored in Core Memory**
   - The agent maintains the main objective and its progress.

### 🧪 Example: AI Recruiter Goal

```json
{
  "main_goal": "Hire a backend engineer",
  "constraints": {
    "experience": "2-4 years",
    "remote": true,
    "stack": ["Python", "Django", "Cloud"]
  },
  "status": "active",
  "created_at": "2025-06-27",
  "progress": {
    "JD_created": true,
    "posted_on": ["LinkedIn", "AngelList"],
    "applications_received": 8,
    "interviews_scheduled": 2
  }
}
```

4. **Goals can be altered**
   - The agent can update its objective when the user changes the requirements.

### 🔄 Goal-Oriented Flowchart

```mermaid
flowchart TD
    A[User Defines Main Goal] --> B[Store Goal in Core Memory]
    B --> C[Identify Constraints]
    C --> D[Plan Actions]
    D --> E[Execute Actions]
    E --> F[Track Progress]
    F --> G{Goal Achieved?}
    G -->|No| D
    G -->|Yes| H[Complete Goal]
```

---

# 3. 🗺️ Planning

**Planning** is the agent's ability to break down a high-level goal into a structured sequence of actions or subgoals and decide the best path to achieve the desired outcome.

### Step 1: Generating Multiple Candidate Plans

The agent generates different plans to achieve the same goal.

- **Plan A:** Post JD on LinkedIn, GitHub Jobs, AngelList.
- **Plan B:** Use internal referrals and hiring agencies.

### Step 2: Evaluate Each Plan

The agent evaluates each plan based on:

- **Efficiency:** Which is faster?
- **Tool Availability:** Which tools are available?
- **Cost:** Does it require premium tools?
- **Risk:** Will it fail if we get no applicants?
- **Alignment with Constraints:** Does it satisfy the requirements, such as remote-only and budget?

### Step 3: Select the Best Plan With the Help of:

- **Human-in-the-Loop Input:** Example: "Which of these options do you prefer?"
- **Pre-programmed Policy:** Example: "Favor low-cost channels first."

### 🔄 Planning Flowchart

```mermaid
flowchart TD
    A[High-Level Goal] --> B[Generate Multiple Plans]
    B --> C[Plan A]
    B --> D[Plan B]
    C --> E[Evaluate Plans]
    D --> E
    E --> F[Check Efficiency, Cost, Risk and Tool Availability]
    F --> G[Human Input or Predefined Policy]
    G --> H[Select Best Plan]
    H --> I[Execute Plan]
```

---

# 4. 🧠 Reasoning

**Reasoning** is the cognitive process through which an agentic AI system interprets information, draws conclusions, and makes decisions — both while planning ahead and while executing actions in real time.

## Reasoning During Planning

1. **Goal Decomposition**
   - Breaks down abstract goals into concrete steps.

2. **Tool Selection**
   - Decides which tools will be needed for which steps.

3. **Resource Estimation**
   - Estimates time, dependencies, and risks.

## Reasoning During Execution

1. **Decision-Making**
   - Chooses between available options.
   - Example: Three candidates match, so schedule the two best and reject one.

2. **HITL Handling**
   - Knows when to pause and ask for help.
   - Example: Unsure about the salary range.

3. **Error Handling**
   - Interprets tool/API failures and recovers from them.

### 🔄 Reasoning Flowchart

```mermaid
flowchart TD
    A[Receive Goal] --> B[Interpret Information]
    B --> C[Reason During Planning]
    C --> D[Goal Decomposition]
    D --> E[Tool Selection]
    E --> F[Resource Estimation]
    F --> G[Execute Actions]
    G --> H[Reason During Execution]
    H --> I[Decision Making]
    H --> J[HITL Handling]
    H --> K[Error Handling]
    I --> L[Next Action]
    J --> L
    K --> L
```

---

# 5. 🔄 Adaptability

**Adaptability** is the agent's ability to modify its plans, strategies, or actions in response to unexpected conditions — all while staying aligned with the goal.

### Examples

1. **Failures (Calendar API)**
   - If the Calendar API fails, the agent can try another available method or retry later.

2. **External Feedback (Less No of Applications)**
   - If fewer applications are received than expected, the agent can change its recruitment strategy.

3. **Changing Goals (Hiring a Freelancer)**
   - If the hiring requirement changes, the agent can modify its plan to hire a freelancer instead.

### 🔄 Adaptability Flowchart

```mermaid
flowchart TD
    A[Execute Planned Action] --> B[Observe Result]
    B --> C{Unexpected Condition?}
    C -->|No| D[Continue Current Plan]
    C -->|Yes| E[Analyse the Situation]
    E --> F[Modify Plan or Strategy]
    F --> G[Check Original Goal]
    G --> H[Execute Updated Plan]
    D --> I[Track Progress]
    H --> I
```

---

# 6. 🧩 Context Awareness

**Context Awareness** is the agent's ability to understand, retain, and utilize relevant information from the ongoing task, past interactions, user preferences, and environmental cues to make better decisions throughout a multi-step process.

## 1. Types of Context

**a. The Original Goal**
- The main objective provided by the user.

**b. Progress Till Now + Interaction History**
- Stores the progress and previous interactions.
- Example: Job description was finalized and posted to LinkedIn and GitHub Jobs.

**c. Environment State**
- Tracks the current external situation.
- Example: Number of applicants so far = 8 or LinkedIn promotion ends in 2 days.

**d. Tool Responses**
- Stores the results returned by external tools.
- Example:
  - Resume Parser → "Candidate B has 3 years Django + AWS experience."
  - Calendar API → "No conflicts at 2 PM Wednesday."

**e. User-Specific Preferences**
- Remembers the user's preferences.
- Example:
  - Prefers remote-first candidates.
  - Likes receiving interview questions in a Google Doc.

**f. Policy or Guardrails**
- Stores rules and restrictions that the agent must follow.
- Example:
  - Do not send an offer without explicit user approval.
  - Never use platforms that require paid ads unless approved.

## 2. Context Awareness Is Implemented Through Memory

Memory helps the agent retain relevant information and use it when making decisions.

## 3. Short-Term Memory

- Stores temporary information required during the current task or conversation.
- Example: Current candidate details, recent tool responses, and interview scheduling status.

## 4. Long-Term Memory

- Stores useful information that may be required across multiple tasks or conversations.
- Example: User preferences, hiring policies, and frequently used recruitment criteria.

### 🔄 Context Awareness Flowchart

```mermaid
flowchart TD
    A[Receive User Goal] --> B[Collect Context]
    B --> C[Original Goal]
    B --> D[Progress and Interaction History]
    B --> E[Environment State]
    B --> F[Tool Responses]
    B --> G[User Preferences]
    B --> H[Policies and Guardrails]
    C --> I[Context and Memory]
    D --> I
    E --> I
    F --> I
    G --> I
    H --> I
    I --> J[Reasoning and Decision Making]
    J --> K[Execute Next Action]
    K --> L[Update Context and Memory]
    L --> I
```

---

# 🌍 Real-World Example: AI-Powered Recruitment Agent

Consider an AI recruitment agent whose goal is to hire a backend engineer.

The agent receives the goal from the user and performs multiple activities independently, while following the user's constraints and approval requirements.

### How Each Characteristic Is Used

| Characteristic | Recruitment Example |
|---|---|
| Autonomy | Screens resumes and shortlists suitable candidates. |
| Goal-Oriented | Focuses on hiring a backend engineer with 2–4 years of experience. |
| Planning | Creates a hiring plan and selects recruitment platforms. |
| Reasoning | Compares candidates based on skills and experience. |
| Adaptability | Changes recruitment strategy if fewer applications are received. |
| Context Awareness | Remembers candidate details, hiring progress, and user preferences. |

### 🔄 Complete Agentic AI Workflow

```mermaid
flowchart TD
    A[User: Hire a Backend Engineer] --> B[Understand Goal and Constraints]
    B --> C[Plan Recruitment Strategy]
    C --> D[Post Job Description]
    D --> E[Collect Applications]
    E --> F[Screen Resumes]
    F --> G[Reason and Rank Candidates]
    G --> H{Human Approval Required?}
    H -->|Yes| I[Request Human Approval]
    H -->|No| J[Continue Workflow]
    I --> J
    J --> K[Schedule Interviews]
    K --> L[Update Memory and Progress]
    L --> M{Goal Achieved?}
    M -->|No| N[Adapt Plan]
    N --> C
    M -->|Yes| O[Report Final Result]
```

---

# ⭐ Key Takeaways

1. **Autonomy** – The agent can work independently.
2. **Goal-Oriented** – The agent continuously works toward a specific objective.
3. **Planning** – The agent breaks a goal into smaller tasks.
4. **Reasoning** – The agent analyses information and makes decisions.
5. **Adaptability** – The agent modifies its actions when situations change.
6. **Context Awareness** – The agent remembers and uses relevant information.

**In Simple Words:**

Agentic AI is not just about answering questions. It is about understanding a goal, planning the steps, taking actions, learning from the results, adapting to changes, and completing the task with minimal human guidance.

----------------------------------------------------------------------------------------------------------------

## 4. 🧩 Components of Agentic AI

An Agentic AI system consists of five major components:

1. 🧠 Brain
2. 🎼 Orchestrator
3. 🛠️ Tools
4. 💾 Memory
5. 👨‍💼 Supervisor

## 🔄 Components of Agentic AI – Flowchart

```mermaid
flowchart TD
    A[Agentic AI Components] --> B[Brain]
    A --> C[Orchestrator]
    A --> D[Tools]
    A --> E[Memory]
    A --> F[Supervisor]
```

---

# 1. 🧠 Brain

The **Brain** is the intelligence of an AI agent. It understands user instructions, interprets goals, plans actions, reasons about decisions, selects tools, and communicates with humans or other agents.

### Key Responsibilities

| Responsibility | Description |
|---|---|
| Goal Interpretation | Understands user instructions and translates them into objectives. |
| Planning | Breaks down high-level goals into subgoals and ordered steps. |
| Reasoning | Makes decisions, resolves ambiguity, and evaluates trade-offs. |
| Tool Selection | Chooses which tool(s) to use at a given step. |
| Communication | Generates natural language outputs for humans or other agents. |

### 🧪 Example

**User Goal:** Hire a backend engineer.

The Brain:
- Understands the hiring requirements.
- Plans the recruitment process.
- Decides which recruitment platforms to use.
- Selects the appropriate tools.
- Generates responses and communicates the results.

### 🔄 Brain Flowchart

```mermaid
flowchart TD
    A[User Instructions] --> B[Goal Interpretation]
    B --> C[Planning]
    C --> D[Reasoning]
    D --> E[Tool Selection]
    E --> F[Communication]
    F --> G[Decision or Action]
```

---

# 2. 🎼 Orchestrator

The **Orchestrator** manages and coordinates the overall workflow of an AI agent. It determines the order of actions, manages task execution, handles failures, and ensures that the agent works toward its goal.

### Key Responsibilities

| Responsibility | Description |
|---|---|
| Task Sequencing | Determines the order of actions (step 1 → step 2 → ...). |
| Conditional Routing | Directs flow based on context (e.g., if failure, retry or escalate). |
| Retry Logic | Handles failed tool calls or reasoning attempts with backoff. |
| Looping & Iteration | Repeats steps (e.g., keeps checking job applications until 10 are received). |
| Delegation | Decides whether to hand off work to tools, LLM, or human. |

### 🧪 Example

Suppose the AI recruiter needs to hire a backend engineer.

The Orchestrator manages the following sequence:

1. Create a job description.
2. Post the job description.
3. Collect applications.
4. Screen resumes.
5. Schedule interviews.

If an API fails, it can retry or choose another available path.

### 🔄 Orchestrator Flowchart

```mermaid
flowchart TD
    A[Start Workflow] --> B[Determine Next Task]
    B --> C[Execute Task]
    C --> D{Task Successful?}
    D -->|Yes| E{More Tasks?}
    D -->|No| F[Retry Logic]
    F --> G{Retry Successful?}
    G -->|Yes| E
    G -->|No| H[Escalate or Delegate]
    E -->|Yes| B
    E -->|No| I[Complete Workflow]
```

---

# 3. 🛠️ Tools

**Tools** allow an AI agent to interact with external systems and perform real-world actions.

They extend the capabilities of an LLM beyond generating text.

### Key Responsibilities

| Responsibility | Description |
|---|---|
| External Actions | Perform API calls (e.g., post a job, send an email, trigger onboarding). |
| Knowledge Base Access | Retrieve factual or domain-specific information using RAG or search tools to ground responses. |

### 🧪 Examples

- Sending emails using Gmail API.
- Searching the web.
- Accessing databases.
- Posting job descriptions.
- Scheduling meetings using Calendar APIs.
- Retrieving documents using RAG.

### 🔄 Tools Flowchart

```mermaid
flowchart TD
    A[AI Agent] --> B[Select Required Tool]
    B --> C[Provide Input Arguments]
    C --> D[Execute Tool]
    D --> E[External System or API]
    E --> F[Tool Result]
    F --> G[Return Result to Agent]
    G --> H[Next Decision]
```

---

# 4. 💾 Memory

**Memory** allows an AI agent to retain information, remember previous interactions, track progress, and use relevant information when making future decisions.

### Key Responsibilities

| Responsibility | Description |
|---|---|
| Short-Term Memory | Maintains the active session's context — recent user messages, tool calls, and immediate decisions. |
| Long-Term Memory | Persists high-level goals, past interactions, user preferences, and decisions across sessions. |
| State Tracking | Monitors progress: what's completed and what's pending (e.g., "JD posted", "Offer sent"). |

### 1. Short-Term Memory

- Stores temporary information required during the current session.
- Maintains recent messages, tool responses, and immediate decisions.

**Example:** The agent remembers that it has already screened five resumes in the current recruitment task.

### 2. Long-Term Memory

- Stores important information across multiple sessions.
- Maintains user preferences, past interactions, goals, and decisions.

**Example:** The agent remembers that the user prefers remote-first candidates.

### 3. State Tracking

- Tracks the current progress of a task.
- Identifies completed and pending activities.

**Example:**
- Job description posted: Yes.
- Applications received: 8.
- Interviews scheduled: 2.
- Offer sent: No.

### 🔄 Memory Flowchart

```mermaid
flowchart TD
    A[User Interaction] --> B[Memory]
    B --> C[Short-Term Memory]
    B --> D[Long-Term Memory]
    B --> E[State Tracking]
    C --> F[Current Context]
    D --> G[Past Goals and Preferences]
    E --> H[Task Progress]
    F --> I[Brain]
    G --> I
    H --> I
    I --> J[Better Decisions]
```

---

# 5. 👨‍💼 Supervisor

The **Supervisor** is responsible for monitoring the AI agent's activities, enforcing safety rules, handling approval requests, and ensuring that the agent operates within the permitted boundaries.

### Key Responsibilities

| Responsibility | Description |
|---|---|
| Approval Requests (HITL) | Agent checks with humans before high-risk actions (e.g., sending offers). |
| Guardrails Enforcement | Blocks unsafe or non-compliant behaviour. |
| Edge Case Escalation | Alerts humans when uncertainty or conflicts arise. |

### 1. Approval Requests (HITL)

- The agent requests human approval before performing sensitive or high-risk actions.
- Example: The agent asks for approval before sending a job offer.

### 2. Guardrails Enforcement

- Ensures that the agent follows predefined rules and policies.
- Blocks actions that violate safety or business requirements.
- Example: Prevents the agent from rejecting candidates based on nationality.

### 3. Edge Case Escalation

- Transfers the issue to a human when uncertainty or conflicts arise.
- Example: If two candidates have similar qualifications and the agent cannot confidently choose, it asks a human to decide.

### 🔄 Supervisor Flowchart

```mermaid
flowchart TD
    A[Agent Requests Action] --> B[Supervisor Checks Action]
    B --> C{Is Action Allowed?}
    C -->|Yes| D{Human Approval Required?}
    C -->|No| E[Block Action]
    D -->|No| F[Allow Execution]
    D -->|Yes| G[Request Human Approval]
    G --> H{Approved?}
    H -->|Yes| F
    H -->|No| I[Reject or Modify Action]
    E --> J[Notify Agent]
    I --> J
    F --> K[Continue Workflow]
```

---

# 🌍 Real-World Example: AI-Powered Recruitment Agent

Consider an AI recruitment agent whose goal is to hire a backend engineer.

Each component performs a specific responsibility:

| Component | Real-World Responsibility |
|---|---|
| 🧠 Brain | Understands the hiring requirements, plans recruitment, and selects appropriate tools. |
| 🎼 Orchestrator | Coordinates the workflow, determines task order, handles retries, and manages execution. |
| 🛠️ Tools | Posts job descriptions, searches candidates, reads resumes, and schedules interviews. |
| 💾 Memory | Remembers candidate details, user preferences, and recruitment progress. |
| 👨‍💼 Supervisor | Checks policies and requests human approval before sending job offers. |

### 🔄 Complete Workflow

```mermaid
flowchart TD
    A[User: Hire a Backend Engineer] --> B[Brain: Understand Goal]
    B --> C[Orchestrator: Create Workflow]
    C --> D[Tools: Post Job Description]
    D --> E[Tools: Collect Applications]
    E --> F[Brain: Screen and Rank Candidates]
    F --> G[Memory: Store Candidate Details]
    G --> H[Supervisor: Check Policies and Approval]
    H --> I{Approved?}
    I -->|Yes| J[Tools: Schedule Interviews or Send Offer]
    I -->|No| K[Request Changes or Human Review]
    J --> L[Memory: Update Task Progress]
    L --> M[Orchestrator: Check Goal Completion]
    M --> N[Final Report to User]
```

---

# ⭐ Key Takeaways

| Component | Main Purpose |
|---|---|
| Brain | Thinks, reasons, plans, and makes decisions. |
| Orchestrator | Coordinates and manages the workflow. |
| Tools | Perform external actions and access information. |
| Memory | Stores information and tracks progress. |
| Supervisor | Monitors actions, enforces policies, and handles approvals. |

### 🧠 Remember in Simple Words

- **Brain:** Thinks.
- **Orchestrator:** Manages the workflow.
- **Tools:** Performs actions.
- **Memory:** Remembers information.
- **Supervisor:** Monitors and controls actions.

**Final Understanding:** All five components work together to help an Agentic AI system understand a goal, plan tasks, execute actions, remember information, and operate safely with minimal human guidance.

-----------------------------------------------------------------------------------------------------------

## 5. 🔗 What is LangChain?

**LangChain** is an open-source library designed to simplify the process of building LLM-based applications.

It provides modular building blocks that let you create sophisticated LLM-based workflows with ease.

## 🧩 Components of LangChain

LangChain consists of multiple components:

1. **Models**
   - Gives us a unified interface to interact with various LLM providers.
   - Examples: OpenAI, Google Gemini, Anthropic, Hugging Face.

2. **Prompts**
   - Helps us engineer prompts.
   - Allows us to provide instructions and context to LLMs.

3. **Retrievers**
   - Helps us fetch relevant documents from a vector store.
   - Commonly used in RAG applications.

4. **Chains**
   - Connect multiple components together to create structured workflows.
   - The biggest offering of LangChain is Chains.

## 🔄 LangChain Workflow

```mermaid
flowchart TD
    A[User Input] --> B[Prompt Template]
    B --> C[LLM Model]
    C --> D[Retriever / External Data]
    D --> E[Processing]
    E --> F[Final Response]
```

## 🚀 What Can You Do With LangChain?

1. **Simple Conversational Workflows**
   - Chatbots
   - Text summarizers

2. **Multi-Step Workflows**
   - Connect multiple tasks and execute them in sequence.

3. **RAG Applications**
   - Retrieve relevant information from external documents and generate answers.

4. **Basic-Level Agents**
   - Build agents that can reason, select tools, and perform actions.

---

# ⚙️ Challenges in Building AI Workflows

When building complex AI applications, we face several challenges. LangChain and workflow orchestration frameworks help us organize and manage these workflows.

## 1. 🔀 Challenge #1 – Control Flow Complexity

Control Flow Complexity refers to the difficulty of managing the execution order of tasks in a workflow.

A complex workflow may contain:

1. **Conditional Branches**
   - Execute different actions based on conditions.
   - Example: If a job description is approved, post it; otherwise, modify it.

2. **Loops**
   - Repeat actions until a particular condition is satisfied.
   - Example: Keep checking job applications until at least 10 applications are received.

3. **Jumps**
   - Move execution from one step to another based on a condition or event.
   - Example: If an API fails, jump to the retry step.

### 🧪 Real-World Example: Automated Hiring Workflow

An automated hiring workflow performs the following activities:

- Receive a hiring request.
- Create a job description.
- Get approval.
- Post the job.
- Wait for applications.
- Monitor applications.
- Shortlist candidates.
- Schedule interviews.
- Conduct interviews.
- Send offer letters.
- Complete onboarding.

### 🔄 Automated Hiring Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Hiring Request]
    B --> C[Create Job Description]
    C --> D{Approved?}
    D -->|No| C
    D -->|Yes| E[Post Job Description]
    E --> F[Wait 7 Days]
    F --> G[Monitor Applications]
    G --> H{Enough Applicants?}
    H -->|No| I[Modify Job Description]
    I --> J[Wait 48 Hours]
    J --> G
    H -->|Yes| K[Shortlist Candidates]
    K --> L[Schedule Interview]
    L --> M[Conduct Interview]
    M --> N{Selected?}
    N -->|No| O[Reject Email]
    N -->|Yes| P[Send Offer Letter]
    P --> Q{Offer Accepted?}
    Q -->|No| R[Renegotiate]
    R --> P
    Q -->|Yes| S[Onboarding]
    S --> T([End])
```

### ⭐ Key Takeaway

Control Flow Complexity becomes difficult when workflows contain multiple conditions, loops, retries, and jumps.

---

## 2. 💾 Challenge #2 – Handling State

**State** refers to the information that an AI workflow needs to maintain throughout its execution.

In a multi-step workflow, the system must remember:
- What is the main goal?
- Which tasks are completed?
- Which tasks are pending?
- What are the results of previous actions?
- What should happen next?

### 🧪 Example: Recruitment Workflow State

```python
state = {
    "goal": "Hire a backend software engineer",
    "jd": "",  # Job description text
    "jd_approved": False,
    "jd_posted": False,
    "min_applicants": 5,
    "num_applications": 0,
    "shortlisted_candidates": {
        # "candidate_id": {
        #     "name": "...",
        #     "score": "...",
        #     "status": "..."
        # }
    },
    "interview_questions": [],
    "offer_status": {
        "sent": False,
        "accepted": False,
        "renegotiated": False
    },
    "onboarding_status": {
        "completed": False,
        "start_date": None,
        "employee_id": None
    }
}
```

### 📌 Important Points

1. **State Initialization**
   - Create the initial state before starting the workflow.

2. **State Updates**
   - Update the state whenever an action is completed.

3. **State Persistence**
   - Store the state so that the workflow can resume later.

4. **State Sharing**
   - Make relevant information available to different workflow steps.

5. **State Tracking**
   - Keep track of completed and pending tasks.

### 🔄 State Handling Flowchart

```mermaid
flowchart TD
    A[Start Workflow] --> B[Initialize State]
    B --> C[Execute Task]
    C --> D[Update State]
    D --> E[Save State]
    E --> F{More Tasks?}
    F -->|Yes| C
    F -->|No| G[Return Final Result]
```

### ⭐ Key Takeaway

State handling ensures that an AI workflow remembers its progress and does not lose important information between steps.

---

## 3. ⚡ Challenge #3 – Event-Driven Execution

**Event-Driven Execution** is a workflow execution approach in which actions are triggered automatically when a specific event occurs.

Instead of continuously checking for changes, the workflow responds to events.

### 📌 Important Points

1. **Event Trigger**
   - Starts a workflow when a particular event occurs.

2. **Event Detection**
   - Identifies the event that has occurred.

3. **Event Handling**
   - Executes the appropriate action based on the event.

4. **Asynchronous Execution**
   - Allows tasks to run without blocking other operations.

### 🧪 Examples

- When a user submits a form, generate a response.
- When a new job application arrives, process the resume.
- When an interview is scheduled, send a confirmation email.
- When payment is completed, trigger order processing.

### 🔄 Event-Driven Workflow

```mermaid
flowchart TD
    A[Wait for Event] --> B{Event Occurred?}
    B -->|No| A
    B -->|Yes| C[Identify Event]
    C --> D[Execute Corresponding Action]
    D --> E[Update Workflow State]
    E --> F[Notify User]
    F --> A
```

### ⭐ Key Takeaway

Event-driven execution allows workflows to respond automatically to external events, user actions, and system updates.

---

## 4. 🛡️ Challenge #4 – Fault Tolerance

**Fault Tolerance** is the ability of a workflow to continue operating or recover when errors, failures, or unexpected situations occur.

A reliable AI workflow should not completely fail because one task or API call fails.

### 📌 Important Points

1. **Retry Mechanism**
   - Retry failed operations automatically.

2. **Error Handling**
   - Identify and handle errors without crashing the entire workflow.

3. **Fallback Mechanism**
   - Use an alternative tool or approach when the primary one fails.

4. **Timeout Handling**
   - Stop waiting when an operation takes too long.

5. **Checkpointing**
   - Save workflow progress so execution can resume from the last successful step.

6. **Logging**
   - Record errors and failures for debugging.

### 🧪 Example

Suppose an AI recruitment agent uses a Calendar API to schedule interviews.

If the Calendar API fails:
- The agent identifies the failure.
- It retries the API call.
- If the retry fails, it can use an alternative scheduling method.
- It informs the user if the operation still cannot be completed.

### 🔄 Fault Tolerance Flowchart

```mermaid
flowchart TD
    A[Execute Task] --> B{Successful?}
    B -->|Yes| C[Save Progress]
    B -->|No| D[Identify Error]
    D --> E[Retry Operation]
    E --> F{Retry Successful?}
    F -->|Yes| C
    F -->|No| G[Use Fallback]
    G --> H{Fallback Successful?}
    H -->|Yes| C
    H -->|No| I[Log Error and Notify User]
```

### ⭐ Key Takeaway

Fault tolerance makes AI workflows more reliable by handling failures, retrying operations, and recovering from errors.

---

## 5. 👨‍💼 Challenge #5 – Human-in-the-Loop (HITL)

**Human-in-the-Loop (HITL)** is an approach in which a human is involved in the AI workflow to review, approve, reject, or modify important decisions.

The AI agent performs tasks independently but requests human assistance whenever necessary.

### 📌 Important Points

1. **Human Approval**
   - Requires approval before performing important actions.

2. **Human Feedback**
   - Allows humans to provide corrections and suggestions.

3. **Decision Review**
   - Allows humans to review AI-generated decisions.

4. **Safety and Control**
   - Prevents the agent from performing unauthorized or risky actions.

5. **Escalation**
   - Transfers uncertain or sensitive situations to a human.

### 🧪 Example

An AI recruitment agent:
- Screens resumes automatically.
- Shortlists suitable candidates.
- Requests human approval before sending an offer letter.
- Sends the offer only after approval.

### 🔄 Human-in-the-Loop Flowchart

```mermaid
flowchart TD
    A[AI Agent Performs Task] --> B[Generate Decision]
    B --> C{Human Approval Required?}
    C -->|No| D[Continue Workflow]
    C -->|Yes| E[Send Approval Request]
    E --> F[Human Reviews Decision]
    F --> G{Approved?}
    G -->|Yes| D
    G -->|No| H[Modify or Reject Decision]
    H --> I[Update Workflow]
    I --> B
    D --> J[Complete Task]
```

### ⭐ Key Takeaway

HITL combines AI automation with human judgment to improve safety, accuracy, and control.

---

## 6. 🔗 Challenge #6 – Nested Workflows

**Nested Workflows** refer to workflows that contain other smaller workflows inside them.

A large task can be divided into multiple independent or reusable sub-workflows.

### 📌 Important Points

1. **Workflow Decomposition**
   - Break a large workflow into smaller workflows.

2. **Reusability**
   - Reuse existing workflows in different applications.

3. **Modularity**
   - Each sub-workflow handles a specific responsibility.

4. **Maintainability**
   - Smaller workflows are easier to test, debug, and modify.

5. **Coordination**
   - The main workflow coordinates the execution of sub-workflows.

### 🧪 Example: Recruitment Workflow

A complete recruitment workflow can contain:

- **Job Description Workflow**
  - Generate job description.
  - Review job description.
  - Get approval.

- **Resume Screening Workflow**
  - Read resumes.
  - Extract candidate details.
  - Rank candidates.

- **Interview Workflow**
  - Generate interview questions.
  - Schedule interviews.
  - Send notifications.

- **Onboarding Workflow**
  - Generate offer letter.
  - Complete documentation.
  - Create employee records.

### 🔄 Nested Workflow Flowchart

```mermaid
flowchart TD
    A[Main Recruitment Workflow] --> B[Job Description Workflow]
    A --> C[Resume Screening Workflow]
    A --> D[Interview Workflow]
    A --> E[Onboarding Workflow]

    B --> F[Approved Job Description]
    C --> G[Shortlisted Candidates]
    D --> H[Interview Results]
    E --> I[Employee Onboarded]

    F --> J[Main Workflow]
    G --> J
    H --> J
    I --> J
```

### ⭐ Key Takeaway

Nested workflows help organize complex AI applications into smaller, reusable, and manageable workflows.

---

## 7. 📊 Challenge #7 – Observability

**Observability** refers to how easily you can monitor, debug, and understand what your workflow is doing at runtime.

It helps developers understand what happened during workflow execution and identify problems.

### 📌 Important Points

1. **Logging**
   - Records events, actions, errors, and execution details.

2. **Monitoring**
   - Tracks workflow execution and system performance.

3. **Tracing**
   - Tracks the complete execution path of a workflow across multiple steps.

4. **Error Tracking**
   - Identifies failed operations and their causes.

5. **Performance Measurement**
   - Measures execution time, latency, and resource usage.

6. **Debugging**
   - Helps developers identify and fix problems.

### 🧪 Example

Suppose an AI recruitment workflow fails while scheduling an interview.

Observability helps us identify:
- Which workflow step failed.
- Which API caused the failure.
- How long the operation took.
- What input was provided.
- What error was returned.

### 🔄 Observability Flowchart

```mermaid
flowchart TD
    A[Workflow Execution] --> B[Collect Execution Data]
    B --> C[Logs]
    B --> D[Metrics]
    B --> E[Traces]
    C --> F[Observability System]
    D --> F
    E --> F
    F --> G[Monitor Workflow]
    G --> H[Identify Errors]
    H --> I[Debug and Improve Workflow]
```

### ⭐ Key Takeaway

Observability helps developers monitor, understand, debug, and improve AI workflows.

---

# 🌍 Real-World Example – Automated Hiring Workflow

Consider an AI-powered recruitment system designed to hire a backend software engineer.

The system uses LangChain-based components and workflow orchestration to automate the recruitment process.

### How the Challenges Are Handled

| Challenge | Recruitment Example |
|---|---|
| Control Flow Complexity | Handles approval conditions, application loops, and interview decisions. |
| Handling State | Stores job details, candidate information, and recruitment progress. |
| Event-Driven Execution | Processes a resume whenever a new application arrives. |
| Fault Tolerance | Retries failed API calls and handles scheduling errors. |
| Human-in-the-Loop | Requests approval before sending an offer letter. |
| Nested Workflows | Separates job creation, resume screening, interviews, and onboarding. |
| Observability | Tracks workflow execution, errors, and performance. |

### 🔄 Complete Recruitment Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Receive Hiring Request]
    B --> C[Generate Job Description]
    C --> D{Human Approval?}
    D -->|No| C
    D -->|Yes| E[Post Job]
    E --> F[Wait for Applications]
    F --> G[Process New Applications]
    G --> H[Screen Resumes]
    H --> I[Update State]
    I --> J{Candidate Qualified?}
    J -->|No| K[Reject Candidate]
    J -->|Yes| L[Schedule Interview]
    L --> M{Scheduling Successful?}
    M -->|No| N[Retry Scheduling]
    N --> L
    M -->|Yes| O[Conduct Interview]
    O --> P[Human Reviews Candidate]
    P --> Q{Selected?}
    Q -->|No| K
    Q -->|Yes| R[Generate Offer Letter]
    R --> S{Offer Approved?}
    S -->|No| T[Request Changes]
    T --> R
    S -->|Yes| U[Send Offer]
    U --> V[Onboarding]
    V --> W([End])
```

---

# ⭐ Final Summary – Seven Challenges

| No. | Challenge | Main Purpose |
|---|---|---|
| 1 | Control Flow Complexity | Manage conditions, loops, and jumps. |
| 2 | Handling State | Maintain information and workflow progress. |
| 3 | Event-Driven Execution | Trigger actions when events occur. |
| 4 | Fault Tolerance | Handle failures and recover from errors. |
| 5 | Human-in-the-Loop | Include human approval and feedback. |
| 6 | Nested Workflows | Divide complex workflows into smaller workflows. |
| 7 | Observability | Monitor, debug, and understand workflow execution. |

## 🧠 Remember in Simple Words

- **Control Flow Complexity:** What should happen next?
- **Handling State:** What has happened so far?
- **Event-Driven Execution:** When should an action start?
- **Fault Tolerance:** What happens if something fails?
- **Human-in-the-Loop:** When should a human intervene?
- **Nested Workflows:** How can we divide a large task?
- **Observability:** How can we monitor and debug the workflow?

----------------------------------------------------------------------------------------------------

## 5. 🦜 What is LangGraph?

**LangGraph** is an orchestration framework that enables you to build **stateful, multi-step, and event-driven workflows** using Large Language Models (LLMs).

It is ideal for designing both **single-agent and multi-agent Agentic AI applications**.

Think of LangGraph as a **flowchart engine for LLMs**:

- **Nodes:** Define the steps or tasks to be performed.
- **Edges:** Define how different steps are connected.
- **State:** Maintains information throughout the workflow.
- **Transitions:** Define the logic that controls how the workflow moves between steps.

LangGraph takes care of:

1. **State Management** – Maintains information throughout workflow execution.
2. **Conditional Branching** – Executes different paths based on conditions.
3. **Looping** – Repeats steps until a particular condition is satisfied.
4. **Pausing and Resuming** – Allows workflows to pause and continue later.
5. **Fault Recovery** – Helps workflows recover from failures.

These features are essential for building robust, production-grade AI systems.

## 🔄 How LangGraph Works

```mermaid
flowchart TD
    A[Start] --> B[Node 1: Receive User Query]
    B --> C[Node 2: Process Query]
    C --> D{Conditional Edge}
    D -->|Condition 1| E[Node 3: Execute Action]
    D -->|Condition 2| F[Node 4: Call Tool]
    E --> G[Update State]
    F --> G
    G --> H{Continue?}
    H -->|Yes| C
    H -->|No| I[Final Response]
```

## 🧩 Important Components of LangGraph

| Component | Description |
|---|---|
| Nodes | Individual steps or tasks in a workflow. |
| Edges | Connections between nodes that define execution flow. |
| State | Stores and maintains information throughout the workflow. |
| Conditional Edges | Decide which path the workflow should follow. |
| Checkpointing | Saves workflow state so execution can be resumed. |

---

# 2. ⚖️ When to Use What? – LangChain vs LangGraph

Both LangChain and LangGraph are useful for building LLM-based applications, but they are designed for different workflow requirements.

## 🔗 When to Use LangChain?

Use **LangChain** when you're building simple, linear workflows.

### Examples

- Prompt chains
- Text summarizers
- Basic retrieval systems
- Simple conversational workflows

### Characteristics

- Simple execution flow.
- Suitable for sequential tasks.
- Connects LLMs with prompts, retrievers, and tools.
- Best for straightforward workflows.

## 🦜 When to Use LangGraph?

Use **LangGraph** when your use case involves complex, non-linear workflows.

### Examples

1. **Conditional Paths**
   - Execute different steps based on conditions.

2. **Loops**
   - Repeat tasks until a particular condition is satisfied.

3. **Human-in-the-Loop Steps**
   - Pause execution and request human approval.

4. **Multi-Agent Coordination**
   - Coordinate multiple AI agents working together.

5. **Asynchronous or Event-Driven Execution**
   - Execute tasks based on events and external triggers.

### Characteristics

- Supports stateful workflows.
- Handles complex execution paths.
- Supports conditional branching and looping.
- Allows workflows to pause and resume.
- Suitable for single-agent and multi-agent systems.

## 🔄 LangChain vs LangGraph Flowchart

```mermaid
flowchart TD
    A[LLM Application] --> B{Workflow Complexity?}
    B -->|Simple and Linear| C[LangChain]
    B -->|Complex and Non-Linear| D[LangGraph]

    C --> E[Prompt Chains]
    C --> F[Summarizers]
    C --> G[Basic Retrieval Systems]

    D --> H[Conditional Paths]
    D --> I[Loops]
    D --> J[Human-in-the-Loop]
    D --> K[Multi-Agent Coordination]
    D --> L[Event-Driven Execution]
```

## 📊 Comparison Table

| Feature | LangChain | LangGraph |
|---|---|---|
| Main Purpose | Build LLM-based applications and workflows. | Orchestrate complex, stateful workflows. |
| Workflow Type | Simple and linear workflows. | Complex and non-linear workflows. |
| State Management | Supports state through application components and memory integrations. | Provides explicit shared workflow state. |
| Conditional Branching | Available through workflow components. | Supports graph-based conditional routing. |
| Looping | Can be implemented using chains and other components. | Supports cycles and iterative execution. |
| Human-in-the-Loop | Can be integrated into applications. | Supports pausing and resuming workflows for human interaction. |
| Multi-Agent Systems | Provides agent-building components. | Supports coordination of multiple agents. |
| Use Cases | Chatbots, summarizers, and basic RAG. | Complex agents, multi-agent systems, and advanced workflows. |

---

# 🌍 Real-World Examples

## Example 1: LangChain – Text Summarizer

Suppose a user provides a document and wants a summary.

```mermaid
flowchart TD
    A[User Uploads Document] --> B[Document Loader]
    B --> C[Text Splitter]
    C --> D[Prompt Template]
    D --> E[LLM]
    E --> F[Generate Summary]
    F --> G[Return Result]
```

This is a simple, sequential workflow. LangChain is suitable for building it.

## Example 2: LangGraph – AI Recruitment Agent

Suppose an AI agent needs to hire a backend engineer.

```mermaid
flowchart TD
    A[Receive Hiring Request] --> B[Create Job Description]
    B --> C{Approved?}
    C -->|No| D[Modify Job Description]
    D --> B
    C -->|Yes| E[Post Job]
    E --> F[Collect Applications]
    F --> G[Screen Resumes]
    G --> H{Candidate Qualified?}
    H -->|No| F
    H -->|Yes| I[Schedule Interview]
    I --> J[Human Review]
    J --> K{Selected?}
    K -->|No| F
    K -->|Yes| L[Generate Offer]
    L --> M[Complete Onboarding]
    M --> N[End]
```

This workflow involves conditions, loops, state management, and human approval. LangGraph is suitable for orchestrating it.

---

# ⭐ Key Takeaways

- **LangChain:** Best suited for building simple LLM-based applications and linear workflows.
- **LangGraph:** Best suited for building complex, stateful, and non-linear AI workflows.
- LangGraph uses nodes, edges, and state to manage workflow execution.
- LangGraph supports conditional branching, looping, pausing, resuming, and fault recovery.
- Both frameworks can be used together to build powerful Agentic AI applications.

## 🧠 Remember in Simple Words

- **LangChain:** Connects LLM components to build applications.
- **LangGraph:** Controls how an AI workflow executes, makes decisions, and moves between steps.

------------------------------------------------------------------------------------------------------------------

## 6. 🦜 LangGraph – Concepts and Workflow Patterns

## 1. What is LangGraph?

**LangGraph** is an orchestration framework for building **intelligent, stateful, and multi-step LLM workflows**.

It enables advanced features like:

- **Parallelism** – Execute multiple tasks simultaneously.
- **Loops** – Repeat tasks until a particular condition is satisfied.
- **Branching** – Choose different execution paths based on conditions.
- **Memory** – Maintain information throughout workflow execution.
- **Resumability** – Pause and resume workflows from where they stopped.

These features make LangGraph ideal for building Agentic AI and production-grade AI applications.

It models your logic as a **graph of nodes (tasks) and edges (routing)** instead of a linear chain.

### 🔑 Important Concepts

1. **Nodes:** Individual functions or tasks that perform specific operations.
2. **Edges:** Connections that determine which node executes next.
3. **State:** Shared memory that stores information and passes it between nodes.
4. **Conditional Edges:** Route execution based on conditions.
5. **Reducers:** Define how updates from nodes are applied to shared state.

---

# 2. What are LLM Workflows?

LLM workflows are a step-by-step process using which we can build complex LLM applications.

### Important Points

1. Each step in a workflow performs a distinct task — such as prompting, reasoning, tool calling, memory access, or decision-making.
2. Workflows can be linear, parallel, branched, or looped.
3. They allow complex behaviours like:
   - Retries
   - Multi-agent communication
   - Tool-augmented reasoning
   - Conditional execution

## 🔄 Types of LLM Workflows

### 2.1 Prompt Chaining

**Prompt Chaining** is a workflow pattern in which the output of one LLM call becomes the input for the next LLM call.

Each step performs a specific task, and the workflow executes sequentially.

### Flowchart

```mermaid
flowchart TD
    A[Input] --> B[LLM Call 1]
    B --> C[Output 1]
    C --> D{Gate}
    D -->|Pass| E[LLM Call 2]
    D -->|Fail| F[Exit]
    E --> G[Output 2]
    G --> H[LLM Call 3]
    H --> I[Final Output]
```

### How It Works

1. The user provides an input.
2. LLM Call 1 processes the input.
3. Its output is passed to the next step.
4. A gate checks whether the output satisfies the required condition.
5. If the condition passes, the workflow continues.
6. If the condition fails, the workflow exits or follows an alternative path.

### Example

Generating an article:

- LLM Call 1: Generate an article outline.
- LLM Call 2: Write the article using the outline.
- LLM Call 3: Correct grammar and improve readability.

### Real-World Example

A content-generation application:

```text
User Topic
    ↓
Generate Outline
    ↓
Write Content
    ↓
Check Grammar
    ↓
Final Article
```

---

### 2.2 Routing

**Routing** is a workflow pattern in which an LLM or routing function analyzes the input and directs it to the appropriate task or model.

Different inputs can follow different execution paths.

### Flowchart

```mermaid
flowchart TD
    A[Input] --> B[LLM Call Router]
    B --> C[LLM Call 1]
    B --> D[LLM Call 2]
    B --> E[LLM Call 3]
    C --> F[Output]
    D --> F
    E --> F
```

### How It Works

1. Receive the user's input.
2. Analyze and classify the input.
3. Select the appropriate LLM or processing path.
4. Execute the selected task.
5. Return the final output.

### Example

An AI customer-support system:

- Billing-related questions → Billing LLM.
- Technical questions → Technical Support LLM.
- General questions → General-purpose LLM.

### Real-World Example

A customer asks, "Why was I charged twice?"

The router identifies this as a billing question and sends it to the billing-support workflow.

---

### 2.3 Parallelization

**Parallelization** is a workflow pattern in which multiple tasks are executed simultaneously rather than one after another.

It is useful when tasks are independent and can be performed at the same time.

### Flowchart

```mermaid
flowchart TD
    A[Input] --> B[LLM Call 1]
    A --> C[LLM Call 2]
    A --> D[LLM Call 3]

    B --> E[Aggregator]
    C --> E
    D --> E

    E --> F[Final Output]
```

### How It Works

1. Receive the input.
2. Divide the work into independent subtasks.
3. Execute all subtasks simultaneously.
4. Collect their outputs.
5. Combine the outputs using an aggregator.
6. Generate the final result.

### Example

YouTube content analysis:

- LLM Call 1: Analyze the video's introduction.
- LLM Call 2: Analyze the main content.
- LLM Call 3: Analyze the conclusion.
- Aggregator: Combine all results.

### Real-World Example

A product-review application can perform these tasks simultaneously:

- Analyze product quality.
- Analyze customer reviews.
- Analyze product pricing.

Finally, all results are combined to generate a product recommendation.

---

### 2.4 Orchestrator-Workers

**Orchestrator-Workers** is a workflow pattern in which an orchestrator divides a complex task into smaller subtasks and assigns them to different workers.

The workers execute their assigned tasks, and a synthesizer combines their outputs.

### Flowchart

```mermaid
flowchart TD
    A[Input] --> B[Orchestrator]

    B --> C[LLM Worker 1]
    B --> D[LLM Worker 2]
    B --> E[LLM Worker 3]

    C --> F[Synthesizer]
    D --> F
    E --> F

    F --> G[Final Output]
```

### How It Works

1. Receive a complex task.
2. The orchestrator analyzes the task.
3. Divide the task into smaller subtasks.
4. Assign subtasks to different workers.
5. Workers execute their assigned tasks.
6. The synthesizer collects and combines their outputs.
7. Return the final result.

### Example

Researching a company:

- Worker 1: Research company history.
- Worker 2: Research products and services.
- Worker 3: Research competitors.
- Synthesizer: Combine all findings into a report.

### Real-World Example

An AI research assistant can divide a research topic into multiple areas and assign each area to a specialized worker.

---

### 2.5 Evaluator-Optimizer

**Evaluator-Optimizer** is a workflow pattern in which one LLM generates an output and another LLM evaluates it.

If the output is rejected, feedback is sent back to the generator to improve the result.

This process continues until the output satisfies the required conditions.

### Flowchart

```mermaid
flowchart TD
    A[Input] --> B[LLM Call Generator]
    B --> C[Generated Solution]
    C --> D[LLM Call Evaluator]
    D --> E{Accepted?}

    E -->|Yes| F[Final Output]
    E -->|No| G[Feedback]
    G --> B
```

### How It Works

1. Receive the input.
2. The generator produces an initial solution.
3. The evaluator checks the solution.
4. If accepted, return the final output.
5. If rejected, generate feedback.
6. Send feedback to the generator.
7. Repeat the process until the solution is accepted.

### Example

Essay writing:

- Generator: Writes an essay.
- Evaluator: Checks grammar, language, and clarity.
- Feedback: Identifies mistakes and suggests improvements.
- Generator: Rewrites the essay.

### Real-World Example

An AI code-review system:

1. An LLM generates code.
2. Another LLM reviews the code.
3. It identifies bugs and performance issues.
4. Feedback is sent to the code generator.
5. The generator improves the code.

---

# 3. Graphs, Nodes and Edges

A **Graph** is a collection of nodes and edges that represents the execution flow of a workflow.

In LangGraph, the workflow is represented as a graph rather than a simple linear chain.

## 3.1 Nodes

**Nodes** are individual functions or tasks that perform specific operations in a workflow.

Examples:

- GenerateTopic
- CollectEssay
- EvaluateEssay
- AggregateResults
- GiveFeedback
- ShowSuccess

## 3.2 Edges

**Edges** define the connections between nodes and determine which node executes next.

Types of edges:

1. **Normal Edges:** Connect one node to another in a fixed sequence.
2. **Conditional Edges:** Select the next node based on a condition.
3. **Entry Point:** Defines where workflow execution begins.
4. **End Point:** Defines where workflow execution finishes.

## Example: Essay Evaluation System

The system generates an essay topic, collects the student's submission, and evaluates it in parallel on:

- Depth of Analysis
- Language Quality
- Clarity of Thought

Based on the combined score, it either provides feedback for improvement or approves the essay.

### Workflow Steps

**1. GenerateTopic**

- System generates a relevant UPSC-style essay topic.
- Presents it to the student.

**2. CollectEssay**

- Student writes and submits the essay based on the generated topic.

**3. EvaluateEssay (Parallel Evaluation Block)**

Three evaluation tasks run in parallel:

- **EvaluateDepth:** Analyzes depth of analysis, argument strength, and critical thinking.
- **EvaluateLanguage:** Checks grammar, vocabulary, fluency, and tone.
- **EvaluateClarity:** Assesses coherence, logical flow, and clarity of thought.

**4. AggregateResults**

- Combines the three scores.
- Generates a total score (e.g., out of 15).

**5. ConditionalRouting**

Based on the total score:

- If the score meets the threshold → Go to ShowSuccess.
- If the score is below the threshold → Go to GiveFeedback.

**6. GiveFeedback**

- Provides targeted suggestions for improvement in weak areas.

**7. CollectRevision (Optional Loop)**

- Student resubmits the revised essay.
- Loop back to EvaluateEssay.

**8. ShowSuccess**

- Congratulates the student and ends the flow.

### Flowchart

```mermaid
flowchart TD
    A[Generate Topic] --> B[Write Essay]

    B --> C[Evaluate Depth]
    B --> D[Evaluate Language]
    B --> E[Evaluate Clarity]

    C --> F[Aggregate Results]
    D --> F
    E --> F

    F --> G{Final Evaluation}

    G -->|Score Meets Threshold| H[Show Success]
    G -->|Score Below Threshold| I[Give Feedback]

    I --> J[Collect Revision]
    J --> B

    H --> K[End]
```

---

# 4. State in LangGraph

**State** in LangGraph is the shared memory that flows through your workflow.

It holds all the data being passed between nodes as your graph runs.

### Important Points

1. State stores information required by different nodes.
2. Nodes can read the current state.
3. Nodes can return updates to the state.
4. Updated information is available to subsequent nodes.
5. State helps maintain context throughout workflow execution.

### Example

Consider an essay-evaluation workflow.

The state may contain:

```python
state = {
    "topic": "Importance of Artificial Intelligence",
    "essay": "AI is transforming the world...",
    "depth_score": 4,
    "language_score": 5,
    "clarity_score": 4,
    "total_score": 13,
    "feedback": "Improve the conclusion."
}
```

### Flowchart

```mermaid
flowchart TD
    A[Initial State] --> B[Generate Topic]
    B --> C[Update State]
    C --> D[Collect Essay]
    D --> E[Update State]
    E --> F[Evaluate Essay]
    F --> G[Update Scores]
    G --> H[Generate Feedback]
    H --> I[Final State]
```

---

# 5. Reducers in LangGraph

**Reducers** in LangGraph define how updates from nodes are applied to the shared state.

Each key in the state can have its own reducer, which determines whether new data:

- Replaces existing data.
- Merges with existing data.
- Adds to the existing value.

### Why Are Reducers Important?

When multiple nodes update the same state key, a reducer determines how those updates should be combined.

### Example

Suppose three evaluation nodes produce scores:

```text
EvaluateDepth     → 4
EvaluateLanguage  → 5
EvaluateClarity   → 4
```

The results can be stored separately and combined to calculate the total score.

### Simple Example

```python
from typing import Annotated
import operator
from typing_extensions import TypedDict

class State(TypedDict):
    scores: Annotated[list[int], operator.add]
```

Here:

- `scores` is a list.
- `operator.add` acts as a reducer.
- New lists are combined with the existing list.

For example:

```text
Existing State: [4, 5]
New Update:     [4]

Updated State:  [4, 5, 4]
```

### Flowchart

```mermaid
flowchart TD
    A[Shared State] --> B[Node 1 Update]
    A --> C[Node 2 Update]
    A --> D[Node 3 Update]

    B --> E[Reducer]
    C --> E
    D --> E

    E --> F[Updated Shared State]
```

---

# 6. LangGraph Execution Model

LangGraph execution follows a structured process.

## 6.1 Graph Definition

First, you define the graph.

You specify:

- **State Schema:** Defines the structure of the shared state.
- **Nodes:** Functions that perform tasks.
- **Edges:** Define which node connects to which.

## 6.2 Compilation

You call:

```python
app = graph.compile()
```

This checks the graph structure and prepares it for execution.

## 6.3 Invocation

You run the graph using:

```python
app.invoke(initial_state)
```

LangGraph sends the initial state as a message to the entry node or nodes.

## 6.4 Super-Steps Begin

Execution proceeds in rounds called **Super-Steps**.

A super-step is a single execution round in which one or more active nodes perform their tasks.

Important points:

1. Nodes scheduled in the same super-step can execute in parallel.
2. Nodes produce updates to the shared state.
3. Reducers determine how updates are applied.
4. The updated state is used in subsequent super-steps.
5. Execution continues until no more nodes need to run or the graph reaches its end.

### Complete Flowchart

```mermaid
flowchart TD
    A[Define State Schema] --> B[Define Nodes]
    B --> C[Define Edges]
    C --> D[Compile Graph]
    D --> E[Invoke Graph with Initial State]
    E --> F[Start Super-Step]
    F --> G[Execute Active Nodes]
    G --> H[Apply State Updates and Reducers]
    H --> I{More Nodes to Execute?}
    I -->|Yes| F
    I -->|No| J[Return Final State]
```

### Code Example

```python
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    message: str

def first_node(state: State):
    return {"message": "Hello"}

def second_node(state: State):
    return {"message": state["message"] + " LangGraph!"}

graph = StateGraph(State)

graph.add_node("first", first_node)
graph.add_node("second", second_node)

graph.add_edge(START, "first")
graph.add_edge("first", "second")
graph.add_edge("second", END)

app = graph.compile()

result = app.invoke({"message": ""})

print(result)
```

### Expected Output

```python
{'message': 'Hello LangGraph!'}
```

---

# 7. Real-World Example – AI Essay Evaluation Agent

Let's combine the concepts of LangGraph into one practical application.

### Problem

Build an AI system that evaluates student essays and provides feedback.

### Workflow

1. Generate an essay topic.
2. Collect the student's essay.
3. Evaluate depth, language, and clarity in parallel.
4. Aggregate the scores.
5. Check whether the essay meets the required score.
6. If the score is low, provide feedback and request a revision.
7. If the score is sufficient, approve the essay.

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Generate Topic]
    B --> C[Collect Essay]

    C --> D[Evaluate Depth]
    C --> E[Evaluate Language]
    C --> F[Evaluate Clarity]

    D --> G[Aggregate Scores]
    E --> G
    F --> G

    G --> H{Score >= Threshold?}

    H -->|Yes| I[Approve Essay]
    H -->|No| J[Provide Feedback]

    J --> K[Student Revises Essay]
    K --> C

    I --> L([End])
```

### Concepts Used

| LangGraph Concept | Application |
|---|---|
| Nodes | Generate Topic, Evaluate Essay, Give Feedback |
| Edges | Connect different workflow steps |
| Conditional Edges | Check whether the essay meets the score threshold |
| Parallelism | Evaluate depth, language, and clarity simultaneously |
| State | Store essay, scores, and feedback |
| Reducers | Combine multiple evaluation results when needed |
| Loops | Allow students to submit revised essays |
| Memory / Checkpointing | Preserve workflow progress when configured |

---

# ⭐ Key Takeaways

1. **LangGraph** is an orchestration framework for building stateful and multi-step LLM workflows.
2. **Nodes** represent tasks, while **edges** define the execution flow.
3. **State** stores shared information throughout workflow execution.
4. **Reducers** define how state updates are applied.
5. **Prompt Chaining** executes tasks sequentially.
6. **Routing** directs inputs to appropriate execution paths.
7. **Parallelization** executes independent tasks simultaneously.
8. **Orchestrator-Workers** divides complex tasks among multiple workers.
9. **Evaluator-Optimizer** improves outputs using feedback and repeated evaluation.
10. **Compilation** prepares the graph, while **invocation** starts execution.

## 🧠 Remember

- Nodes = What to do.
- Edges = Where to go next.
- State = What information to remember.
- Reducers = How to update shared information.
- Compile = Prepare the graph.
- Invoke = Execute the graph.
- Super-Step = One execution round.

-------------------------------------------------------------------------------------------


## 7. 🔗 Sequential Workflow in LangGraph

A **Sequential Workflow** is a workflow pattern in which tasks are executed one after another in a predefined order.

The output of one step becomes the input for the next step. Each task must complete before the next task begins.

### 🔑 Key Characteristics

1. **Step-by-Step Execution:** Tasks execute in a specific sequence.
2. **Dependency:** The next task depends on the output of the previous task.
3. **Simple Control Flow:** Execution follows a predefined path.
4. **Easy to Understand:** Suitable for workflows with a fixed sequence of operations.
5. **No Parallel Execution:** Tasks are executed one after another rather than simultaneously.

## 🔄 How Sequential Workflow Works

1. The workflow receives an input.
2. The first node processes the input.
3. Its output is passed to the second node.
4. The second node performs its task and passes the output forward.
5. This process continues until the final node produces the result.

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[User Input]
    B --> C[LLM Call 1: Generate Outline]
    C --> D[LLM Call 2: Generate Content]
    D --> E[LLM Call 3: Improve Content]
    E --> F[Final Output]
    F --> G([End])
```

---------------------------------------------------------------------------------------------

## 8.  ⚡ Parallel Workflow in LangGraph

A **Parallel Workflow** is a workflow pattern in which multiple independent tasks are executed simultaneously rather than one after another.

All tasks receive the required input, execute independently, and their outputs are combined to generate the final result.

### 🔑 Key Characteristics

1. **Simultaneous Execution:** Multiple tasks execute at the same time.
2. **Independent Tasks:** Tasks do not necessarily depend on each other's outputs.
3. **Time Efficiency:** Reduces execution time when multiple independent tasks are involved.
4. **Result Aggregation:** Outputs from different tasks can be combined into a single result.
5. **Synchronization:** The workflow can wait for all required tasks to finish before proceeding.

## 🔄 How Parallel Workflow Works

1. The workflow receives an input.
2. The input is distributed to multiple independent nodes.
3. Each node performs its assigned task simultaneously.
4. All nodes generate their respective outputs.
5. An aggregator collects and combines the outputs.
6. The final result is generated.

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[User Input]

    B --> C[Task 1: Analyze Quality]
    B --> D[Task 2: Analyze Price]
    B --> E[Task 3: Analyze Reviews]

    C --> F[Aggregator]
    D --> F
    E --> F

    F --> G[Final Output]
    G --> H([End])
```

## 💻 Example

Suppose we want to build an AI-based product analysis application.

- **Task 1:** Analyze product quality.
- **Task 2:** Analyze product pricing.
- **Task 3:** Analyze customer reviews.
- **Aggregator:** Combine all the results and generate a recommendation.

### Example Input

```text
Product: iPhone 17
```

### Workflow Execution

```text
                  Product Input
                       |
          +------------+------------+
          |            |            |
          v            v            v
      Quality       Pricing       Reviews
      Analysis      Analysis      Analysis
          |            |            |
          +------------+------------+
                       |
                   Aggregator
                       |
                       v
               Final Recommendation
```

## 🌍 Real-World Example

**YouTube Video Analysis**

Suppose a user provides a YouTube video URL and wants a complete analysis.

Multiple tasks can execute simultaneously:

1. **Task 1:** Generate a summary of the video.
2. **Task 2:** Extract important keywords.
3. **Task 3:** Identify the main topics discussed.
4. **Task 4:** Generate important questions.

Finally, all the results are combined into a single report.

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[YouTube Video URL]

    B --> C[Generate Summary]
    B --> D[Extract Keywords]
    B --> E[Identify Main Topics]
    B --> F[Generate Questions]

    C --> G[Combine Results]
    D --> G
    E --> G
    F --> G

    G --> H[Complete Video Analysis]
    H --> I([End])
```

## ⭐ Key Takeaways

- Parallel Workflow executes multiple independent tasks simultaneously.
- It reduces execution time when tasks can run independently.
- An aggregator can combine the outputs of different tasks.
- It is useful for data analysis, research, content generation, and multi-agent applications.
- In LangGraph, parallel execution can be implemented by connecting multiple nodes to the same execution point.

**Remember:** Parallel Workflow = One Input → Multiple Tasks Simultaneously → Aggregation → Final Output.

---

# 2. 🔀 Conditional Workflow in LangGraph

A **Conditional Workflow** is a workflow pattern in which the next step is selected based on a particular condition or decision.

Instead of following a fixed execution path, the workflow chooses different paths depending on the result of the condition.

### 🔑 Key Characteristics

1. **Decision Making:** Selects the next step based on a condition.
2. **Dynamic Routing:** Different inputs can follow different execution paths.
3. **Flexibility:** The workflow can handle different situations.
4. **Branching:** Execution can split into multiple possible paths.
5. **Condition-Based Execution:** Only the appropriate path is executed based on the decision.

## 🔄 How Conditional Workflow Works

1. The workflow receives an input.
2. A node processes the input.
3. A condition is evaluated.
4. Based on the result, the workflow selects the appropriate path.
5. The selected node performs its task.
6. The workflow generates the final output.

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Receive User Input]
    B --> C[Process Input]
    C --> D{Check Condition}

    D -->|Condition 1| E[Execute Task 1]
    D -->|Condition 2| F[Execute Task 2]
    D -->|Condition 3| G[Execute Task 3]

    E --> H[Final Output]
    F --> H
    G --> H

    H --> I([End])
```

## 💻 Example

Suppose we want to build an AI-based customer-support application.

- **Step 1:** Receive the customer's query.
- **Step 2:** Identify the category of the query.
- **Step 3:** Route the query based on its category.

Possible conditions:

- Billing-related query → Billing Support.
- Technical query → Technical Support.
- General query → General Support.

### Example Input

```text
User Query: I am unable to reset my password.
```

### Workflow Execution

```text
          User Query
               |
               v
       Identify Query Type
               |
               v
        Check Condition
               |
       +-------+-------+
       |       |       |
       v       v       v
    Billing Technical General
    Support  Support  Support
       |       |       |
       +-------+-------+
               |
               v
         Final Response
```

## 🌍 Real-World Example

**Online Shopping Application**

Suppose a customer places an order.

The system checks whether the payment was successful.

- If payment is successful → Confirm the order.
- If payment fails → Display a payment failure message.
- If payment is pending → Wait for payment confirmation.

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Place Order]
    B --> C[Process Payment]
    C --> D{Payment Status}

    D -->|Successful| E[Confirm Order]
    D -->|Failed| F[Display Payment Failure]
    D -->|Pending| G[Wait for Confirmation]

    G --> H{Payment Updated?}
    H -->|Yes| D
    H -->|No| G

    E --> I([Order Confirmed])
    F --> J([End])
```

## ⭐ Key Takeaways

- Conditional Workflow selects the next step based on conditions.
- It supports branching and dynamic routing.
- Different inputs can follow different execution paths.
- It is useful for decision-making applications, customer support, and approval systems.
- In LangGraph, conditional workflows are implemented using conditional edges and routing functions.

**Remember:** Conditional Workflow = Input → Check Condition → Select Path → Execute Task → Output.

---

# 3. 🔁 Iterative Workflow in LangGraph

An **Iterative Workflow** is a workflow pattern in which a task is repeated multiple times until a particular condition is satisfied or the desired result is achieved.

The workflow evaluates the result after each iteration and decides whether to continue repeating the task or terminate the execution.

### 🔑 Key Characteristics

1. **Repeated Execution:** The same task or group of tasks executes multiple times.
2. **Feedback Mechanism:** Each iteration can use feedback from the previous iteration.
3. **Continuous Improvement:** The output can be improved through repeated execution.
4. **Termination Condition:** The workflow stops when the required condition is satisfied.
5. **Looping:** The workflow moves back to an earlier node when another iteration is required.

## 🔄 How Iterative Workflow Works

1. The workflow receives an input.
2. The first node performs the required task.
3. The output is evaluated.
4. A condition checks whether the desired result has been achieved.
5. If the condition is satisfied, the workflow terminates.
6. If the condition is not satisfied, feedback is provided.
7. The workflow repeats the task using the updated information.
8. This process continues until the termination condition is satisfied.

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Receive Input]
    B --> C[Execute Task]
    C --> D[Evaluate Output]
    D --> E{Desired Result Achieved?}

    E -->|Yes| F[Final Output]
    E -->|No| G[Generate Feedback]
    G --> C

    F --> H([End])
```

## 💻 Example

Suppose we want to build an AI-based essay improvement application.

- **Step 1:** Receive the student's essay.
- **Step 2:** Evaluate the essay.
- **Step 3:** Identify grammatical mistakes and weak arguments.
- **Step 4:** Generate feedback.
- **Step 5:** Improve the essay using the feedback.
- **Step 6:** Evaluate the improved essay again.

If the essay satisfies the required quality standards, the workflow terminates.

Otherwise, the process repeats.

### Example Input

```text
Topic: Artificial Intelligence

Essay: Artificial intelligence is useful.
It helps people in many ways.
```

### Workflow Execution

```text
           Student Essay
                 |
                 v
           Evaluate Essay
                 |
                 v
           Generate Feedback
                 |
                 v
           Improve Essay
                 |
                 v
          Evaluate Again
                 |
                 v
       Quality Requirements Met?
              /       \
            No         Yes
            |           |
            v           v
       Improve Again  Final Essay
            |           |
            +--- Loop   v
                       End
```

## 🌍 Real-World Example

**AI Code Generation and Optimization**

Suppose a user asks an AI agent to generate a Java program.

1. The LLM generates the initial code.
2. The code is tested.
3. Errors are identified.
4. Feedback is sent to the LLM.
5. The LLM modifies the code.
6. The updated code is tested again.
7. The process continues until the code passes the required tests or reaches a predefined iteration limit.

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[User Requirement]
    B --> C[Generate Code]
    C --> D[Run Tests]
    D --> E{All Tests Passed?}

    E -->|Yes| F[Return Final Code]
    E -->|No| G[Identify Errors]
    G --> H[Generate Feedback]
    H --> C

    F --> I([End])
```

## ⭐ Key Takeaways

- Iterative Workflow repeats tasks until a condition is satisfied.
- It uses feedback to improve previous outputs.
- It supports loops and repeated evaluations.
- A termination condition is important to prevent infinite execution.
- A maximum iteration limit can be used to control execution.
- In LangGraph, iterative workflows are implemented using cycles and conditional edges.

**Remember:** Iterative Workflow = Execute → Evaluate → Feedback → Repeat → Final Output.

---

# 📊 Comparison: Sequential vs Parallel vs Conditional vs Iterative Workflows

| Feature | Sequential | Parallel | Conditional | Iterative |
|---|---|---|---|---|
| Execution | One after another | Simultaneously | Based on conditions | Repeatedly |
| Task Dependency | Usually dependent | Usually independent | Depends on routing decision | Uses previous iteration |
| Main Concept | Sequence | Concurrency | Decision-making | Looping |
| Control Flow | Linear | Multiple branches that converge | Conditional branches | Cyclic |
| Example | Essay generation | Video analysis | Payment processing | Code improvement |

## 🧠 Quick Revision

- **Sequential:** Execute tasks one after another.
- **Parallel:** Execute multiple independent tasks simultaneously.
- **Conditional:** Choose the execution path based on a condition.
- **Iterative:** Repeat tasks until the desired result is achieved.
--------------------------------------------------------------------------------------


## 9.  💾 Persistence in LangGraph

**Persistence in LangGraph** refers to the ability to save and restore the state of a workflow over time.

It allows a workflow to preserve its progress, recover from interruptions, and continue execution from a previously saved state.

### 🔑 Key Characteristics

1. **State Saving:** Saves the current state of the workflow.
2. **State Restoration:** Restores previously saved workflow states.
3. **Fault Recovery:** Helps recover workflows after interruptions.
4. **Resumability:** Allows execution to continue from where it stopped.
5. **Memory:** Helps maintain conversation history and workflow progress.

### 🔄 How Persistence Works

```mermaid
flowchart TD
    A([Start]) --> B[Node 1]
    B --> C[Save Checkpoint]
    C --> D[Node 2]
    D --> E[Save Checkpoint]
    E --> F([End])

    C -.-> G[(Stored State)]
    E -.-> G
    G -.-> H[Restore Previous State]
    H -.-> I[Resume Workflow]
```

### 🌍 Real-World Example

**AI Customer Support Chatbot**

Suppose a user is interacting with an AI customer-support chatbot.

1. The user asks about an order.
2. The chatbot retrieves the order details.
3. The workflow saves the current state.
4. The user leaves the conversation.
5. When the user returns, the chatbot can restore the previous conversation state and continue.

---

# 📌 Checkpoints in LangGraph

A **Checkpoint** is a saved snapshot of the graph's state at a particular point during workflow execution.

It stores the information required to restore or resume the workflow later.

### 🔑 Key Characteristics

1. **State Snapshot:** Stores the current state of the workflow.
2. **Execution History:** Allows access to previously saved states.
3. **Recovery:** Helps recover from failures or interruptions.
4. **Resumability:** Allows workflows to continue from a saved checkpoint.
5. **Time Travel:** Supports revisiting previous checkpoints and exploring alternative execution paths.

### 🔄 How Checkpoints Work

1. The workflow starts execution.
2. Nodes perform their assigned tasks.
3. LangGraph saves a checkpoint after execution steps.
4. The workflow continues to the next nodes.
5. If execution is interrupted, a saved checkpoint can be used to restore the state.
6. The workflow resumes from the restored state.

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Node 1]
    B --> C[Checkpoint 1]
    C --> D[Node 2]
    D --> E[Checkpoint 2]
    E --> F[Node 3]
    F --> G[Checkpoint 3]
    G --> H([End])

    E -.-> I[Restore Checkpoint 2]
    I -.-> J[Resume from Saved State]
    J -.-> F
```

### 💻 Example

Suppose an AI agent performs three tasks:

- Node 1: Search for job opportunities.
- Node 2: Analyze job descriptions.
- Node 3: Generate a job recommendation.

If the workflow stops after Node 2, it can restore the saved checkpoint and continue with Node 3 instead of starting everything again.

### What is a Checkpointer?

A **Checkpointer** is the component responsible for saving and retrieving checkpoints in LangGraph.

It stores graph state at execution steps and organizes those checkpoints using a thread ID.

Examples of checkpointer implementations include:

- InMemorySaver – Stores checkpoints in memory.
- SQLite Checkpointer – Stores checkpoints using SQLite.
- PostgreSQL Checkpointer – Stores checkpoints using PostgreSQL.

---

# 🧵 Threads in LangGraph

A **Thread** in LangGraph is a unique identifier used to organize and manage the checkpoints of a particular workflow execution or conversation.

It allows LangGraph to maintain separate states for different users or conversations.

### 🔑 Key Characteristics

1. **Unique Identification:** Each thread is identified using a unique `thread_id`.
2. **State Management:** Stores and organizes checkpoints belonging to that thread.
3. **Conversation History:** Maintains conversation state across multiple interactions.
4. **Resumability:** Allows a workflow to continue using its previously saved state.
5. **Isolation:** Different thread IDs maintain separate workflow states.

### 🔄 How Threads Work

1. A user starts a conversation.
2. A unique `thread_id` is assigned.
3. The workflow executes and generates checkpoints.
4. Checkpoints are associated with that thread.
5. When the same user continues the conversation using the same thread ID, LangGraph retrieves the associated state.
6. A different thread ID creates a separate conversation state.

### Flowchart

```mermaid
flowchart TD
    A[LangGraph Application] --> B{Thread ID}

    B -->|Thread 1| C[Conversation 1]
    B -->|Thread 2| D[Conversation 2]

    C --> E[Checkpoints for Thread 1]
    D --> F[Checkpoints for Thread 2]

    E --> G[Restore Thread 1 State]
    F --> H[Restore Thread 2 State]
```

### 💻 Example

Suppose two users are interacting with an AI chatbot.

**User 1:**
- Thread ID: `user_101`
- Conversation: Asking about Python.
- Checkpoints: Store Python-related conversation state.

**User 2:**
- Thread ID: `user_102`
- Conversation: Asking about Java.
- Checkpoints: Store Java-related conversation state.

Both users have separate conversation histories.

### Python Example

```python
from langgraph.checkpoint.memory import InMemorySaver

checkpointer = InMemorySaver()

# Compile graph with a checkpointer
app = graph.compile(checkpointer=checkpointer)

# Thread configuration
config = {
    "configurable": {
        "thread_id": "user_101"
    }
}

# First interaction
result = app.invoke(
    {"messages": [{"role": "user", "content": "Hi, I am learning Python."}]},
    config=config
)

# Continue the same conversation
result = app.invoke(
    {"messages": [{"role": "user", "content": "Explain variables."}]},
    config=config
)
```

**Important:** Reusing the same `thread_id` allows LangGraph to access the saved state associated with that thread. A different `thread_id` creates a separate state history.

---

# 📊 Difference Between Persistence, Checkpoint and Thread

| Concept | Meaning | Purpose |
|---|---|---|
| Persistence | Ability to save and restore workflow state | Preserves workflow progress |
| Checkpoint | Snapshot of the graph state | Saves state at execution steps |
| Checkpointer | Component that saves and retrieves checkpoints | Manages checkpoint storage |
| Thread | Unique identifier for a workflow or conversation | Organizes checkpoints and state history |

## 🧠 Remember in Simple Words

- **Persistence:** The ability to save and restore workflow progress.
- **Checkpoint:** A snapshot of the workflow state.
- **Checkpointer:** The component that saves and retrieves snapshots.
- **Thread:** An identifier that keeps the checkpoints of a particular conversation or workflow organized.

### Complete Relationship

```mermaid
flowchart TD
    A[Persistence] --> B[Checkpointer]
    B --> C[Creates Checkpoints]
    C --> D[Organized by Thread ID]
    D --> E[Restore Previous State]
    E --> F[Resume Workflow]
```

---------------------------------------------------------------------------------------------

## 10. # 🎯 Benefits of Persistence in LangGraph

Persistence provides several important benefits that make LangGraph workflows more reliable, flexible, and easier to manage.

## 1. 🧠 Short-Term Memory

**Short-Term Memory** allows an AI application to remember recent interactions and maintain the current conversation context.

### Key Points

- Stores conversation history and recent interactions.
- Maintains context across multiple user messages.
- Uses threads to organize individual conversations.
- Helps the LLM provide context-aware responses.

### Example

A user asks:

```text
User: What is LangGraph?
AI: LangGraph is an orchestration framework.

User: What are its main components?
AI: Its main components are Nodes, Edges, and State.
```

The AI understands that "its" refers to LangGraph because the previous conversation is preserved.

---

## 2. 🛡️ Fault Tolerance

**Fault Tolerance** is the ability of a workflow to recover from failures or interruptions without losing all its previous progress.

### Key Points

- Checkpoints save workflow states during execution.
- If a failure occurs, the workflow can restore a previously saved state.
- It avoids repeating completed steps unnecessarily.
- Helps build reliable, production-grade AI applications.

### Example

Suppose an AI agent performs three tasks:

1. Search for job opportunities.
2. Analyze job descriptions.
3. Generate job recommendations.

If the workflow fails after completing the second task, it can resume from a saved checkpoint rather than starting from the beginning.

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Search Jobs]
    B --> C[Save Checkpoint 1]
    C --> D[Analyze Job Descriptions]
    D --> E[Save Checkpoint 2]
    E --> F[Generate Recommendations]

    F --> G{Execution Successful?}
    G -->|Yes| H([End])
    G -->|No| I[Restore Checkpoint 2]
    I --> F
```

---

## 3. 👨‍💻 Human-in-the-Loop (HITL)

**Human-in-the-Loop (HITL)** allows a workflow to pause and request human input, approval, or intervention before proceeding with an important action.

### Key Points

- Allows humans to review AI-generated decisions.
- Supports approval and rejection of actions.
- Helps prevent unwanted or risky operations.
- Persistence allows the workflow to pause and resume while preserving its state.

### Example

An AI recruitment agent generates an offer letter.

1. The AI prepares the offer letter.
2. The workflow pauses for human approval.
3. The recruiter reviews the offer.
4. If approved, the workflow sends the offer.
5. If rejected, the AI modifies the offer based on feedback.

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Generate Offer Letter]
    B --> C[Pause Workflow]
    C --> D[Human Reviews Offer]
    D --> E{Approved?}

    E -->|Yes| F[Send Offer Letter]
    E -->|No| G[Modify Offer]
    G --> B

    F --> H([End])
```

---

## 4. ⏳ Time Travel

**Time Travel** is a LangGraph feature that allows you to inspect and revisit previous checkpoints of a workflow.

It helps you understand previous execution states and, when appropriate, resume execution from an earlier checkpoint with a different input or decision.

### Key Points

- Allows inspection of previous workflow states.
- Helps debug and analyze workflow execution.
- Allows execution to resume from an earlier checkpoint.
- Supports exploring alternative execution paths.

### Example

Suppose an AI agent evaluates a job candidate.

1. The agent receives a candidate's resume.
2. It analyzes the candidate's skills.
3. It generates a recommendation.
4. A checkpoint is saved.
5. Later, you can revisit an earlier checkpoint and explore a different decision or updated input.

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Analyze Resume]
    B --> C[Evaluate Candidate]
    C --> D[Save Checkpoint 1]
    D --> E[Generate Recommendation]
    E --> F[Save Checkpoint 2]
    F --> G([End])

    D -.-> H[Revisit Previous Checkpoint]
    H --> I[Change Input or Decision]
    I --> J[Resume Execution]
```

---

## ⭐ Summary: Benefits of Persistence

| Benefit | Purpose |
|---|---|
| Short-Term Memory | Maintains recent conversation context. |
| Fault Tolerance | Helps recover from workflow failures. |
| Human-in-the-Loop | Allows human approval and intervention. |
| Time Travel | Allows inspection and revisiting of previous checkpoints. |

### 🧠 Remember

- **Short-Term Memory:** Remember previous interactions.
- **Fault Tolerance:** Recover from failures.
- **HITL:** Ask humans before important actions.
- **Time Travel:** Revisit previous workflow states.

-------------------------------------------------------------------------------------------

## 11. # 🌊 What is Streaming in LLMs?

**Streaming** in LLMs means the model starts sending tokens (words) as soon as they are generated, instead of waiting for the entire response to be ready before returning it.

In simple words, streaming allows users to see the AI's response gradually rather than waiting for the complete answer.

## ⚡ Why Streaming?

1. **Faster Response Time**
   - Reduces waiting time.
   - Helps reduce user drop-off rates.

2. **Mimics Human-Like Conversation**
   - Builds trust.
   - Makes the interaction feel natural.
   - Keeps users engaged.

3. **Important for Multi-Modal UIs**
   - Useful when building interfaces that handle different types of content.

4. **Better User Experience for Long Outputs**
   - Particularly useful when generating long responses, such as code.

5. **Cancellation Support**
   - Users can cancel generation midway.
   - Helps save tokens and computational resources.

6. **Interleaving UI Updates**
   - Allows applications to display updates while the model is working.
   - Examples:
     - Show "Thinking..."
     - Display tool execution results.
     - Show intermediate updates.

## 🔄 How Streaming Works

Instead of generating the entire response first, the LLM sends generated tokens progressively to the application.

### Flowchart

```mermaid
flowchart TD
    A([User Sends Query]) --> B[LLM Starts Generating]
    B --> C[Generate Tokens]
    C --> D[Send Tokens to UI]
    D --> E{Generation Complete?}
    E -->|No| C
    E -->|Yes| F([Display Complete Response])
```

## 💡 Example

**User Query:**

"What is Artificial Intelligence?"

**Without Streaming:**

```text
User Query
    ↓
LLM Generates Entire Response
    ↓
Wait Until Generation Completes
    ↓
Display Complete Response
```

**With Streaming:**

```text
User Query
    ↓
LLM Starts Generating
    ↓
"What"
    ↓
"What is"
    ↓
"What is Artificial"
    ↓
"What is Artificial Intelligence?"
    ↓
Complete Response
```

## 🌍 Real-World Example

Consider ChatGPT generating a long explanation.

1. You enter a question.
2. ChatGPT starts generating the response.
3. The first few words appear immediately.
4. The remaining words appear progressively.
5. You can read the answer while it is still being generated.

This is an example of **Streaming**.

## 🧠 Key Takeaways

- **Streaming:** Sends generated tokens progressively.
- **Without Streaming:** Waits for the complete response before displaying it.
- **Main Advantage:** Faster perceived response time and better user experience.
# 🔍 What is LangSmith?

**LangSmith** is a unified observability and evaluation platform where teams can debug, test, and monitor AI application performance.

It helps developers understand how their LLM applications work, identify errors, track execution, and evaluate the quality of AI-generated responses.

## 🎯 What Does LangSmith Trace?

A **Trace** represents the complete execution of a particular request or operation in an AI application.

It captures the following information:

1. **Input and Output**
   - Records the input given to the application and the output generated by it.

2. **Intermediate Steps**
   - Captures all the intermediate steps performed during execution.

3. **Latency**
   - Measures the time taken by the application or individual operations.

4. **Token Usage**
   - Tracks the number of tokens consumed by the LLM.

5. **Cost**
   - Helps monitor the cost associated with model usage.

6. **Errors**
   - Captures errors that occur during execution.

7. **Tags**
   - Helps categorize and organize traces.

8. **Metadata**
   - Stores additional information about the execution.

9. **Feedback**
   - Allows users or evaluators to provide feedback on the generated output.

## 🧩 Core Concepts of LangSmith

The three important concepts are:

1. **Project**
2. **Trace**
3. **Run**

### 1. 📁 Project

A **Project** is a workspace where traces generated by an application are organized and grouped together.

- Helps organize application executions.
- Can contain multiple traces.
- Makes debugging and monitoring easier.

**Example:**

Suppose you build an AI chatbot using LangChain.

You can create a project named `AI Chatbot`, where all chatbot execution traces are stored.

### 2. 🔍 Trace

A **Trace** represents the complete execution of a request through an application.

- Contains the complete execution flow.
- Includes input and output.
- Captures intermediate operations.
- Helps identify where errors or delays occur.

**Example:**

When a user asks a question to an AI chatbot, the trace can capture:

- User query
- Retriever execution
- Prompt generation
- LLM execution
- Final response

### 3. ⚙️ Run

A **Run** represents an individual operation or step performed during a trace.

- Each operation can be recorded as a run.
- Captures inputs and outputs of that operation.
- Tracks execution time and errors.
- Helps identify which individual step is causing problems.

**Example:**

In an AI chatbot, individual runs might represent:

- Embedding generation
- Vector database retrieval
- Prompt construction
- LLM invocation

## 🔄 Relationship Between Project, Trace, and Run

```mermaid
flowchart TD
    A[LangSmith] --> B[Project]
    B --> C[Trace 1]
    B --> D[Trace 2]
    B --> E[Trace 3]

    C --> F[Run 1]
    C --> G[Run 2]
    C --> H[Run 3]

    D --> I[Run 1]
    D --> J[Run 2]

    E --> K[Run 1]
    E --> L[Run 2]
```

## 🌍 Real-World Example

Consider an AI-powered customer support chatbot built using LangChain.

A customer asks:

"What is the status of my order?"

The application performs the following operations:

1. Receives the customer's query.
2. Retrieves order information from a database.
3. Creates a prompt using the retrieved information.
4. Sends the prompt to an LLM.
5. Generates the final response.

In LangSmith:

- **Project:** Customer Support Chatbot
- **Trace:** Complete execution of the customer's request.
- **Runs:** Individual operations such as database retrieval, prompt generation, and LLM invocation.

### Execution Flow

```mermaid
flowchart TD
    A([Customer Query]) --> B[Project: Customer Support Chatbot]
    B --> C[Trace: Order Status Request]

    C --> D[Run 1: Receive Query]
    D --> E[Run 2: Database Retrieval]
    E --> F[Run 3: Prompt Generation]
    F --> G[Run 4: LLM Invocation]
    G --> H[Run 5: Generate Response]
    H --> I([Final Response])

    C -.-> J[Trace Monitoring]
    J --> K[Input / Output]
    J --> L[Latency]
    J --> M[Token Usage]
    J --> N[Errors and Feedback]
```

## 🧠 Key Takeaways

- **LangSmith:** Platform for debugging, testing, evaluating, and monitoring AI applications.
- **Project:** Organizes application traces.
- **Trace:** Represents the complete execution of a request.
- **Run:** Represents an individual operation within a trace.

**Remember:**

Project → Contains Traces → Traces contain Runs.

-----------------------------------------------------------------------

# 🔌 What is MCP (Model Context Protocol)?

**MCP stands for Model Context Protocol.**

MCP is an open protocol that helps AI applications connect with external tools, databases, files, and services.

In simple words, **MCP acts as a bridge between an AI application and external systems.**

It allows an AI model to access information and perform actions using external services without requiring a separate custom integration for every service.

### 💡 Example

Suppose you have an AI chatbot and you want it to:

- Read files from your computer.
- Search information on GitHub.
- Retrieve data from a database.
- Send emails.
- Access external APIs.

MCP makes it easier to connect these services to your AI application.

---

# 1. Why Do We Need MCP?

Without MCP, developers often need to write separate integration code to connect different services with their AI applications.

MCP provides a common way to connect AI applications with external services.

### Benefits of MCP

1. **Standardization**
   - Provides a common way for AI applications to communicate with external services.

2. **Reusability**
   - The same MCP server can be used by multiple compatible AI applications.

3. **Flexibility**
   - Easily connect different tools, databases, files, and APIs.

4. **Scalability**
   - An AI application can connect to multiple MCP servers.

5. **Easy Integration**
   - Reduces the need to write separate integration logic for every external service.

---

# 2. Architecture of MCP

MCP follows a **Client-Server Architecture**.

It consists of three main components:

### 1. MCP Host

The MCP Host is the main AI application where the user interacts with the AI.

**Responsibilities:**
- Receives user queries.
- Manages the LLM.
- Manages MCP clients.
- Controls communication with external services.

**Examples:**
- Claude Desktop
- AI-powered IDEs
- Custom AI applications

### 2. MCP Client

The MCP Client acts as a connection between the MCP Host and MCP Server.

**Responsibilities:**
- Connects to MCP servers.
- Sends requests to MCP servers.
- Receives responses from MCP servers.
- Maintains communication with the server.

### 3. MCP Server

An MCP Server is a program that provides external capabilities to an AI application.

It can provide access to:
- Tools
- Resources
- Prompts

**Examples:**
- GitHub MCP Server
- File System MCP Server
- Database MCP Server
- Google Drive MCP Server

### 🔄 MCP Architecture Flowchart

```mermaid
flowchart TD
    A[User] --> B[MCP Host / AI Application]
    B --> C[LLM]
    B --> D[MCP Client]

    D <-->|MCP Communication| E[MCP Server]

    E --> F[Tools]
    E --> G[Resources]
    E --> H[Prompts]

    F --> I[External APIs]
    G --> J[Files and Databases]
    H --> K[Reusable Instructions]

    I --> E
    J --> E
    K --> E
```

**Remember:**

- Host = Main AI Application
- Client = Connects to the Server
- Server = Provides external capabilities

---

# 3. Core Features of MCP

MCP servers can expose three important capabilities.

## 3.1 Tools 🛠️

Tools are functions that allow an AI application to perform actions.

**Examples:**
- Search the web.
- Read or write files.
- Execute database queries.
- Send emails.
- Call external APIs.

**Real-world example:**

If a user asks, "Send an email to my professor", the AI can use an email tool to perform that action.

## 3.2 Resources 📂

Resources provide information or data to an AI application.

**Examples:**
- PDF documents.
- Text files.
- Database records.
- Configuration files.
- Application data.

**Real-world example:**

If a user asks, "What is mentioned in my project documentation?", the AI can access the document through an MCP resource.

## 3.3 Prompts 📝

Prompts are reusable instructions or templates that help users perform common tasks.

**Examples:**
- Code review instructions.
- Data analysis templates.
- Customer support templates.
- Report generation templates.

**Real-world example:**

A developer can use a reusable code review prompt to ask the AI to check code for errors and suggest improvements.

### Comparison of Tools, Resources, and Prompts

| Feature | Purpose | Example |
|---|---|---|
| Tools | Perform actions | Send an email |
| Resources | Provide information | Read a PDF |
| Prompts | Provide reusable instructions | Code review template |

---

# 4. How Does MCP Work?

Let's understand the working process step by step.

1. The user sends a query to the AI application.
2. The LLM understands the user's request.
3. If external information or an action is required, the AI application uses an MCP Client.
4. The MCP Client communicates with the appropriate MCP Server.
5. The MCP Server provides the requested capability.
6. If a tool is requested, the MCP Server executes the tool.
7. The result is sent back to the MCP Client.
8. The AI uses the result to generate the final response.

### 🔄 Working Flowchart

```mermaid
flowchart TD
    A([User Query]) --> B[AI Application]
    B --> C[LLM]
    C --> D{External Information Required?}

    D -->|No| E[Generate Response]

    D -->|Yes| F[MCP Client]
    F --> G[MCP Server]
    G --> H[Execute Tool or Access Resource]
    H --> I[Return Result]
    I --> F
    F --> C

    C --> J[Generate Final Response]
    E --> K([User])
    J --> K
```

---

# 5. Real-World Example of MCP

### Scenario: AI Assistant Connected to GitHub

Imagine you have an AI chatbot connected to GitHub through a GitHub MCP Server.

**User Query:**

"Find my recent GitHub repositories and summarize their purpose."

### Working Process

1. The user asks the AI assistant to find recent repositories.
2. The LLM understands that GitHub access is required.
3. The MCP Client connects to the GitHub MCP Server.
4. The GitHub MCP Server uses its available tools to retrieve repository information.
5. The repository information is returned to the AI application.
6. The LLM analyzes the information.
7. The AI provides a summary of the repositories.

### Flowchart

```mermaid
flowchart TD
    A([User Query]) --> B[AI Assistant]
    B --> C[LLM]
    C --> D[MCP Client]
    D --> E[GitHub MCP Server]
    E --> F[GitHub API]
    F --> G[Repository Information]
    G --> E
    E --> D
    D --> H[LLM Summarizes Data]
    H --> I([Final Response])
```

---

# 6. MCP vs Traditional Tool Integration

| Feature | Traditional Integration | MCP |
|---|---|---|
| Communication | Custom integration for each service | Standardized protocol |
| Reusability | Often requires additional integration work | MCP servers can be reused |
| Flexibility | Depends on implementation | Supports standard capabilities |
| Scalability | Integrations can become difficult to manage | Multiple MCP servers can be connected |
| Development | Separate integration logic | Common communication protocol |

---

# 7. MCP vs LangChain Tools vs LangGraph ToolNode

These three concepts are related, but they perform different tasks.

| Component | Purpose |
|---|---|
| LangChain Tools | Define functions that an LLM can call. |
| LangGraph ToolNode | Executes tool calls inside a LangGraph workflow. |
| MCP | Provides a standard way to connect AI applications with external services. |

### Important Point

MCP does not replace LangChain or LangGraph.

We can use MCP with LangChain and LangGraph to connect external tools and services to our AI applications.

### Simple Flowchart

```mermaid
flowchart TD
    A[AI Application] --> B[LangChain / LangGraph]
    B --> C[MCP Client]
    C <--> D[MCP Server]
    D --> E[External Tools]
    D --> F[Databases]
    D --> G[External Services]
```

---

# 8. 🧠 Important Points to Remember

- MCP stands for **Model Context Protocol**.
- MCP is an open protocol used to connect AI applications with external services.
- MCP follows a Client-Server Architecture.
- MCP has three main components:
  1. MCP Host
  2. MCP Client
  3. MCP Server
- MCP servers can expose three main capabilities:
  1. Tools
  2. Resources
  3. Prompts
- Tools are used to perform actions.
- Resources are used to access information.
- Prompts are reusable instruction templates.
- MCP can be integrated with LangChain and LangGraph.

### ⭐ Easy Way to Remember

**MCP = A Bridge Between AI and External Services.**

```text
AI Application
      |
      v
  MCP Client
      |
      v
  MCP Server
      |
      v
External Tools / APIs / Databases
```

**Real-world analogy:**

Think of MCP like a USB-C port.

Just as USB-C provides a standard way to connect different devices, MCP provides a standard way for AI applications to connect with different external services.

-------------------------------------------------------------------------------


# ⚡ What are Async and Await in Python?

**Async and Await** are Python keywords used to write asynchronous code.

They allow a program to perform other tasks while waiting for an operation to complete, instead of blocking the entire execution.

They are especially useful for:
- API calls
- Database operations
- Network requests
- File operations (when using asynchronous libraries)
- Handling multiple user requests
- Building AI applications and chatbots

## 1. What is Synchronous Programming?

Synchronous programming means executing instructions one after another.

A task must finish before the next task starts.

### Example

```python
import time

def task1():
    print("Task 1 Started")
    time.sleep(3)
    print("Task 1 Completed")

def task2():
    print("Task 2 Started")
    print("Task 2 Completed")

task1()
task2()
```

**Output:**

```text
Task 1 Started
(wait for 3 seconds)
Task 1 Completed
Task 2 Started
Task 2 Completed
```

**Problem:** Task 2 has to wait until Task 1 finishes, even though Task 1 is just waiting.

## 2. What is Asynchronous Programming?

Asynchronous programming allows a program to switch to another task while the current task is waiting for an operation to complete.

Instead of blocking the entire program, it allows other tasks to make progress.

### Example

```python
import asyncio

async def task1():
    print("Task 1 Started")
    await asyncio.sleep(3)
    print("Task 1 Completed")

async def task2():
    print("Task 2 Started")
    print("Task 2 Completed")

async def main():
    await asyncio.gather(task1(), task2())

asyncio.run(main())
```

**Possible Output:**

```text
Task 1 Started
Task 2 Started
Task 2 Completed
(wait for 3 seconds)
Task 1 Completed
```

Here, Task 2 can execute while Task 1 is waiting.

---

## 3. What is Async?

`async` is a keyword used to define an asynchronous function.

A function defined using `async def` is called a coroutine function.

### Syntax

```python
async def function_name():
    # Asynchronous operations
    pass
```

**Example:**

```python
async def greet():
    print("Hello!")
```

Important points:
- `async def` defines a coroutine function.
- Calling it creates a coroutine object.
- The coroutine needs to be awaited or scheduled to execute.

## 4. What is Await?

`await` is a keyword used inside an asynchronous function to wait for an awaitable operation to complete.

While waiting, the event loop can run other available tasks.

### Syntax

```python
async def function_name():
    result = await some_async_operation()
```

**Example:**

```python
import asyncio

async def fetch_data():
    print("Fetching data...")
    await asyncio.sleep(2)
    print("Data received!")

asyncio.run(fetch_data())
```

**Output:**

```text
Fetching data...
(wait for 2 seconds)
Data received!
```

Important points:
- `await` is generally used inside an `async def` function.
- It suspends the current coroutine until the awaited operation completes.
- Other tasks can run during that waiting time.
- `await` does not automatically make a blocking function asynchronous.

---

## 5. How Async and Await Work Together

1. `async` defines an asynchronous function.
2. The function is called and produces a coroutine.
3. The event loop schedules the coroutine.
4. When the coroutine encounters `await`, it suspends while waiting for the operation.
5. The event loop can execute other ready tasks.
6. Once the awaited operation completes, the suspended coroutine resumes.

### 🔄 Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Define async function]
    B --> C[Run coroutine using event loop]
    C --> D[Execute statements]
    D --> E{Await encountered?}
    E -->|No| F[Continue execution]
    E -->|Yes| G[Suspend current coroutine]
    G --> H[Event loop runs other tasks]
    H --> I[Awaited operation completes]
    I --> J[Resume suspended coroutine]
    J --> F
    F --> K{More statements?}
    K -->|Yes| D
    K -->|No| L([Finish])
```

---

## 6. Difference Between Synchronous and Asynchronous Programming

| Feature | Synchronous | Asynchronous |
|---|---|---|
| Execution | One operation at a time | Multiple tasks can make progress |
| Waiting | Blocks the current execution flow | Suspends the current coroutine |
| Performance | Can be slower for I/O-heavy workloads | Can improve I/O concurrency |
| Keywords | Normal functions | `async` and `await` |
| Best Use | Simple sequential operations | API calls, network requests, database operations |

---

## 7. Real-World Example 🌍

Imagine you are building an AI chatbot.

When a user sends a question, your application needs to call an LLM API.

The API may take a few seconds to respond.

**Without Async:**
- The application waits for the API response.
- The current execution flow is blocked.
- Other work may have to wait.

**With Async:**
- The application sends the API request.
- While waiting for the response, the event loop can process other tasks.
- When the API responds, the coroutine resumes.
- The chatbot displays the response.

### Flowchart

```mermaid
flowchart TD
    A([User sends query]) --> B[Chatbot receives query]
    B --> C[Send asynchronous API request]
    C --> D[Await API response]
    D --> E[Event loop handles other tasks]
    E --> F[API response received]
    F --> G[Process response]
    G --> H([Display answer])
```

---

## 8. Example: Calling Multiple APIs Concurrently

Suppose you need to retrieve data from three different APIs.

Instead of waiting for each API one by one, you can run the requests concurrently.

```python
import asyncio

async def api1():
    print("API 1 Started")
    await asyncio.sleep(3)
    print("API 1 Completed")

async def api2():
    print("API 2 Started")
    await asyncio.sleep(2)
    print("API 2 Completed")

async def api3():
    print("API 3 Started")
    await asyncio.sleep(1)
    print("API 3 Completed")

async def main():
    await asyncio.gather(
        api1(),
        api2(),
        api3()
    )

asyncio.run(main())
```

**Possible Output:**

```text
API 1 Started
API 2 Started
API 3 Started
API 3 Completed
API 2 Completed
API 1 Completed
```

**Explanation:**

- API 1 takes 3 seconds.
- API 2 takes 2 seconds.
- API 3 takes 1 second.
- All three operations make progress concurrently.
- The total waiting time is approximately 3 seconds instead of 6 seconds.

*Note: This example simulates waiting using `asyncio.sleep()`. Real API calls need an asynchronous HTTP client, such as `httpx.AsyncClient` or `aiohttp`.*

---

## 9. Important Points to Remember 🧠

1. `async` is used to define asynchronous functions.
2. `await` is used to wait for an awaitable operation.
3. An async function returns a coroutine when called.
4. The event loop manages and schedules asynchronous tasks.
5. `asyncio.gather()` can run multiple awaitables concurrently.
6. Async programming is especially useful for I/O-bound operations.
7. Async programming does not automatically make CPU-intensive tasks faster.
8. Using `await` with a normal blocking function does not make that function non-blocking.

### ⭐ Easy Way to Remember

- **async** → Defines a function that can run asynchronously.
- **await** → Waits for an asynchronous operation while allowing other tasks to run.
- **Event Loop** → Manages and schedules asynchronous tasks.
- **asyncio.gather()** → Runs multiple awaitables concurrently.




# 🔌 What is MCP (Model Context Protocol)?

## 1. Introduction

MCP stands for **Model Context Protocol**.

MCP is an open standard protocol that allows AI applications (LLMs) to connect with external tools, data sources, and services.

In simple words, MCP acts as a bridge between an AI application and external systems.

Using MCP, an AI model can interact with external tools such as:
- File systems
- Databases
- Web search
- APIs
- Calculator
- GitHub
- Weather services

### Real-World Example

Imagine you ask an AI assistant:

"Add 100 and 200."

The AI model itself may not need to perform the calculation. It can request an arithmetic tool through MCP.

The tool performs the calculation and returns `300` to the AI application.

---

## 2. Why Do We Need MCP?

Without MCP, developers often need to write separate integrations for connecting AI applications with different tools.

MCP provides a standardized way to connect AI applications with external systems.

### Benefits of MCP

1. **Standardization:** Provides a common protocol for connecting AI applications with tools and data.
2. **Reusability:** The same MCP server can be connected to different MCP clients.
3. **Flexibility:** Supports different tools and data sources.
4. **Scalability:** Makes it easier to add new tools and services.
5. **Separation of Concerns:** Keeps tool implementation separate from the AI application.

---

## 3. Architecture of MCP

MCP mainly consists of three components:

### 1. MCP Host

- The application in which the AI assistant operates.
- Manages the AI model and MCP clients.
- Examples: Claude Desktop and other MCP-enabled AI applications.

### 2. MCP Client

- Created and managed by the MCP Host.
- Establishes a connection with an MCP Server.
- Sends requests and receives responses.

### 3. MCP Server

- Provides tools, resources, and prompts to the MCP Client.
- Connects to external systems and performs requested operations.
- Examples: Calculator server, database server, and file system server.

### MCP Architecture Diagram

```mermaid
flowchart TD
    A[User] --> B[MCP Host / AI Application]
    B --> C[AI Model]
    B --> D[MCP Client]
    D <-->|MCP Protocol| E[MCP Server]
    E --> F[External Tools / APIs / Database]
    F --> E
    E --> D
    D --> B
    B --> A
```

---

## 4. How Does MCP Work?

MCP works through communication between the Host, Client, and Server.

### Step-by-Step Working

1. **User Request:** The user gives a request to the AI application.

2. **AI Understanding:** The AI model understands the user's request and identifies whether an external tool is required.

3. **Tool Discovery:** The MCP Client communicates with the MCP Server and discovers the available tools.

4. **Tool Selection:** The AI model selects the appropriate tool based on the user's request.

5. **Tool Execution Request:** The MCP Client sends a tool execution request to the MCP Server.

6. **Tool Execution:** The MCP Server executes the requested operation.

7. **Result Returned:** The MCP Server sends the result back to the MCP Client.

8. **Final Response:** The AI model uses the result and provides an answer to the user.

### Working Flowchart

```mermaid
flowchart TD
    A[User Sends Request] --> B[AI Model Understands Request]
    B --> C{External Tool Required?}
    C -->|No| D[Generate Direct Response]
    C -->|Yes| E[MCP Client]
    E --> F[MCP Server]
    F --> G[Execute Requested Tool]
    G --> H[Return Tool Result]
    H --> I[AI Model Processes Result]
    I --> J[Final Response to User]
    D --> J
```

---

## 5. Core Features of MCP

MCP servers can expose three important capabilities:

### 1. Tools

- Tools are executable functions that an AI application can request.
- They allow AI applications to perform operations.

Examples:
- Addition
- Subtraction
- Web search
- Sending emails
- Querying databases

### 2. Resources

- Resources provide data or information to an AI application.
- They are generally used to expose contextual information.

Examples:
- Files
- Database records
- Documents
- Application data

### 3. Prompts

- Prompts are reusable prompt templates provided by an MCP Server.
- They help standardize common interactions with an AI model.

Examples:
- Code review prompt
- Summarization prompt
- Report generation prompt

---

## 6. Example: Arithmetic MCP Server

Consider an arithmetic MCP Server that provides the following tools:

- `add()` – Performs addition.
- `subtract()` – Performs subtraction.
- `multiply()` – Performs multiplication.
- `divide()` – Performs division.
- `power()` – Calculates powers.
- `modulus()` – Calculates the remainder.

Suppose the user asks:

"Calculate 100 + 200."

The following process happens:

1. The AI model understands that addition is required.
2. The AI application requests the `add` tool.
3. The MCP Client sends the request to the Arithmetic MCP Server.
4. The server executes `add(100, 200)`.
5. The server returns `300`.
6. The AI model generates the final response.

### Example Flow

```mermaid
sequenceDiagram
    participant U as User
    participant H as MCP Host
    participant M as AI Model
    participant C as MCP Client
    participant S as Arithmetic MCP Server

    U->>H: Calculate 100 + 200
    H->>M: Understand request
    M-->>H: Use add tool
    H->>C: Request add(100, 200)
    C->>S: Call add tool
    S->>S: Execute addition
    S-->>C: Return 300
    C-->>H: Tool result
    H->>M: Provide result
    M-->>H: Final answer
    H-->>U: The answer is 300
```

---

## 7. MCP vs Traditional API Integration

| MCP | Traditional API Integration |
|---|---|
| Standardized protocol for AI application context and tool integration. | Developers integrate individual APIs using their respective interfaces. |
| Supports tools, resources, and prompts. | Usually exposes application-specific endpoints. |
| Uses MCP clients and servers. | Uses API clients and servers. |
| Designed for interoperability between MCP-compatible applications and servers. | Integration depends on the API and its implementation. |

---

## 8. Key Takeaways

- MCP stands for Model Context Protocol.
- MCP is an open standard for connecting AI applications with external tools and data.
- MCP has three main architectural components: Host, Client, and Server.
- MCP servers can expose Tools, Resources, and Prompts.
- MCP makes external integrations more standardized and reusable.
- MCP does not replace the AI model; it provides a standardized way for AI applications to access external capabilities.

-------------------------------------------------------------


# 👨‍💻 Human-in-the-Loop (HITL)

## 1. What is HITL?

**HITL (Human-in-the-Loop)** is a design approach in AI systems where a human actively participates at critical points of the AI workflow — either to supervise, approve, correct, or guide the model's output.

Think of HITL as putting a human checkpoint inside an AI pipeline so that important decisions are not made autonomously by the model.

### Simple Explanation

Normally, an AI agent can independently perform tasks such as:

- Searching for information.
- Generating content.
- Making decisions.
- Executing tools.
- Sending emails or publishing posts.

However, sometimes we don't want an AI agent to perform every action independently.

We want a human to review the action before it is executed.

This is where HITL comes into the picture.

### Real-World Example

Imagine you are developing an AI Social Media Manager Agent.

You give it a topic:

"Generate a post about Generative AI."

The AI agent:
1. Researches the topic.
2. Generates a social media post.
3. Sends the generated post to a human for approval.
4. Waits for the human's decision.
5. Publishes the post only if the human approves it.

Here, the human acts as a checkpoint between content generation and publication.

---

## 2. Why Does HITL Exist?

HITL exists mainly for two important reasons:

### 1. To Help Agentic Systems

Agentic AI systems can independently plan, reason, and execute tasks.

However, not every action should be performed without human supervision.

For example:

- An AI agent generates an email.
- An AI agent prepares a financial transaction.
- An AI agent creates a social media post.
- An AI agent modifies important files.

Before executing sensitive or important actions, human approval can be required.

### 2. To Add Accountability

AI systems can sometimes generate incorrect information or make inappropriate decisions.

Human involvement provides an opportunity to:

- Review AI decisions.
- Correct incorrect outputs.
- Reject unwanted actions.
- Take responsibility for important decisions.

### What Does HITL Ensure?

**1. Accuracy**

Humans can identify incorrect information and correct AI-generated outputs.

**2. Safety**

Humans can prevent potentially harmful or unwanted actions.

**3. Ethical Alignment**

Human reviewers can check whether AI-generated decisions follow ethical principles and organizational rules.

**4. Better User Experience**

Users can review, modify, and approve outputs according to their requirements.

---

## 3. Common HITL Patterns

There are four common HITL patterns.

### 1. Action Approval Pattern

**Meaning:** Approve or reject an action before execution.

In this pattern, the AI agent prepares an action, but it cannot execute that action until a human approves it.

#### Example

An AI email agent prepares an email.

Before sending:
- The email is displayed to the user.
- The user reviews it.
- The user approves or rejects it.
- The email is sent only after approval.

#### Workflow

```mermaid
flowchart TD
    A["User Request"] --> B["AI Agent"]
    B --> C["Prepare Action"]
    C --> D["Human Approval"]
    D --> E{"Approved?"}
    E -->|Yes| F["Execute Action"]
    E -->|No| G["Reject Action"]
    F --> H["End"]
    G --> H
```

**Key Point:** The human controls whether the AI agent is allowed to execute the action.

### 2. Output Review / Edit Pattern

**Meaning:** Review and modify the AI-generated output before using it.

In this pattern, the AI agent generates an output and sends it to a human for review.

The human can:
- Accept the output.
- Edit the output.
- Reject the output.

#### Example

An AI content-writing agent generates a LinkedIn post.

The human reviews the post and modifies a few sentences before publishing it.

#### Workflow

```mermaid
flowchart TD
    A["User Request"] --> B["AI Agent"]
    B --> C["Generate Output"]
    C --> D["Human Review"]
    D --> E{"Decision"}
    E -->|Accept| F["Use Output"]
    E -->|Edit| G["Modify Output"]
    E -->|Reject| H["Generate Again"]
    G --> F
    H --> C
    F --> I["End"]
```

**Key Point:** The human improves the quality of the AI-generated output.

### 3. Ambiguity Clarification Pattern

**Meaning:** Ask the human for clarification when the user's request is unclear or incomplete.

Sometimes, AI agents receive ambiguous instructions.

Instead of making assumptions, the agent asks the user for additional information.

#### Example

User says:

"Book a ticket for tomorrow."

The AI agent does not know:
- The destination.
- The departure location.
- The preferred time.
- The number of passengers.

Therefore, it asks the user for clarification.

#### Workflow

```mermaid
flowchart TD
    A["User Request"] --> B["AI Agent"]
    B --> C{"Request Clear?"}
    C -->|Yes| D["Continue Processing"]
    C -->|No| E["Ask Human for Clarification"]
    E --> F["Receive Additional Information"]
    F --> B
    D --> G["Generate Final Result"]
```

**Key Point:** Human input helps the AI agent understand incomplete or ambiguous requests.

### 4. Escalation Pattern

**Meaning:** Transfer a task to a human when the AI agent cannot confidently handle it.

Sometimes, an AI agent encounters:
- Complex problems.
- Sensitive decisions.
- Unexpected situations.
- Low-confidence results.
- Tasks outside its capabilities.

In such cases, the agent escalates the task to a human expert.

#### Example

An AI customer support agent cannot resolve a complicated payment dispute.

Instead of generating an uncertain answer, it transfers the conversation to a human support representative.

#### Workflow

```mermaid
flowchart TD
    A["User Request"] --> B["AI Agent"]
    B --> C["Analyze Problem"]
    C --> D{"Can AI Handle It?"}
    D -->|Yes| E["AI Resolves Problem"]
    D -->|No| F["Escalate to Human"]
    F --> G["Human Expert Reviews"]
    G --> H["Human Resolves Problem"]
    E --> I["End"]
    H --> I
```

**Key Point:** The human takes over when the AI agent cannot safely or effectively complete the task.

---

## 4. How Does HITL Work?

Let's understand HITL using an AI Social Media Manager Agent.

Suppose we want to create an AI agent that researches a topic and publishes a social media post.

The workflow contains two main parts:

1. Frontend
2. Backend

### 4.1 Frontend

The frontend is the interface through which the user interacts with the AI agent.

For example, we can build the frontend using Streamlit.

The frontend contains:

- Input field: Enter the topic.
- Submit button: Send the topic to the backend.
- Approval interface: Review the generated post.
- Approve button: Approve the post.
- Reject button: Reject the post.

Example:

The user enters:

"Generative AI"

Then clicks Submit.

The topic is sent to the backend for processing.

### 4.2 Backend

The backend contains the actual AI workflow.

We can implement the workflow using LangGraph.

The backend contains the following nodes:

**START**

The workflow begins when the user submits a topic.

**RESEARCH**

The AI agent researches the given topic and collects relevant information.

**POST**

The AI agent generates a social media post using the research results.

Before publishing, the workflow pauses and waits for human approval.

**END**

After the human approves the post and the publishing operation succeeds, the workflow finishes.

### Overall Architecture

```mermaid
flowchart TD
    A["Frontend: Streamlit"] --> B["User Enters Topic"]
    B --> C["Submit Button"]
    C --> D["Backend: LangGraph"]
    D --> E["START"]
    E --> F["RESEARCH"]
    F --> G["POST GENERATION"]
    G --> H["HITL CHECKPOINT"]
    H --> I{"Human Decision"}
    I -->|Approve| J["Publish Post"]
    I -->|Reject| K["Stop or Revise Post"]
    K --> G
    J --> L["END"]
```

---

## 5. How HITL Works in LangGraph

LangGraph provides built-in support for implementing Human-in-the-Loop workflows.

One important mechanism is called **Interrupt**.

An interrupt allows a LangGraph workflow to pause its execution and wait for human input.

After receiving human input, the workflow can resume from the paused point.

### Important Concepts

**1. interrupt()**

- Pauses the graph at a particular point.
- Sends information to the external application.
- Waits for human input before continuing.

**2. Command(resume=...)**

- Used to provide the human's decision.
- Resumes the paused workflow.
- Passes the human response back to the interrupted node.

**3. Checkpointer**

- Saves the graph's execution state.
- Allows the workflow to resume after interruption.
- Preserves information associated with a conversation thread.

**4. Thread ID**

- Identifies a particular workflow execution or conversation.
- Allows the application to resume the correct paused workflow.

### LangGraph HITL Workflow

```mermaid
flowchart TD
    A["START"] --> B["Research Node"]
    B --> C["Generate Post"]
    C --> D["interrupt(): Wait for Human"]
    D --> E["Human Reviews Post"]
    E --> F{"Approved?"}
    F -->|Yes| G["Publish Node"]
    F -->|No| H["Revise or Stop"]
    G --> I["END"]
    H --> I
```

### Important Note

For an interrupt-based workflow, a checkpointer must be configured.

When the workflow pauses, its state is saved.

The application can later resume the workflow using the same thread ID and a resume command.

---

## 6. Practical Example: AI Social Media Manager

Let's understand the complete process.

### User Input

"Create a LinkedIn post about Agentic AI."

### Step 1: Research

The AI agent searches for relevant information about Agentic AI.

### Step 2: Generate Post

The AI agent prepares a LinkedIn post using the research.

### Step 3: Human Review

The generated post is displayed on the frontend.

The human can review the content.

### Step 4: Human Decision

There are two possibilities:

**Option A: Approve**

- The human clicks Approve.
- The workflow resumes.
- The publishing tool executes.
- The post is published.

**Option B: Reject**

- The human clicks Reject.
- The publishing operation is not executed.
- The workflow can stop or send the content for revision.

### Complete Workflow

```mermaid
flowchart TD
    A["User Enters Topic"] --> B["LangGraph Workflow"]
    B --> C["Research Topic"]
    C --> D["Generate LinkedIn Post"]
    D --> E["Save Workflow State"]
    E --> F["Pause for Human Approval"]
    F --> G["Display Post in Streamlit"]
    G --> H{"Human Decision"}
    H -->|Approve| I["Resume Workflow"]
    I --> J["Publish Post"]
    J --> K["END"]
    H -->|Reject| L["Do Not Publish"]
    L --> M["Revise or Stop"]
```

---

## 7. HITL Advantages

1. **Human Control:** Humans can control important AI decisions.
2. **Improved Accuracy:** Humans can correct incorrect outputs.
3. **Risk Reduction:** Sensitive actions can be reviewed before execution.
4. **Accountability:** Important decisions receive human supervision.
5. **Better Reliability:** AI agents can request assistance when necessary.
6. **Flexibility:** Humans can approve, reject, modify, or clarify AI outputs.

---

## 8. Difference Between HITL and Fully Autonomous AI

| Human-in-the-Loop AI | Fully Autonomous AI |
|---|---|
| Human participates at important decision points. | AI performs tasks independently. |
| Requires human approval for configured actions. | Does not require human approval for every action. |
| Provides human supervision. | Operates with greater autonomy. |
| Useful for sensitive operations. | Useful for suitable repetitive and independent tasks. |
| Human can correct outputs before execution. | AI handles execution based on its own workflow and rules. |

---

## 9. Key Takeaways

- HITL stands for Human-in-the-Loop.
- It is a design approach where humans participate in important AI workflow decisions.
- HITL helps improve accuracy, safety, accountability, and ethical alignment.
- The four common patterns are:
  1. Action Approval Pattern.
  2. Output Review / Edit Pattern.
  3. Ambiguity Clarification Pattern.
  4. Escalation Pattern.
- HITL can be implemented using LangGraph interrupts.
- LangGraph uses a checkpointer to preserve workflow state.
- A thread ID helps identify and resume a paused workflow.
- The workflow continues after the human provides the required input.

---

## 10. Final Definition

**Human-in-the-Loop (HITL)** is an AI design approach in which humans actively participate in critical stages of an AI workflow to supervise, approve, reject, correct, or guide the decisions and actions of an AI system.

-----------------------------------------------------------


# 🔷 Subgraphs in LangGraph

## 1. What are Subgraphs?

A **Subgraph in LangGraph is a graph embedded inside another graph and executed as a node within the parent graph.**

In simple words, a subgraph is a smaller workflow that is placed inside a bigger workflow.

Instead of creating one large graph containing every operation, we can divide the workflow into smaller, independent graphs called subgraphs.

Each subgraph handles a particular responsibility.

### Simple Example

Imagine you are building an AI-powered customer support system.

The main graph may contain:

1. User request.
2. Understand the request.
3. Process the request.
4. Generate the final response.

Inside the processing stage, we may have separate subgraphs:

- Research Subgraph
- Billing Subgraph
- Customer Support Subgraph

Each subgraph performs its own operations.

### Subgraph Architecture

```mermaid
flowchart TD
    A["Main Graph"] --> B["User Request"]
    B --> C["Understand Request"]
    C --> D{"Select Workflow"}
    D --> E["Research Subgraph"]
    D --> F["Billing Subgraph"]
    D --> G["Support Subgraph"]
    E --> H["Final Response"]
    F --> H
    G --> H
```

Here, each subgraph is a smaller graph that performs a specific task within the main graph.

---

## 2. Understanding Subgraphs with a Simple Diagram

A subgraph can contain multiple nodes and edges.

For example:

```mermaid
flowchart TD
    A["Parent Graph"] --> B["Subgraph 1"]
    A --> C["Subgraph 2"]

    subgraph SG1["Subgraph 1"]
        D["Node A"] --> E["Node B"]
        E --> F["Node C"]
    end

    subgraph SG2["Subgraph 2"]
        G["Node X"] --> H["Node Y"]
        H --> I["Node Z"]
    end
```

The parent graph treats each compiled subgraph as a node.

---

## 3. Why Are Subgraphs Needed?

Consider a simple AI application:

```text
User → LLM → Output
```

This workflow looks simple.

But real-world AI applications require several additional operations, such as:

- Tool Calls
- RAG (Retrieval-Augmented Generation)
- Conditional Routing
- Retries
- Memory
- HITL (Human-in-the-Loop)
- Evaluation
- Guardrails

If we implement everything inside one large graph, the workflow becomes difficult to understand, maintain, and debug.

This is why we use subgraphs.

### Reasons for Using Subgraphs

**1. Modularity**

We can divide a large workflow into smaller workflows.

For example, a research subgraph can independently handle searching, retrieving, and summarizing information.

**2. Reusability**

A subgraph can be reused in different parent graphs.

For example, the same research subgraph can be used by a chatbot and a report-generation agent.

**3. Better Organization**

Each subgraph handles a specific responsibility.

This makes the overall architecture easier to understand.

**4. Independent Development**

Different developers can work on different subgraphs without modifying the entire workflow.

**5. Easier Debugging**

If an error occurs in the research workflow, we can inspect that particular subgraph instead of debugging the entire application.

### Architecture Without Subgraphs

```mermaid
flowchart TD
    A["User"] --> B["LLM"]
    B --> C["Tool Calls"]
    C --> D["RAG"]
    D --> E["Conditional Routing"]
    E --> F["Retries"]
    F --> G["Memory"]
    G --> H["HITL"]
    H --> I["Evaluation"]
    I --> J["Guardrails"]
    J --> K["Output"]
```

### Architecture With Subgraphs

```mermaid
flowchart TD
    A["User"] --> B["Main Graph"]

    B --> C["Tool Calling Subgraph"]
    B --> D["RAG Subgraph"]
    B --> E["Memory Subgraph"]
    B --> F["HITL Subgraph"]
    B --> G["Evaluation Subgraph"]
    B --> H["Guardrails Subgraph"]

    C --> I["Final Output"]
    D --> I
    E --> I
    F --> I
    G --> I
    H --> I
```

The second approach divides the workflow into smaller, manageable components.

---

## 4. How Do Subgraphs Work in LangGraph?

In LangGraph, we generally follow these steps:

1. Define the state.
2. Create individual subgraphs.
3. Add nodes and edges to each subgraph.
4. Compile each subgraph.
5. Create the parent graph.
6. Add the compiled subgraphs as nodes in the parent graph.
7. Compile and execute the parent graph.

### Practical Example

Let's create a simple workflow containing:

- A parent graph.
- A greeting subgraph.
- A response subgraph.

The greeting subgraph prepares a greeting, while the response subgraph generates a final response.

### Step 1: Import Required Libraries

```python
from typing import TypedDict

from langgraph.graph import StateGraph, START, END
```

### Step 2: Define the State

```python
class ChatState(TypedDict):
    message: str
    greeting: str
    response: str
```

The state stores information shared between nodes.

### Step 3: Create the First Subgraph

```python
def greeting_node(state: ChatState):
    return {
        "greeting": f"Hello! You said: {state['message']}"
    }


greeting_builder = StateGraph(ChatState)

greeting_builder.add_node(
    "greeting",
    greeting_node
)

greeting_builder.add_edge(START, "greeting")
greeting_builder.add_edge("greeting", END)

greeting_subgraph = greeting_builder.compile()
```

Here:

- `greeting_builder` creates the subgraph.
- `greeting_node` performs the greeting operation.
- `compile()` converts the builder into an executable graph.

### Step 4: Create the Second Subgraph

```python
def response_node(state: ChatState):
    return {
        "response": (
            state["greeting"] + " How can I help you?"
        )
    }


response_builder = StateGraph(ChatState)

response_builder.add_node(
    "response",
    response_node
)

response_builder.add_edge(START, "response")
response_builder.add_edge("response", END)

response_subgraph = response_builder.compile()
```

This subgraph takes the greeting from the shared state and generates a response.

### Step 5: Create the Parent Graph

```python
parent_builder = StateGraph(ChatState)

parent_builder.add_node(
    "greeting_subgraph",
    greeting_subgraph
)

parent_builder.add_node(
    "response_subgraph",
    response_subgraph
)

parent_builder.add_edge(
    START,
    "greeting_subgraph"
)

parent_builder.add_edge(
    "greeting_subgraph",
    "response_subgraph"
)

parent_builder.add_edge(
    "response_subgraph",
    END
)

parent_graph = parent_builder.compile()
```

Notice that we are adding compiled subgraphs directly as nodes in the parent graph.

### Step 6: Execute the Parent Graph

```python
result = parent_graph.invoke({
    "message": "Hi"
})

print(result["response"])
```

**Output:**

```text
Hello! You said: Hi How can I help you?
```

### Complete Workflow Diagram

```mermaid
flowchart TD
    A["User Input: Hi"] --> B["Parent Graph"]
    B --> C["Greeting Subgraph"]
    C --> D["Greeting Node"]
    D --> E["Response Subgraph"]
    E --> F["Response Node"]
    F --> G["Final Output"]
```

---

## 5. State Sharing Between Parent Graph and Subgraphs

State sharing is one of the most important concepts in LangGraph subgraphs.

A parent graph and its subgraphs can communicate through state.

There are two common approaches.

### 1. Shared State Schema

When the parent graph and subgraph use the same state keys, the subgraph can be added directly as a node.

Example:

```python
class State(TypedDict):
    message: str
    result: str
```

Both graphs use the same state schema.

The parent graph passes the state to the subgraph, and the subgraph returns its updates.

### 2. Different State Schemas

Sometimes, the parent graph and subgraph require different state structures.

In that situation, we can create a wrapper node that converts the parent state into the subgraph's input format and maps the output back.

Example:

```python
class ParentState(TypedDict):
    user_query: str
    final_answer: str


class ChildState(TypedDict):
    question: str
    answer: str
```

Wrapper node:

```python
def call_child(state: ParentState):

    result = child_graph.invoke({
        "question": state["user_query"]
    })

    return {
        "final_answer": result["answer"]
    }
```

Here, the wrapper performs state transformation between the parent and child graphs.

### State Sharing Diagram

```mermaid
flowchart TD
    A["Parent State"] --> B["Wrapper Node"]
    B --> C["Convert Parent State"]
    C --> D["Child Graph"]
    D --> E["Child Result"]
    E --> F["Convert Child Result"]
    F --> G["Updated Parent State"]
```

---

## 6. Practical Real-World Example

Imagine building an AI Research Assistant.

The user asks:

"Research Agentic AI and generate a report."

Instead of implementing everything in one graph, we divide the workflow into subgraphs.

### Main Graph

The main graph manages the complete workflow.

### Research Subgraph

- Searches for information.
- Retrieves relevant documents.
- Summarizes research findings.

### Report Generation Subgraph

- Takes the research results.
- Generates a structured report.
- Formats the report.

### Evaluation Subgraph

- Checks the report.
- Identifies missing information.
- Evaluates output quality.

### Complete Architecture

```mermaid
flowchart TD
    A["User Query"] --> B["Main Graph"]

    B --> C["Research Subgraph"]
    C --> D["Search Information"]
    D --> E["Retrieve Documents"]
    E --> F["Summarize Findings"]

    F --> G["Report Generation Subgraph"]
    G --> H["Generate Report"]
    H --> I["Format Report"]

    I --> J["Evaluation Subgraph"]
    J --> K["Check Quality"]
    K --> L{"Approved?"}

    L -->|Yes| M["Final Report"]
    L -->|No| G
```

Each subgraph has its own responsibility, making the overall application modular and easier to maintain.

---

## 7. Subgraphs vs Normal Nodes

| Normal Node | Subgraph |
|---|---|
| Performs a specific operation. | Represents an entire workflow. |
| Usually contains one function or operation. | Contains multiple nodes and edges. |
| Handles a smaller task. | Handles a larger, related set of tasks. |
| Added directly to a graph. | A compiled graph can be added as a node. |

---

## 8. Important Points to Remember

1. A subgraph is a graph embedded inside another graph.
2. A subgraph is treated as a node by its parent graph.
3. Subgraphs help divide complex workflows into smaller components.
4. They improve modularity, reusability, and maintainability.
5. Subgraphs can share state with their parent graph.
6. Different state schemas can be connected using wrapper nodes.
7. A subgraph must be compiled before it can be added directly to a parent graph.
8. Subgraphs are useful for building complex Agentic AI applications.

---

## 9. Final Definition

**Subgraphs in LangGraph are smaller, independently defined workflows that are embedded inside a parent graph and executed as nodes, helping developers build modular, reusable, and maintainable AI applications.**

---

## 10. Quick Revision

### Parent Graph and Subgraph Architecture

```mermaid
flowchart TD
    A["Parent Graph"]
    A --> B["Research Subgraph"]
    A --> C["Report Subgraph"]

    B --> D["Search"]
    D --> E["Retrieve"]
    E --> F["Summarize"]

    C --> G["Generate"]
    G --> H["Format"]
    H --> I["Review"]

    F --> J["Final Output"]
    I --> J
```

### Remember

- **Parent Graph:** Controls the overall workflow.
- **Subgraph:** Handles a specific smaller workflow.
- **Node:** Performs an individual operation.
- **State:** Stores and transfers information between nodes.
- **compile():** Converts a graph builder into an executable graph.
- **invoke():** Executes the graph.

**One important distinction:** Subgraphs are not necessarily separate applications or separate servers. They can be ordinary compiled LangGraph workflows embedded within the same application and connected through shared state.
